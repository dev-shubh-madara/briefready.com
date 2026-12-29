import base64
import getpass
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "__MACOSX"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}
LIMIT = 100 * 1024 * 1024  # GitHub rejects bigger files


def ask(label, default=""):
    hint = f" [{default}]" if default else ""
    while True:
        value = input(f"{label}{hint}: ").strip() or default
        if value:
            return value


def is_secret(name):
    name = name.lower()
    if name in (".env.example", ".env.sample"):
        return False
    return name == ".env" or name.startswith(".env.") or name.endswith((".pem", ".session"))


def git(args, cwd, env):
    result = subprocess.run(["git", *args], cwd=cwd, env=env, capture_output=True,
                            text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout).strip())
    return result.stdout.strip()


def make_env(token):
    # token stays in memory only, never in the URL or .git/config
    env = os.environ.copy()
    auth = base64.b64encode(f"x-access-token:{token}".encode()).decode()
    env.update({
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_CONFIG_COUNT": "3",
        "GIT_CONFIG_KEY_0": "http.https://github.com/.extraheader",
        "GIT_CONFIG_VALUE_0": f"AUTHORIZATION: basic {auth}",
        "GIT_CONFIG_KEY_1": "core.longpaths",
        "GIT_CONFIG_VALUE_1": "true",
        "GIT_CONFIG_KEY_2": "commit.gpgsign",
        "GIT_CONFIG_VALUE_2": "false",
    })
    return env


def github_user(token):
    request = urllib.request.Request("https://api.github.com/user",
                                     headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.load(response)
        return data["login"], f"{data['id']}+{data['login']}@users.noreply.github.com"
    except Exception:
        return "", ""


def prepare(source, work):
    """Turn a zip, folder or single file into a folder of files to push."""
    if source.is_dir():
        return source
    if source.suffix.lower() == ".zip":
        out = work / "unzipped"
        out.mkdir()
        with zipfile.ZipFile(source) as archive:
            archive.extractall(out)  # zipfile strips ".." and absolute paths
        items = [p for p in out.iterdir() if p.name != "__MACOSX"]
        # drop the extra wrapper folder most zips have
        if len(items) == 1 and items[0].is_dir() and items[0].name not in (".github", "src"):
            return items[0]
        return out
    single = work / "single"
    single.mkdir()
    shutil.copy2(source, single / source.name)
    return single


def copy_into(src, repo):
    copied, skipped = 0, []
    root = repo.resolve()
    for folder, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            path = Path(folder) / name
            rel = path.relative_to(src)
            if name in SKIP_FILES or path.is_symlink():
                continue
            if is_secret(name):
                skipped.append(f"{rel} (secret file)")
                continue
            if path.stat().st_size > LIMIT:
                skipped.append(f"{rel} (over 100 MB)")
                continue
            target = repo / rel
            if target.is_symlink() or root not in target.resolve().parents:
                skipped.append(f"{rel} (unsafe path)")
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            copied += 1
    return copied, skipped


def remove_readonly(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def push(repo_url, source, author, email, message, env):
    work = Path(tempfile.mkdtemp(prefix="gitpusher_"))
    try:
        src = prepare(source, work)
        repo = work / "repo"
        print("Cloning repo...")
        git(["clone", "--depth", "1", repo_url, str(repo)], work, env)
        copied, skipped = copy_into(src, repo)
        for item in skipped:
            print("Skipped:", item)
        if not copied:
            raise RuntimeError("No files to push.")
        git(["add", "-A"], repo, env)
        if not git(["status", "--porcelain"], repo, env):
            print("Nothing new, the repo already has these files.")
            return
        env = dict(env, GIT_AUTHOR_NAME=author, GIT_AUTHOR_EMAIL=email,
                   GIT_COMMITTER_NAME=author, GIT_COMMITTER_EMAIL=email)
        git(["commit", "-m", message], repo, env)
        print("Pushing...")
        git(["push", "origin", "HEAD"], repo, env)
        print(f"Done. {copied} files processed and pushed.")
    finally:
        if sys.version_info >= (3, 12):
            shutil.rmtree(work, onexc=remove_readonly)
        else:
            shutil.rmtree(work, onerror=remove_readonly)


def main():
    print("=== GitHub Pusher ===")
    if not shutil.which("git"):
        sys.exit("Git is not installed. Get it from https://git-scm.com and reopen VS Code.")

    token = ""
    while not token:
        token = getpass.getpass("GitHub token (hidden while typing): ").strip()
    login, noreply = github_user(token)
    if not login:
        print("Could not check the token. Continuing anyway.")

    repo_url = ask("Repo link (https://github.com/user/repo)")
    if not repo_url.startswith("https://github.com/"):
        sys.exit("Use a link that starts with https://github.com/")
    author = ask("Commit author name", login)
    email = ask("Commit author email", noreply)
    message = ask("Commit message", "Add project files")
    source = Path(ask("Path of zip / file / folder").strip("&' \"")).expanduser()
    if not source.exists():
        sys.exit(f"Not found: {source}")

    if ask(f"Push '{source.name}' to {repo_url}? (y/n)").lower() != "y":
        sys.exit("Cancelled.")
    try:
        push(repo_url, source, author, email, message, make_env(token))
    except (RuntimeError, OSError, zipfile.BadZipFile) as error:
        sys.exit(f"Failed: {error}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nCancelled.")

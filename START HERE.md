# Start here: Anik

**Your part:** the question page that opens on a phone from a link.
**Your repo:** https://github.com/dev-shubh-madara/briefready-frontend
**Drag this folder when you upload:** `public`

| File | What it does |
| --- | --- |
| `public/client.html` | The words and the empty page |
| `public/client/client.css` | Sizes, spacing and buttons |
| `public/client/client.js` | Loads the questions, checks the answers, sends them |

## How it works

1. The page takes the secret code from its address and asks the backend for the questions.
2. Nothing is selected in advance, and "Not sure" is always allowed.
3. If an answer is still vague, such as "soon", the question stays open and is asked again.

To see it: sign in on https://briefready-tan-gamma.vercel.app, create a brief, press **Answer the questions**, then open the link on your phone.

## Your commits

| No. | Do this | Example title |
| --- | --- | --- |
| 1 | Ask two people who don't study computer science to use the page. Rewrite the heading or intro in `client.html` where they stopped. | Make the question page intro easier to understand |
| 2 | Test on two phones. Change what felt small or tight in `client.css`, for example `font-size` in `.choice` or `padding` in `fieldset`. | Make answer choices easier to tap on small phones |
| 3 | Read every message in `client.js` (search for "Please"). Rewrite the ones that sound hard or cold. Change only the words inside the quotes. | Use friendlier messages when an answer is missing |

## Judges may ask you

- *Does the person need an account?* No. The link has a long random code and stops working after 14 days.
- *Are the working hours shown here?* No. The backend never sends them to this page.
- *Why at most five questions?* A long form gets ignored. More can be added later.
- *Why does "soon" stay open?* A deadline needs a real date. The backend checks this, not the page.

## How to commit

1. Accept Shubh's repo invitation in your email, then sign in to **your own** GitHub account.
2. Make your change in the file from this zip. Do one task at a time.
3. Open https://github.com/dev-shubh-madara/briefready-frontend, press **Add file**, then **Upload files**.
4. Drag in the folder that this guide names, so every file keeps its place.
5. Write a title that says what you changed, and press **Commit changes**.
6. After the last task, fill in your row under "Who did what" in the README. That is one more commit.

**Uploading a file you did not change creates no commit.** The first version is already in the repo, so your commits are your own changes.

The first version was made with Claude and the README says so. Tell judges what you tested, changed and learned. Do not say that you wrote everything alone.

# Start here: Udit

**Your part:** every page of the website except the question page.
**Your repo:** https://github.com/dev-shubh-madara/briefready-frontend
**Drag this folder when you upload:** `public`

| File | What it does |
| --- | --- |
| `index.html`, `css/intro.css`, `js/scene.js` | 3D front page and the glass |
| `try.html`, `css/try.css`, `js/try.js` | Try page with the magnifying glass |
| `signup.html`, `login.html`, `js/account.js` | Accounts |
| `app.html`, `js/app.js` | Projects and one brief |
| `admin.html`, `js/admin.js` | Admin panel |
| `css/base.css`, `css/work.css` | Colours, buttons and layouts |
| `kit/` | Shubh UI. Don't edit this folder. |

All of these are inside `public`.

## Your commits

| No. | Do this | Example title |
| --- | --- | --- |
| 1 | Open every page on a laptop and a phone. Write down three things that look wrong. Fix one in `base.css` or `work.css`. | Fix spacing of the project page on small screens |
| 2 | Rewrite the labels or notes in `app.html` that you would say differently. | Make project page labels clearer |
| 3 | Add one more sample to the try page: a button in `try.html` and its text under `SAMPLES` in `try.js`. | Add a restaurant sample to the try page |
| 4 | Check text and button colours at the top of `base.css` for easy reading. Keep a change only if it looks better. | Improve text contrast on dark pages |

To see your changes, run `python dev.py` in the repo folder and open http://127.0.0.1:3000. The look works without the backend.

## Judges may ask you

- *How does the 3D work?* WebGL draws up to 36,000 points. Each point has a place in three shapes, and scrolling moves it from one to the next. The engine comes from Shubh's GMS portfolio, and the README says so.
- *How is the glass made?* The shader bends the picture at the edge of the panel and splits its colours. On other pages it is CSS.
- *Why no React?* There are few screens, and plain JavaScript loads quickly.
- *What if a device is slow?* The scene lowers its own resolution. Without WebGL the page still works.
- *How is a pasted message kept safe?* `el()` adds it as plain text, so code inside a message cannot run.

## How to commit

1. Accept Shubh's repo invitation in your email, then sign in to **your own** GitHub account.
2. Make your change in the file from this zip. Do one task at a time.
3. Open https://github.com/dev-shubh-madara/briefready-frontend, press **Add file**, then **Upload files**.
4. Drag in the folder that this guide names, so every file keeps its place.
5. Write a title that says what you changed, and press **Commit changes**.
6. After the last task, fill in your row under "Who did what" in the README. That is one more commit.

**Uploading a file you did not change creates no commit.** The first version is already in the repo, so your commits are your own changes.

The first version was made with Claude and the README says so. Tell judges what you tested, changed and learned. Do not say that you wrote everything alone.

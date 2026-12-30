# BriefReady

BriefReady turns a rough website idea into a clear brief. You write what you want in your own words, and it shows what is already decided, what is unclear and what is missing.

A student hackathon project by team **Neural_X**.

> This repository is the website (front end). The API is a separate service.

## The problem

Most website requests start like this: "I need a modern website for my bakery quickly." It sounds complete, but nobody knows what "modern" or "quickly" means, how orders should work, or what the budget is. Those gaps usually show up after the work has started.

BriefReady finds them before that.

## What it does

- **Labels every detail** as Confirmed, Unclear or Missing.
- **Shows the proof.** A detail is Confirmed only when your own words support it, and those words are highlighted in your text.
- **Asks the big questions first**, at most five at a time. Add working hours for each choice and the decisions that change the project size the most move up.
- **Shares a question page** by link. The other person can answer on a phone without an account. The link works for 14 days and never shows your hours.
- **Writes the final brief** with confirmed items, open items and a deliverables checklist, ready to copy.
- **Works out a size range** in hours, and in rupees if you enter an hourly rate.
- **Lets you try it without an account.** Text sent from the try page is not saved and does not go to any AI service.

## How it works

1. Paste or type your idea.
2. The server reads it and returns the details with their labels.
3. If the AI step is switched on, it then looks for anything that was missed. A suggestion is removed if its words are not in your text.
4. You edit details, answer questions or share the question page.
5. You copy the brief.

## Pages

| Address | What is there |
| --- | --- |
| `/` | 3D introduction |
| `/try` | Try it without an account |
| `/signup`, `/login` | Username and password accounts |
| `/app` | Your projects and briefs |
| `/c/<token>` | Question page opened from a shared link |
| `/admin` | Admin panel: requests, users, blocking |
| `/privacy`, `/terms` | Privacy and terms |

## Built with

- Plain HTML, CSS and JavaScript. No framework and no build step.
- WebGL for the 3D scene on the front and sign-in pages.
- [Shubh UI](public/kit) for the glass style.
- Vercel for hosting. Requests to `/api` are forwarded to the backend on Heroku.

## Project layout

```
public/
  index.html, try.html, app.html ...   the pages
  js/                                  one script per page, shared helpers in common.js
  css/                                 colours, buttons and layouts
  client/                              the question page
  kit/                                 Shubh UI
  fonts/, img/                         static files
dev.py                                 local server
vercel.json                            routes and security headers
```

## Run it on your computer

You need Python 3.9 or newer. There are no packages to install.

```bash
git clone https://github.com/dev-shubh-madara/briefready.com.git
cd briefready.com
python dev.py
```

Open http://127.0.0.1:3000.

The pages load without a backend. Signing in, creating briefs and the try form need the API running on port 8000.

| Variable | Default | Use |
| --- | --- | --- |
| `BACKEND_URL` | `http://127.0.0.1:8000` | Where `/api` requests go |
| `PORT` | `3000` | Port for the local site |
| `PROXY_KEY` | empty | Key sent to the backend with each request |

## Deploy

1. Import the repository into Vercel. No build command is needed.
2. Add `PROXY_KEY` in the project's environment variables. It must match the key set on the backend.
3. If your backend is somewhere else, change the `/api` address in `vercel.json`.

## Security and privacy

- Pasted text is always added to the page as text, never as HTML.
- The site sends a Content Security Policy and cannot be placed inside a frame.
- Passwords are stored as hashes. There is no password recovery, so keep yours safe.
- One cookie keeps you signed in for 7 days. There are no ads or tracking.
- The BriefReady admin can read saved briefs.
- When the AI step is on, a signed-in user's text is sent to the Google Gemini API after emails and phone numbers are hidden. On the free quota, Google may use and review that text.

Please use sample or anonymous details.

## Limits

- The tool can misread text. Check the labels and the brief before using them.
- A brief is a working summary, not a contract or a price quote.
- This is a hackathon project, so the service may change or stop.

## Credits

- The particle engine behind the 3D scene comes from Shubh's GMS portfolio, made before this hackathon. The three shapes and the glass drawn inside the scene are new for BriefReady.
- [Shubh UI](public/kit/LICENSE) is by Shubh, under the MIT License.
- Archivo and Source Sans fonts, under the SIL Open Font License.

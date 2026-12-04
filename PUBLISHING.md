# Publishing the roadmap on GitHub

A step-by-step guide for the owner. Nothing here has been published yet: you create the repository, push the files and
turn on GitHub Pages yourself. Learners don't need this file; you may delete it after publishing.

What you get: a public repository, a live page that opens in the browser (GitHub Pages), and a release whose
"Source code (zip)" download is the ZIP for learners. GitHub adds that ZIP to every release automatically.

## 1. Check before you publish

1. Open `index.html` with a double click. Look at the logo in the sidebar and on the home page.
2. Read the "Licence" section in [README.md](README.md). The content is CC BY-NC-SA 4.0 ([LICENSE](LICENSE)), the code is
   MIT ([LICENSE-CODE](LICENSE-CODE)), and the fonts keep their OFL licence files.
3. Optional: run `python tools/package.py` to repeat every check and refresh `QA-REPORT.md`. It needs the exercise
   packages and Edge or Chrome, and it also writes a ZIP next to this folder.

## 2. Create the repository

1. Sign in on github.com and choose **New repository**.
2. Name: `ai-engineer-roadmap-2027`. Visibility: **Public**.
3. Leave "Add a README", ".gitignore" and "licence" unticked: this folder already has them.
4. Choose **Create repository**, and copy the address that GitHub shows (it ends in `ai-engineer-roadmap-2027.git`).

## 3. Push the files

In a terminal, in this folder:

```text
git init -b main
git add .
git commit -m "AI Engineer Roadmap 2027, version 1.0.0"
git remote add origin <the address you copied>
git push -u origin main
```

## 4. Turn on GitHub Pages

1. In the repository: **Settings → Pages**.
2. Source: **Deploy from a branch**. Branch: **main**, folder **/ (root)**. Choose **Save**.
3. After a minute or two the page is live at `<your account>.github.io/ai-engineer-roadmap-2027/`. The file
   `.nojekyll` makes GitHub serve the files exactly as they are.

## 5. Make the release

1. In the repository: **Releases → Draft a new release**.
2. Tag: `v1.0.0`. Title: `AI Engineer Roadmap 2027, version 1.0.0`.
3. Choose **Publish release**. The release page now offers "Source code (zip)".

## 6. Check, signed out

Open these in a private browser window:

- the live page: `<your account>.github.io/ai-engineer-roadmap-2027/`
- the latest release: `github.com/<your account>/ai-engineer-roadmap-2027/releases/latest`
- the repository: `github.com/<your account>/ai-engineer-roadmap-2027`

Progress on the live page and in a downloaded copy is kept separately, because the browser treats them as different
pages (see "Your progress and your data" in [README.md](README.md)).

# Build your own X tracker

A learning route through this repo: 13 computer science foundations, 30 projects and every tutorial in the README.

**To use it:** download [`build-your-own-x.html`](build-your-own-x.html) and open it in a browser. It needs no account, install or server.

- Progress is saved in that browser, on that device. Each person who opens their own copy has their own progress.
- To move to another device or browser, use the **Backup** page: copy a backup there, then paste it into the other copy.
- Keep the file in one place. Some browsers tie saved progress to where the file is.

**To host it from your own fork, so it opens on any device:** in the fork's Settings, open Pages, choose "Deploy from a branch", pick the branch that holds this folder and `/ (root)`, then save. The address is `https://<your-username>.github.io/build-your-own-x/`. The page is public; progress stays in each visitor's browser.

**To change it:** edit `index.html` (the page) or `content.js` (the route, questions and answers), then run `python3 dashboard/sync.py`. That also picks up new tutorials from the main README.

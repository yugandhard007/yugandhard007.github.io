# yugandhard007.github.io

Personal portfolio of Yugandhar Dhande, AI/ML engineer. Static site: HTML, CSS and a little vanilla JavaScript, no framework and no build server. Hosted free on GitHub Pages.

## Edit content

All text, numbers and links live in two files:

- `data/site.json`: name, headline, stats, experience, principles, tech stack, the hero terminal lines, and `featured_order` (the five flagship projects, in order).
- `data/projects.json`: one entry per project (title, metrics, problem, what was built, architecture steps, stack, repo, images, `video`, `deck`).

Then rebuild:

```bash
python3 build.py      # writes index.html and projects/<slug>.html
python3 -m http.server 8000   # preview at http://localhost:8000
```

### Add a demo video or pitch deck
1. Put the file in `assets/video/<slug>.mp4` (keep it under ~10 MB; H.264 MP4, 20 to 60 s) or link a deck URL.
2. Set `"video": "assets/video/<slug>.mp4"` and/or `"deck": "https://..."` on that project in `data/projects.json`.
3. Optional poster/cover photo: `"cover": "assets/img/<file>.jpg"`.
4. `python3 build.py`, commit, push.

## Deploy (GitHub Pages, free)

One command on a machine with the GitHub CLI signed in (`gh auth login`):

```bash
bash go_live.sh
```

It makes the linked project repos public (asks first), creates the public repo `yugandhard007.github.io`, enables Pages and waits until https://yugandhard007.github.io/ is live. Every later `git push` to that repo redeploys the site.

Media: `python3 sync_media.py` copies new decks (`portfolio/decks/<repo>.pdf`) and demo videos (`portfolio/demo-videos/<repo>.mp4`) from the shared folder and wires them in; then `python3 build.py`.

## Features

- Hero with an interactive neural-net canvas and an animated "eval run" terminal of headline results
- Bento tiles with cursor spotlight, count-up stats and a scrolling tech-stack marquee
- Five featured case studies with metric cards and before/after numbers
- Filterable grid of every project; one case-study page per project (problem, architecture flow, what was built, charts, demo slot)
- Cmd/Ctrl+K (or `/`) command palette to search projects and skills
- Responsive down to 360 px, keyboard accessible, respects `prefers-reduced-motion`, Open Graph preview image

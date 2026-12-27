# MrAurevo.github.io

The Mr-Aurevo website: [mraurevo.com](https://mraurevo.com)

Static page on GitHub Pages. No framework, no cookies. The visit counter (GoatCounter) is off when its code in `catalogue.py` is empty. `.github/workflows/visits.yml` copies the total to the `visits` branch every 3 hours, and the page shows that copy.

| File | Role |
|---|---|
| `catalogue.py` | The apps, their descriptions, links and donation addresses. **Edit this one.** |
| `template.html`, `style.css`, `site.js` | Text, look and behaviour of the page |
| `hero.js` | Header animation: rain, lightning, glitch of the name, typed tagline |
| `duo.js`, `duo-scene.js`, `duo-draw.js`, `audio/` | Ada and Alan: player, lines and timing, drawings, voices |
| `build.py` | Writes `index.html` |
| `icons.py` | Refreshes `img/icons` from the official app icons |
| `video/` | Demo videos and their first picture |
| `img/` | Pictures, icons and screenshots, shared by both |

After an edit, run `python build.py`.

When a repository moves to the organisation, add its name to `MOVED` in `catalogue.py`.

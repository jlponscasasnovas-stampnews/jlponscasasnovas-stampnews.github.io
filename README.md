# jlponscasasnovas-stampnews.github.io

Official STAMP NEWS website (GitHub Pages user site). It contains no extension code.

## Structure

| Path | Content |
|---|---|
| `/` (`index.html`) | Home page in English (main language) |
| `/es/` | Home page in Spanish |
| `/legal/`, `/es/aviso-legal/` | Legal notice (owner details pending) |
| `/404.html` | Page not found (EN + ES) |
| `/assets/css/site.css`, `/assets/js/site.js` | Styles and small enhancements (menu, enlarge screenshots) |
| `/assets/fonts/` | Inter and Playfair Display (latin subset, SIL Open Font License, licences included) |
| `/assets/img/` | Logo, real product screenshots (WebP), official Chrome Web Store badge (unmodified), Open Graph images |
| `/assets/video/` | 45-second demo, H.264 + AAC with fast start, subtitles burned in: `-en.mp4` and `-es.mp4` |
| `/assets/favicon.png`, `/assets/icon128.png`, `/assets/republica-amarillo.jpg` | Files of the previous site, kept so old links and shared previews keep working |
| `/tools/build.py` | Generates the HTML pages from one template so EN and ES stay identical |

The privacy policy lives in a separate repository and is served at `/-stamp-news-privacy/`.

## Editing

1. Change the texts in `tools/build.py` (EN and ES side by side).
2. Run `python3 tools/build.py .` from the repository root.
3. Commit the regenerated HTML together with `tools/build.py`.

## Rules

- No cookies, no trackers, no requests to other servers: fonts, images and video are served from this site.
- The old anchors `/#que-hace` and `/#sellos` still land on the right sections of the home page.
- The custom domain (`stamp-news.com`) is not connected yet: no `CNAME` file until phase 5 is authorised.

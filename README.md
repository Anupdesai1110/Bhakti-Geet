# माझी स्तोत्रे — v3.3

Free, ad-free, offline PWA for reading Marathi, Sanskrit, Hindi and Kannada devotional texts. Vanilla HTML/CSS/JS. No accounts, analytics, ads or payments. v3.3 adds the आरत्या from नित्यनेमावली.

Run: `python3 -m http.server 8765`, open http://localhost:8765/.
After any edit: `python3 tools_build_data.py` (validates data, regenerates `CORRECTIONS.md`, `.ics` files and `sw.js` VERSION/ASSETS; never edit those by hand).
Rebuild the aarti text from the wikitext: `python3 tools/extract_aarti.py`.
Test: `node tests/smoke.cjs <url>` (needs `playwright-core` and Chrome): walks every screen, checks no JS errors and that the app opens offline.

### Review toolbar (local only)

[Agentation](https://agentation.dev) is a React toolbar for clicking the page, leaving notes, and copying markdown with selectors. It is not part of the GitHub Pages site: `index.html`, `app.js` and `style.css` do not load it.

```
cd tools/review && npm install && npm run build
cd ../.. && python3 tools/preview_server.py
```

Open http://127.0.0.1:8765/?review=1 . Without `?review=1` the preview server is an ordinary static server. The bundle is written to `review/agentation.js`, which is gitignored. The production service worker does not serve a `?review=1` navigation from its cache, so the preview can inject the toolbar; on GitHub Pages that same URL is just the normal page.

| path | what |
|---|---|
| `index.html`, `style.css`, `app.js` | the app; icons are inline SVG symbols in `index.html` |
| `sw.js` | service worker (generated lists) |
| `data/catalog.json`, `data/<id>.json`, `data/aarti/` | texts and their sources. Aarti files are CC BY-SA 4.0 (see `data/aarti/NOTICE.md`). `"live": false` hides a text |
| `DESIGN.md` | the reading surface: parchment, one accent, 8px steps |
| `art/` | painterly illustrations (original AI-generated) and thumbnails; precached |
| `covers/` | cover title outlines (Gotu, OFL) |
| `fonts/`, `NOTICE.md` | font + licences, attribution |
| `reminders/*.ics` | calendar reminder files |
| `tools_build_data.py` | the build step |

Test hook: `window.__stotre` (read-only state, paging, share-card checks).

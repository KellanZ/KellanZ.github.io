# Jiawei Zhou / Kellan

Personal academic homepage: https://kellanz.github.io/

A static, responsive site for GitHub Pages. No build step or JavaScript framework.

## Preview

```sh
python3 -m http.server 8765
```

Open http://localhost:8765. All core content and navigation work without JavaScript. JavaScript adds quick navigation (`/`), clipboard actions, and active section indicators. The site honors reduced-motion preferences.

## Edit

- `index.html`: biography, publications, talks, service, experience, and contact details.
- `assets/style.css`: colors, typography, responsive layouts, and wireframe animation.
- `assets/main.js`: navigation and copy actions. Update the citation when editing its publication.
- `file/`: existing paper PDF, preserved at its original URL.

Fonts load from Google Fonts with local system fallbacks. No analytics or tracking scripts.

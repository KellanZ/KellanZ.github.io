# Jiawei Zhou (Kellan)

[English](https://kellanz.github.io/) · [中文](https://kellanz.github.io/zh.html)

A bilingual, static research homepage hosted on GitHub Pages. Open `index.html` directly or serve this folder locally.

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

The two language versions, citations and structured data share one source. Edit content in `_build.py`, layout in `_page.html`, and pixel icons in `_icons.svg`. Run the following command with Python 3.9 or later and commit both generated HTML files. No third-party Python packages are needed.

```sh
python3 _build.py
```

- `assets/style.css` contains both themes and the responsive layout.
- `assets/main.js` adds search (press `/`), theme and motion controls, figure previews and clipboard actions.
- `file/` keeps the existing S&P paper URLs. Update `sitemap.xml` when adding pages or PDFs.
- The local Outfit font is distributed under the [SIL Open Font License](assets/OFL.txt).
- Paper thumbnails show Figure 2 of the 2027 S&P paper, Figure 1 of the [2026 CCS paper](https://arxiv.org/abs/2606.30373), and Figure 1 of the 2025 S&P paper.

The layout takes inspiration from [Zijie Wang’s homepage](https://kotlinwang.github.io/wzj/). The coastal road, skyline, avatar and icons were drawn for this site. No tracking or runtime font requests.

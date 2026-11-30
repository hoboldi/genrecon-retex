# Presentations

Slides are written in [Marp](https://marp.app/) (Markdown) and animations in [Manim](https://www.manim.community/) (Python).

```
presentations/
├── slides/       Marp decks (*.md)
├── animations/   Manim scenes (*.py) + manim.cfg
├── themes/       Custom Marp CSS themes (theme: genrecon)
├── assets/       Images and other static files
└── build/        Generated HTML/PDF and Manim renders (git-ignored)
```

## Setup

From the repo root: `uv sync` (installs Manim, which is in the default `presentations` group).
From `presentations/`: `npm install` (installs Marp CLI).

## Usage (run from `presentations/`)

| Command | What it does |
|---|---|
| `npm run anim -- example.py Example` | Render a Manim scene at 1080p60 into `build/media/` |
| `npm run slides` | Build all decks to HTML in `build/` |
| `npm run pdf` | Build all decks to PDF |
| `npm run watch` | Rebuild HTML on change |
| `npm run preview` | Live-preview server for `slides/` |

For quick Manim drafts use `cd animations && uv run manim -pql example.py Example` (low quality, opens the result).

## Embedding animations

Embed a render in a slide with a relative path (works for both the source and the built HTML, since `slides/` and `build/` are siblings):

```html
<video src="../build/media/videos/<file>/1080p60/<Scene>.mp4" autoplay loop muted></video>
```

PDF export needs Chrome, Edge or Firefox installed (or `CHROME_PATH` set to a Chromium binary).

Videos play only in HTML output. For PDF, export a still frame (`uv run manim -s ...`) and use it as an image instead.

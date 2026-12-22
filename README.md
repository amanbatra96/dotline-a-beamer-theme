# Dotline Beamer theme

Please note that this template was made using Claude Opus 5.6. Some screenshots of how the theme looks:

![dotline-screenshots](dotline-schemes.png)

Keep `beamerthemeDotline.sty` in the same folder as your `.tex` file (on Overleaf, upload it to the project).
Compile twice so the progress dots fill in; `latexmk` and Overleaf do this for you.
It works with pdfLaTeX, LuaLaTeX and XeLaTeX.

```latex
\documentclass[aspectratio=169]{beamer}
\usetheme[scheme=plum, boxes=header]{Dotline}
```

## Theme options

| Option | Values (default first) |
|---|---|
| `scheme` | `pine`, `plum`, `lagoon`, `clay`, `graphite`, `midnight` (dark) |
| `boxes` | `tint`, `header`, `outline`, `bar` |
| `dots` | `all` (every section), `section` (current one only), `none` |
| `numbers` | `plain`, `disc` |
| `sectionpages` | `true`, `false` |
| `numbered` | `true`, `false` (theorem numbers) |
| `footer` | `true`, `false` |
| `font` | `fira`, `none` (keep your own fonts) |

## Your own colours

```latex
\newscheme{mine}{ink=222222, paper=FFFFFF, panel=203050, onfill=FFFFFF,
  primary=203050, accent=A0410D, second=226655, warn=AA1133}
\usescheme{mine}
```

`panel` fills the title and section slides, where text is always white, so keep it dark.

## Boxes

Ready to use: `theorem`, `lemma`, `proposition`, `corollary`, `definition`, `assumption`,
`remark`, `example`, `proof`, `block`, `alertblock`, `exampleblock`.

```latex
\begin{assumption}[Smoothness]\label{as:smooth} ... \end{assumption}
\begin{theorem}<2->[Main result] ... \end{theorem}
\begin{flatbox}[style=outline,color=accent]{Any title} ... \end{flatbox}

\newflatbox{conjecture}{Conjecture}{accent}   % a new numbered statement
\boxcolor{lemma}{second}                      % recolour an existing one
```

Colours are `primary`, `accent`, `second`, `warn` and `muted`.

## Dots

Each slide gets one dot under its section name. Overlay steps share a dot, and dots are clickable.
Plain slides get none. For long section names use `\section[Short]{Long name}`.
If all sections do not fit across the slide, only the current one is shown.

## Title image

```latex
\titleimage[style=full, shade=0.7]{photo.jpg}   % whole slide, tinted
\titleimage[style=split]{photo.jpg}             % right-hand side, untinted
```

The image is cropped to fit. A higher `shade` makes the text easier to read. Leave the line out for a solid colour.

## Video

```latex
\video[width=.7\textwidth, poster=still.png]{run.mp4}   % a file you have
\videoslot[width=.7\textwidth]{experiment}              % space for later
```

Other keys: `ratio=4/3`, `autostart`, `loop`, `player=external` (opens the system video player).

Videos inside a PDF play only in some viewers, such as Okular, pdfpc and pympress. Keep the video file next to the PDF.
Browsers, macOS Preview and most other viewers show just the picture.

### PowerPoint

```
pip install pymupdf python-pptx
python pdf2pptx.py talk.pdf --video experiment=run3.mp4
```

This makes `talk.pptx` with each video in its place. The slides are pictures, so edit text in LaTeX, not in PowerPoint.
PDF links are not carried over. Slots without a video stay as placeholders that you can cover by hand.

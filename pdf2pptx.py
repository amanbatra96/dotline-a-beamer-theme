#!/usr/bin/env python3
"""Turn a Dotline PDF into a PowerPoint file, with videos in their places.

    pip install pymupdf python-pptx

    python pdf2pptx.py talk.pdf
    python pdf2pptx.py talk.pdf --video experiment=run3.mp4 --video demo=b.mp4

Each PDF page becomes one slide holding a sharp picture of the page.
\\video{file} is placed automatically if the file is found next to the PDF.
\\videoslot{name} is filled with --video name=file; without that it stays an
empty placeholder you can cover by hand in PowerPoint.
"""
import argparse
import io
import mimetypes
import sys
from pathlib import Path

import pymupdf
from pptx import Presentation
from pptx.util import Emu

pymupdf.TOOLS.mupdf_display_errors(False)  # it only complains about movie links
SLIDE_WIDTH = 12192000  # 13.333 inches, PowerPoint's widescreen width


def places(doc, page):
    """Yield (kind, name, rectangle) for every video area on a page."""
    for xref, *_ in page.annot_xrefs():
        kind, text = doc.xref_get_key(xref, "Contents")
        if kind != "string" or not text.startswith("dotline|"):
            continue
        _, what, name = text.split("|", 2)
        box = doc.xref_get_key(xref, "Rect")[1].strip("[]").split()
        rect = pymupdf.Rect(*map(float, box)) * page.transformation_matrix
        yield what, name, rect.normalize()


def main():
    ap = argparse.ArgumentParser(description="Dotline PDF to PowerPoint")
    ap.add_argument("pdf", type=Path)
    ap.add_argument("-o", "--output", type=Path)
    ap.add_argument("--video", action="append", default=[], metavar="NAME=FILE",
                    help="video for \\videoslot{NAME}; repeat as needed")
    ap.add_argument("--width", type=int, default=2560, help="picture width in pixels")
    args = ap.parse_args()

    chosen = {}
    for item in args.video:
        name, sep, file = item.partition("=")
        if not sep:
            ap.error(f"--video needs NAME=FILE, got: {item}")
        if not Path(file).is_file():
            ap.error(f"video not found: {file}")
        chosen[name] = Path(file)

    doc = pymupdf.open(args.pdf)
    scale = SLIDE_WIDTH / doc[0].rect.width
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = Emu(round(doc[0].rect.height * scale))
    blank = prs.slide_layouts[6]
    used = set()

    for number, page in enumerate(doc, 1):
        zoom = args.width / page.rect.width
        matrix = pymupdf.Matrix(zoom, zoom)
        slide = prs.slides.add_slide(blank)
        png = page.get_pixmap(matrix=matrix, annots=False).tobytes("png")
        slide.shapes.add_picture(io.BytesIO(png), 0, 0, prs.slide_width, prs.slide_height)

        for what, name, rect in places(doc, page):
            file = chosen.get(name)
            if file:
                used.add(name)
            elif what == "video":
                file = args.pdf.parent / name
            if file is None or not file.is_file():
                print(f"page {number}: '{name}' left as a placeholder")
                continue
            poster = page.get_pixmap(matrix=matrix, clip=rect, annots=False).tobytes("png")
            slide.shapes.add_movie(
                str(file), *(Emu(round(v * scale)) for v in (rect.x0, rect.y0, rect.width, rect.height)),
                poster_frame_image=io.BytesIO(poster),
                mime_type=mimetypes.guess_type(file.name)[0] or "video/mp4")
            print(f"page {number}: placed {file.name}")

    for name in chosen.keys() - used:
        print(f"warning: no video place called '{name}' in {args.pdf.name}", file=sys.stderr)
    out = args.output or args.pdf.with_suffix(".pptx")
    prs.save(out)
    print(f"saved {out}")


if __name__ == "__main__":
    main()

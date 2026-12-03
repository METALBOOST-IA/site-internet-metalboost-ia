#!/usr/bin/env python
"""Convertit une image d'article en WebP (et, en option, en JPEG de partage).

Appelé par scripts/build-blog.mjs :
    python scripts/convert-image.py <source> <sortie.webp> [<og.jpg>]

- WebP : qualité 80, largeur limitée à 1600 px.
- JPEG de partage (og:image) : largeur limitée à 1200 px, car LinkedIn lit mal le WebP.
Nécessite Pillow (pip install pillow). En cas d'échec, build-blog.mjs garde l'image d'origine.
"""
import sys

from PIL import Image


def fit(im, width):
    if im.width > width:
        return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    return im


def main():
    if len(sys.argv) < 3:
        sys.exit("usage : convert-image.py <source> <sortie.webp> [<og.jpg>]")
    src, webp = sys.argv[1], sys.argv[2]
    og = sys.argv[3] if len(sys.argv) > 3 else None

    im = Image.open(src).convert("RGB")
    fit(im, 1600).save(webp, "WEBP", quality=80, method=6)
    if og:
        fit(im, 1200).save(og, "JPEG", quality=85, optimize=True)


if __name__ == "__main__":
    main()

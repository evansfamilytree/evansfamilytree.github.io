#!/bin/sh
# Builds the two print PDFs (1728 x 1152 pt, 24 x 16 in) from the SVG sources.
# Needs rsvg-convert (librsvg). Run from this folder.
d=$(date +%y%m%d)
rsvg-convert -f pdf --dpi-x 72 --dpi-y 72 navy.svg -o "$d - Evans Family Tree v13 - Navy.pdf"
rsvg-convert -f pdf --dpi-x 72 --dpi-y 72 maroon.svg -o "$d - Evans Family Tree v13 - Maroon.pdf"

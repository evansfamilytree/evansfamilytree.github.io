#!/bin/sh
# Builds the PDFs from navy.svg, maroon.svg and people.js (see build-pdfs.py): navy.pdf and maroon.pdf,
# used by the website's "Print to PDF" button, plus dated copies to send. 1728 x 1152 pt, 24 x 16 in.
# Commit navy.pdf and maroon.pdf after every print change; do not commit the dated copies.
cd "$(dirname "$0")" && python3 build-pdfs.py || exit 1
d=$(date +%y%m%d)
cp navy.pdf "$d - Evans Family Tree v20 - Navy.pdf"
cp maroon.pdf "$d - Evans Family Tree v20 - Maroon.pdf"

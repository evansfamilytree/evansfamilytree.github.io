# Print files for the Evans family tree

navy.svg and maroon.svg are the sources for the two printed posters (current version v22, 1728 x 1152 pt). make-pdfs.sh turns them into PDFs. Always build and deliver both, Navy and Maroon.

How the SVGs are built: they were converted from the v13 PDFs with pdftocairo, so text is drawn as glyph references (`<use xlink:href="#glyph-..." x= y=>`, x and y are the glyph origin and baseline in page points) and shapes as paths. Some stroked paths carry `transform="matrix(1, 0, 0, -1, 0, 1152)"`, so their y values are flipped (page y = 1152 - y).

The two files have identical structure; only colours differ. Make every edit to both.

Versions: every new round of changes is a new version number (v14, v15, v16 ...). Before building PDFs for a new round, raise the number in make-pdfs.sh and record the version below.
- v14 (2026-12-17): QR code removed; Phyllis line solid and passing under the Lawrence line.
- v15 (2026-12-17): birth years removed for Stacy, Kyle and Jeffrey; Texas Birth Index 1986 record removed from the website (Jeffrey's and Victoria's panels).
- v16 (2026-12-18): David G. Cuppernull now 1836–1926, with d. Cowles, NE added (five lines like Catherine M. Johnson; names, markers moved up 4.8 pt; connector now starts after the date line). Website: new facts in stories from Ancestry hints; zoom out limited to the whole tree fitting the window, and the tree cannot be dragged off screen.
- v17 (2026-12-18): Thomas Lawrence Evans birth year corrected from 1957 to 1955 (public records index: born Aug 1955; matches mother's age on his Montana birth record). Website and both print designs.
- v18 (2026-12-18): Catherine M. Johnson corrected from 1849-1931 to 1847-1930 (her 1930 Oregon death certificate: born 25 Aug 1847 Clayton NY, died 28 Sep 1930). Date line and its connector reflowed; nothing else moved.
- v19 (2026-12-18): birth year and birthplace removed for Paul Thomas Pahut and Amberly Ann (Pahut) Maloney; names recentred on the spouse line at y 846, Paul's child-drop moved from x 412.11 to 400, spouse lines and parent drops reflowed. Serena Evans: 'due Feb 2027' removed from the website (the print never had it); her parent drop extended to match the row.
- Website only, same day: added bump-cache.sh in the repo root. It stamps a new ?v= token on the people.js and thumbs*.js script tags in index.html so browsers pick up a change straight away. Run it before committing any change to those files.

Edits already made (2026-12-13):
- The Edward Lawrence Evans and Edna May Perryman family line moved from x 621 to x 625 to sit on the band edge.
- Jared Maloney moved left 27.25 pt; the partner line to Amberly shortened to match.
- Serena Evans: "due Feb 2027" removed; name baseline moved down 5.5 pt (centred like other one-line names).
- QR code: real code for https://evansfamilytree.github.io/ (version 4, 33 modules, at x 1561.44, y 656.44, module 1.6097 pt), light modules on the dark ground. Navy colour rgb(66.27%, 57.25%, 41.96%), Maroon rgb(68.63%, 54.51%, 45.10%).
- QR code removed from both designs (2026-12-17). No web address replaces it.
- Phyllis Jeanne Evans to Thomas Lawrence Evans line made solid (was dashed), and it now passes under the vertical line at x 744 (gap of 7 pt in the Phyllis line, the vertical runs unbroken). Same change on the website in bg-navy.svg and bg-maroon.svg.
- Birth years removed for Stacy (Evans) North, Kyle Thomas Evans and Jeffrey Colin Evans (glyphs at baseline 982.673). Names not moved. Kyle's line down to his child extended up to page y 975.5 to meet his name. Website: date lines removed from L and sub in people.js, same line change in bg-*.svg.

The website draws the chart from bg-navy.svg / bg-maroon.svg (these same designs with person text, markers and QR removed) plus people.js (cx, cy and text lines L per person). When a print edit moves a person or a line, make the same change on the website: move the line in bg-navy.svg and bg-maroon.svg, and change cx, cy or L in people.js.

**Website only, 2026-12-18:** the vertical line joining Edward Lawrence Evans and Edna May Perryman to their sons sat at x=621 in bg-navy.svg and bg-maroon.svg, 4 pt left of the gradient band edge at x=625. The print files were already correct at 625. Moved the two vertical segments and the five horizontal line ends to 625 so the website matches the print. No new print version. bump-cache.sh now also stamps bg-navy.svg.

**Website only, 2026-12-22:** added a "Print to PDF" button. It loads print/navy.pdf or print/maroon.pdf, resizes it in the browser with lib/pdf-lib.min.js (still all vector) and downloads it. build-pdfs.py makes those two files from navy.svg, maroon.svg and people.js, including relatives' corrections ("fix") and gold dots; the nightly job runs it. Run make-pdfs.sh (which calls it) and commit navy.pdf and maroon.pdf after every print change, or the button gives out the old design. Jeffrey's leftover gold dot is dropped from the PDFs because he has no documents. Also fixed the chart background so it keeps its ?v= token (the colour code was dropping it, for both Navy and Maroon).
Same day: the diamond at the Lawrence Albert Evans junction in bg-*.svg moved from x 621 to 625 to meet the line.

**Website only, 2026-12-22 (later):** photo viewer opens every photo fitted to the screen, with pinch, scroll, tap and drag zoom that stops at the fitted size. On iPhone and iPad, Print to PDF opens the share menu instead of a preview.

**Website only, 2026-12-22 (evening):** three matching buttons on each person: add a photo or document, correct name/dates/places, edit story. Edit story sends the text to the corrections form (Full name = STORY EDIT) and apply-stories.py, run by the nightly job, puts it on the site and keeps every earlier version in stories-log.json.

**Website only, 2026-12-22 (privacy):** Social Security numbers covered on 9 documents, plus living relatives' addresses and birth month/day on 4 (files media/*_r.jpg). Unmarked originals were removed from the site; they are still in the Family Tree folder on the Mac and in the git history. Do not put them back.

**Website only, 2026-12-24:** maroon is the default colour. The colour is set in the page head before anything is drawn (Safari kept navy behind its bottom bar). A visitor's choice is saved as evans-color only when they tap the colour button; the older evans-skin value is ignored because it was saved for everyone.

**Website only, 2026-12-24 (evening):** "Add a family member" button. It sends a request to the corrections form (Full name = ADD FAMILY MEMBER). The nightly job draws the person in a draft copy with add-person.py and shows Jeff; nothing is published until he approves. build-pdfs.py now draws people marked "added".

**v20, 2026-12-25:** Michelle Sylvester added as a child of Dorothy Diane Tippett (requested through the website, approved by Jeff). Carolyn Sue Tippett and Teresa Stannart renamed by family corrections. Website, Navy and Maroon.

**v21, 2026-12-26:** line above Adeline Rose Lowery shortened to match her sisters, because her corrected name takes two lines. Teresa Stanneart and Adeline Rose Lowery renamed by family corrections. Website, Navy and Maroon.

**v22, 2026-12-26:** Helen Anna Pieper (sister of Ernest), Steven Sylvester (child of Dorothy Diane Tippett), Lexi (child of Michelle Sylvester) and Taryn Holmes (child of Bobby Holmes only; her line passes under the Judi and Wes line with a gap) added, approved by Jeff. Michelle moved left. Cameron corrected to Camryn and Madison to Madisyn. Website, Navy and Maroon. Helen's typed life story: one sentence removed at Jeff's request (media/9069c33525a0.jpg); do not put the original scan back.

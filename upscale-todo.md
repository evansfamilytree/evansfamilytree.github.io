# Photo upscaling, 2x

19 small photos were done on 2026-12-22: media/<name>_2x.jpg. The originals are still at media/<name>.jpg; to undo one, point its "img" in people.js back to the original.

Method: OpenCV dnn_superres with EDSR_x2.pb (github.com/Saafke/EDSR_Tensorflow, models folder), saved as JPEG quality 88. It sharpens only and does not invent faces. About 25 to 100+ seconds each on two CPU cores. Compare each with its original before publishing, then run bump-cache.sh.

## Still to do (28)

- media/a62c23d9a162.jpg (400 x 400): Elwood Fremont Pyle, Obituary
- media/572c3f451439.jpg (400 x 400): Albert Homer Perryman, Obituary for Albert Homer Perryman (Aged 70)
- media/d355ad11d763.jpg (400 x 400): Nellie May Pyle, Obituary
- media/3b8a22ae42bb.jpg (400 x 400): Ernest Frederick Pieper, Obituary for Ernest F. Pieper (Aged 86)
- media/118c5c993d69.jpg (400 x 400): Gunnar Roy Bloom, Bloom, Gunnar Roy Obit. 4.24.1969
- media/279b1a4b4f18.jpg (400 x 400): Edward Llewellyn Evans, Obituary for Edwards L. Evans (Aged 67)
- media/8193cad9d980.jpg (400 x 400): Elwood Fremont Pyle, Arizona Days (2)
- media/e76aa79cc571.jpg (397 x 428): Elizabeth H. Giggey, Elizabeth H Sprague-Head
- media/098714ee324c.jpg (323 x 500): Elizabeth H. Giggey, Sprague Family Photo 1898
- media/45f930b88499.jpg (368 x 500): Nelson Owen Perryman, Perryman, Nelson Family 1860 Census
- media/f32ab696e2dc.jpg (375 x 500): Amy Belle Cuppernull, Amy B Evans headstone
- media/f1cf8a8e47e5.jpg (375 x 500): Ernest Frederick Pieper, Ernest Frederick Pieper
- media/c31139d7535c.jpg (383 x 500): Elwood Fremont Pyle, Arizona Days (1)
- media/f5cd238daff7.jpg (572 x 314): Dorothy Nell Pieper, Find a Grave photo 2
- media/cabcd6f7a984.jpg (580 x 435): Ira Lester Evans, Find a Grave photo 1
- media/a6f0cc4d1945.jpg (599 x 418): Edward Lawrence Evans, Yakima Republic Publishing co
- media/28231bd22086.jpg (529 x 604): Elizabeth H. Giggey, Eliz H Sprague with Clyde and Geneva 1919
- media/449e0390b1db.jpg (396 x 633): Thomas Joseph Monaghan, Find a Grave photo 1
- media/aba3b206e643.jpg (640 x 480): Catherine M. Johnson, Dorothy and family
- media/f23076f168f3.jpg (640 x 480): Edward Llewellyn Evans, Find a Grave photo 1
- media/75c4e6f6b10c.jpg (640 x 480): Amy Belle Cuppernull, Find a Grave photo 1
- media/ab4b239c3e74.jpg (653 x 490): Paul Hopkins, Find a Grave photo 2
- media/05dfa8d79c9d.jpg (653 x 490): Edward J. Hopkins, Find a Grave photo 1
- media/3cc6e78d4f70.jpg (700 x 525): Jacob Joel Perryman, Find a Grave photo 1
- media/64130f6910c8.jpg (700 x 525): Jacob Joel Perryman, Find a Grave photo 2
- media/87ab164347a1.jpg (706 x 691): John D. F. Beard, Find a Grave photo 3
- media/72806176255a.jpg (539 x 718): Paul Hopkins, Find a Grave photo 1
- media/a576819a0e24.jpg (546 x 739): Albert Homer Perryman, AH Perryman

# Photo upscaling, 2x

All 47 small photos were done on 2026-12-22: media/<name>_2x.jpg. The originals are still at media/<name>.jpg; to undo one, point its "img" in people.js back to the original.

Method: OpenCV dnn_superres with EDSR_x2.pb (github.com/Saafke/EDSR_Tensorflow, models folder), saved as JPEG quality 88. It sharpens only and does not invent faces. About 25 to 100+ seconds each on two CPU cores. Compare each with its original before publishing, then run bump-cache.sh.

Nothing left to do.

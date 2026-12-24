cd /home/claude/studio/usb2/f3; mkdir -p f5
for x in V1b V1a RH WP KS TP CS FT RS; do for t in 1 2; do python3 film5d.py $x 0 99 1 8 .667 f5 n5,gi 2>&1 | grep --line-buffered -E "Error|line [0-9]|^f5"; done; done; echo ALLDONE

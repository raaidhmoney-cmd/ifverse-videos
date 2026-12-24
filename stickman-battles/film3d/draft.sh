cd /home/claude/studio/usb2/f3; rm -rf fd; mkdir -p fd
for x in WP RH RS FT TP V1a KS CS V1b; do python3 film5d.py $x 0 99 2 4 .36 fd n5,gi 2>&1 | grep --line-buffered -E "Error|line [0-9]|^fd"; done; echo ALLDONE

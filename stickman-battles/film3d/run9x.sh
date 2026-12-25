cd /home/claude/studio/usb2/f3
while read x a b s; do for t in 1 2; do python3 video9x.py $x $a $b $s 6 .6 f9 2>&1 | grep --line-buffered -E "Error|line [0-9]|^f9"; done; done <<'Q'
S6 23 38 2
M1 0 99 1
M2 0 99 1
M3 0 99 1
M4 0 99 1
M5 0 99 1
I0 0 99 1
K1 0 99 1
K2 0 99 1
K3 0 99 1
K4 0 99 1
K5 0 99 1
K6 0 99 1
S2 0 99 1
S3 0 99 1
Q
echo ALLDONE2

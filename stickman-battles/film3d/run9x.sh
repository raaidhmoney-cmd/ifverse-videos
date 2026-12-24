cd /home/claude/studio/usb2/f3; until grep -q ALLDONE run9.log; do sleep 5; done
while read x a b s; do for t in 1 2; do python3 video9x.py $x $a $b $s 6 .6 f9 2>&1 | grep --line-buffered -E "Error|line [0-9]|^f9"; done; done <<'Q'
M1 0 13 1
M1 13 24 2
M1 24 99 1
M2 0 14 1
M2 14 23 2
M2 23 99 1
M3 0 99 1
M4 0 6 1
M4 6 20 2
M4 20 26 1
M4 26 37 2
M4 37 99 1
M5 0 99 1
K1 0 20 2
K1 19 20 1
K2 0 8 2
K2 8 99 1
K3 0 99 1
K4 0 24 2
K4 23 24 1
K5 0 13 1
K5 13 34 2
K5 34 99 1
K6 0 36 2
K6 35 36 1
I0 0 30 2
I0 29 30 1
Q
echo ALLDONE2

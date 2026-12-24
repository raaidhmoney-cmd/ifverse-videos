cd /home/claude/studio/usb2/f3; mkdir -p f9
while read x a b s; do for t in 1 2; do python3 video9.py $x $a $b $s 7 .6 f9 2>&1 | grep --line-buffered -E "Error|line [0-9]|^f9"; done; done <<'Q'
S1 0 99 1
C2 0 99 1
S5 0 99 1
C1 0 99 1
S2 0 14 1
S2 14 99 2
S2 39 40 1
I1 0 99 1
I2 0 99 1
S4 0 99 1
S6 0 22 1
S6 22 99 2
S6 39 40 1
S3 0 99 2
S3 17 18 1
B1 0 99 1
Q
echo ALLDONE

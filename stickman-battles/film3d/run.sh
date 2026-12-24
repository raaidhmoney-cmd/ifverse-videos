python3 film3d.py D 0 69 1 8 .667 fr n5,gi mat >/dev/null 2>&1
for x in "D 0 69" "B 0 82" "A 0 62" "C1 0 29" "C2 0 29"; do set -- $x; for try in 1 2 3; do python3 film3d.py $1 $2 $3 1 8 .667 fr 2>&1 | grep --line-buffered -E "Error|line [0-9]|fr/.*[0-9]$" >> run.log; done; done; echo ALLDONE >> run.log

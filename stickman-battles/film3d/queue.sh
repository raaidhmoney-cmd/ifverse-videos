# reads queue.txt line by line, so shots can be added while it works; rewrites nothing that exists
i=1
while true; do
  L=$(sed -n "${i}p" queue.txt); if [ -z "$L" ]; then sleep 5; continue; fi
  [ "$L" = "END" ] && break
  set -- $L; for try in 1 2; do python3 ${6:-film4d.py} $1 $2 $3 $4 8 ${5:-.667} ff n5,gi ${7:-x} 2>&1 | grep --line-buffered -E "Error|line [0-9]|ff/.*[0-9]$" >> run4.log; done; i=$((i+1))
done; echo ALLDONE >> run4.log

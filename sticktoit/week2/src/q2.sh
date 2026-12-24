while pgrep -f "a7_brick.py go" >/dev/null; do sleep 2; done
for f in "$@"; do python3 $f go > out/${f%%_*}.log 2>&1; done

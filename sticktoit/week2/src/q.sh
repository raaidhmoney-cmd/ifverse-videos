while pgrep -f "a[23]_[a-z0-9]*.py go" >/dev/null; do sleep 2; done
for f in "$@"; do python3 $f go > out/${f%%_*}.log 2>&1; done

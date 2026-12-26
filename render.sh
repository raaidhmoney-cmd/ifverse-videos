#!/bin/bash
# usage: ./render.sh N a-b [a-b ...] -> renders each range at 1440x2560 (two at a time); after each finished range pushes all finished files to branch roman5-out-N
cd "$(dirname "$0")"; export N=$1; shift; mkdir -p out tmp pub
export URL=$(git remote get-url origin)
pushall() { ( flock 9; rm -rf pub/r; git init -q pub/r; mkdir -p pub/r/out; cp pub/done/*.mp4 pub/r/out/; cd pub/r; git add out; git -c user.email=noreply@anthropic.com -c user.name=Claude commit -qm "roman chunks $N"; git push -qf "$URL" HEAD:roman5-out-$N && echo PUSHED ) 9>pub/lock; }
one() { for try in 1 2; do TMPDIR=$PWD/tmp npx remotion render src/index.ts RomanShort out/c_$1.mp4 --frames=$1 --scale=1.333333 --props='{"post":{"dpr":1.333333,"pre":false}}' --concurrency=1 --timeout=300000 --crf=14 --browser-executable=/usr/bin/google-chrome --gl=swiftshader > out/log_$1.txt 2>&1 && { mkdir -p pub/done; cp out/c_$1.mp4 pub/done/; pushall; echo DONE $1; return; }; rm -f out/c_$1.mp4; done; echo FAIL $1; tail -5 out/log_$1.txt; }
export -f one pushall
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'
ls -l out/*.mp4

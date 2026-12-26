#!/bin/bash
# usage: ./render.sh N a-b [a-b ...]  -> renders each range at 1440x2560 (two at a time) and pushes all finished files to branch yak2-out-N
cd "$(dirname "$0")"; export N=$1; shift; mkdir -p out tmp
one() { for try in 1 2; do TMPDIR=$PWD/tmp npx remotion render src/index.ts YakhchalShort out/c_$1.mp4 --frames=$1 --scale=1.333333 --props='{"post":{"dpr":1.333333,"pre":false}}' --concurrency=1 --timeout=300000 --crf=14 --browser-executable=/usr/bin/google-chrome --gl=swiftshader > out/log_$1.txt 2>&1 && { echo DONE $1; return; }; rm -f out/c_$1.mp4; done; echo FAIL $1; tail -5 out/log_$1.txt; }
export -f one
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {}'
ls -l out/*.mp4

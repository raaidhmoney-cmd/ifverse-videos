#!/bin/bash
# usage: ./render.sh START END  -> renders frames START..END at 1440x2560 into out/c_<a>-<b>.mp4 (chunks of 75, two at a time)
cd "$(dirname "$0")"; mkdir -p out tmp
one() { for try in 1 2; do TMPDIR=$PWD/tmp npx remotion render src/index.ts YakhchalShort out/c_$1.mp4 --frames=$1 --scale=1.333333 --props='{"post":{"dpr":1.333333,"pre":false}}' --concurrency=1 --timeout=300000 --crf=14 --browser-executable=/usr/bin/google-chrome --gl=swiftshader > out/log_$1.txt 2>&1 && return; done; echo FAIL $1; }
export -f one
for ((a=$1; a<=$2; a+=75)); do b=$((a+74)); ((b>$2)) && b=$2; echo $a-$b; done | xargs -P 2 -I{} bash -c 'one {}'
ls -l out/*.mp4

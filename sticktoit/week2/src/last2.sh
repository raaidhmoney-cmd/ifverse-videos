while [ ! -f out/last.log ]; do sleep 2; done
python3 a7_brick.py go > out/a7.log 2>&1
echo finished > out/last2.log

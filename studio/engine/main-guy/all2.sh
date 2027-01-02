cd /tmp/claude-0/s/954061900213/scratchpad/ig; while [ ! -f s/ambulance/done ]; do sleep 2; done
for n in "$@"; do rm -rf s/$n/web/frames s/$n/done; for i in 0 1 2 3; do node r.js $n f $i 4 & done; wait $(jobs -p); python3 mix.py $n; touch s/$n/done; bash hfb.sh $n > out/$n.log 2>&1; echo "READY $n"; done

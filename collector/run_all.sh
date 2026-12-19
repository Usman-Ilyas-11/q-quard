#!/bin/bash
cd ~/q-guard/collector
for mode in normal heavy burst; do
  echo "=== $mode ==="
  rm -rf ~/qg_test
  python3 collector.py ../data/$mode.csv 70 &
  CP=$!
  sleep 2
  python3 load_gen.py $mode
  wait $CP
done
echo "Done. Check ~/q-guard/data"

#!/bin/bash
NAME=${1:-real_dev}
cd ~/q-guard/collector
rm -rf ~/qg_test
python3 collector.py ../data/$NAME.csv 90 &
CP=$!
sleep 2
(cd ~/qg_test/appA && git clone --depth 1 https://github.com/psf/requests)
cp -r /usr/share/doc ~/qg_test/appB/doc 2>/dev/null
python3 -m venv ~/qg_test/appC/venv
~/qg_test/appC/venv/bin/pip install requests numpy
wait $CP
echo "Done: ../data/$NAME.csv"

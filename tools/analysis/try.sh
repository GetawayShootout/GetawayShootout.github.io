#!/bin/bash
# usage: try.sh <name> "<build args>" [play-seq]
N=$1; ARGS=$2; SEQ=${3:-"$(cat /home/claude/work/seq_play.txt)"}
cd /home/claude/work && rm -rf out_$N site_$N && python3 Getaway-mod/tools/build_map.py --only-new --out out_$N $ARGS | tail -1 && ./mksite.sh site_$N out_$N/GetawayShootoutScrapyard.data.unityweb && python3 play.py site_$N shots/$N "$SEQ" 26 | tail -1
grep -E 'UnityException|NullRef|IndexOutOf|Exception' shots/${N}_console.txt | cut -c1-200 | head -5

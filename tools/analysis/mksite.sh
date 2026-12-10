#!/bin/bash
# usage: mksite.sh <site_dir> <data.unityweb>
S=$1; D=$2; R=/home/claude/work/Getaway-mod
mkdir -p $S/Build
for f in index.html js json fonts favicon.ico 934bde36-a4a1-43d0-8b35-30f15feddbb4.png; do [ -e $S/$f ] || ln -s $R/$f $S/$f; done
cp $R/Build/GetawayShootoutPoki.json $S/Build/
ln -sf $R/Build/GetawayShootoutPoki.wasm.code.unityweb $S/Build/
ln -sf $R/Build/GetawayShootoutPoki.wasm.framework.unityweb $S/Build/
cp $D $S/Build/GetawayShootoutPoki.data.unityweb

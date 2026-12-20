#!/bin/sh
# One full refresh of Olympic Radar: new IJF results and the official world ranking, ratings, odds,
# a check against the IJF, pages, share images, page check.
# Run from the repo root:  sh src/la2028/radar/update.sh            (add "preview" for a build that opens from disk)
# The slow part is only the new events: fetch.py skips what is already in judo/raw, radar_data.py caches every event.
set -e
J=src/la2028/judo
R=src/la2028/radar
python3 $J/fetch.py
python3 $J/tidy.py
python3 $J/odds.py
python3 $R/radar_data.py
python3 $J/audit.py        # stops here if our copy differs from the IJF's own fight lists
python3 $R/build.py $1
NODE_PATH=$(npm root -g) node $R/og.js
NODE_PATH=$(npm root -g) node $R/check.js

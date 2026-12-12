#!/bin/sh
cd "$(dirname "$0")"
nice python3 build.py 60 > /dev/shm/grantradar-build.log 2>&1 || exit 1
git add docs
git commit -qm "Daily refresh $(date +%F)" && git push -q

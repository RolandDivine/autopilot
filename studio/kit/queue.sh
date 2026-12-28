#!/bin/bash
# renders every date listed in todo.txt, one at a time, forever
cd /home/claude/kit; while true; do d=$(head -1 todo.txt 2>/dev/null); if [ -z "$d" ]; then sleep 5; continue; fi; if pgrep -f 'build.py all' >/dev/null; then sleep 3; continue; fi; sed -i 1d todo.txt; python3 build.py all videos/$d-*.json >> r2.log 2>&1 || echo "FAIL $d" >> r2.log; done

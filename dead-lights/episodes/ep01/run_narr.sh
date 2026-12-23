#!/bin/bash
# Narrator with auto-resume: Chatterbox grows to ~6 GB after ~25 lines and gets OOM-killed on 8 GB machines.
# gen_narr.py skips lines already on disk, so we simply run it again until every narrator line exists.
cd "$(dirname "$0")"
need=$(python3 -c "from script import LINES; print(sum(1 for l in LINES if l[1] == 'N'))")
for i in 1 2 3 4 5 6 7 8; do
  /home/claude/tts2/venv/bin/python gen_narr.py >> narr.log 2>&1
  [ "$(ls audio/narr 2>/dev/null | wc -l)" -ge "$need" ] && break
done
echo NARR_FINISHED >> narr.log

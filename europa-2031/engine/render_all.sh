#!/bin/bash
cd "$(dirname "$0")"
cat ep_base.py ep_tail.py > ep_render.py
python3 ep_render.py h video_h.mp4 > render_h.log 2>&1
for n in 1 2 3 4 5 6; do python3 ep_render.py v part${n}_v.mp4 --part $n > render_p$n.log 2>&1; done
echo ALLDONE >> render_h.log

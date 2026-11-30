#!/bin/bash
cd /home/claude/ep01
python3 ep_render.py h video_h.mp4 > render_h.log 2>&1
for n in 1 2 3 4 5 6; do python3 ep_render.py v part${n}_v.mp4 --part $n > render_p$n.log 2>&1; done
python3 ep_render.py v /dev/null --frame 6.5 >/dev/null 2>&1
echo ALLDONE >> render_h.log

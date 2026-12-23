#!/bin/bash
# 16:9 and the 9:16 parts side by side (about 4 GB RAM together); finished files are skipped on a re-run
cd "$(dirname "$0")"
( [ -f video_h.ok ] || { python3 ep_render.py h video_h.mp4 > render_h.log 2>&1 && touch video_h.ok; } ) &
( for n in 1 2 3 4 5 6; do [ -f part$n.ok ] || { python3 ep_render.py v part${n}_v.mp4 --part $n > render_p$n.log 2>&1 && touch part$n.ok; }; done ) &
wait; echo ALLDONE > render.done

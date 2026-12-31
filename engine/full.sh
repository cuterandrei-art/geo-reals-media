#!/bin/bash
# randarea completa in doua jumatati, lipite fara recodare, plus sunetul
EP=$1; N=$(python3 -c "import json;print(json.load(open('$EP/timeline.json'))['total'])"); M=$(python3 -c "print(round($N/2,2))"); cd /home/claude/mt/engine
python3 render.py $EP $EP/p1.mp4 0 $M > $EP/r1.log 2>&1 & python3 render.py $EP $EP/p2.mp4 $M $N > $EP/r2.log 2>&1 & wait
printf "file '$EP/p1.mp4'\nfile '$EP/p2.mp4'\n" > $EP/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $EP/list.txt -i $EP/mix.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $EP/final.mp4 && echo FULL_OK >> $EP/r2.log

#!/bin/bash
# muzica (.ogg), vocile (.flac) si hartile (.json.gz) se pastreaza comprimate; motorul citeste .wav si .json
cd /home/claude/mt
find music ep* -name '*.ogg' -o -name '*.flac' | while read f; do w="${f%.*}.wav"; [ -f "$w" ] || ffmpeg -nostdin -y -v error -i "$f" "$w"; done
for f in data/*.json.gz; do [ -f "${f%.gz}" ] || gunzip -k "$f"; done

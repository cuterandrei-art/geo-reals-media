#!/bin/bash
# Chatterbox creste in memorie: repornim pana exista toate replicile
for i in 1 2 3 4 5 6 7 8; do /home/claude/tts2/venv/bin/python /home/claude/mt/engine/narr.py $1 >> $1/narr.log 2>&1; grep -q NARR_DONE $1/narr.log && break; done; echo FINISHED >> $1/narr.log

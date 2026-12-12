#!/usr/bin/env bash
set -o pipefail
cd /root/jarvis/projects/ather-gemini-reel
mkdir -p renders logs frames
LOG=logs/render.log
: > "$LOG"
echo "[$(date -u +%H:%M:%S)] start" >> "$LOG"
node scripts/render.mjs frames 0 413 >> "$LOG" 2>&1
RC=$?
echo "FRAMES_EXIT=$RC" >> "$LOG"
if [ "$RC" -eq 0 ]; then
  python3 scripts/mblur.py >> "$LOG" 2>&1
  echo "MBLUR_EXIT=$?" >> "$LOG"
  ffmpeg -hide_banner -loglevel error -y -framerate 30 -i frames/f%04d.png -i audio/track.wav \
    -c:v libx264 -pix_fmt yuv420p -crf 18 -preset ultrafast -c:a aac -b:a 192k -shortest \
    -movflags +faststart renders/ather-desk-gemini.mp4 >> "$LOG" 2>&1
  echo "FFMPEG_EXIT=$?" >> "$LOG"
  echo "[$(date -u +%H:%M:%S)] DONE" >> "$LOG"
else
  echo "[$(date -u +%H:%M:%S)] FAILED rc=$RC" >> "$LOG"
fi

#!/usr/bin/env bash
set -o pipefail
cd /root/jarvis/projects/ather-desk-reel
mkdir -p renders logs frames
LOG=logs/render.log
: > "$LOG"
echo "[$(date -u +%H:%M:%S)] start" >> "$LOG"
node scripts/render-reel.mjs /root/jarvis/projects/ather-desk-reel/frames 0 534 >> "$LOG" 2>&1
RC=$?
echo "FRAMES_EXIT=$RC" >> "$LOG"
if [ "$RC" -eq 0 ]; then
  ffmpeg -hide_banner -loglevel error -y -framerate 60 -i frames/f%04d.png -i audio/track.wav \
    -c:v libx264 -pix_fmt yuv420p -crf 18 -preset ultrafast -c:a aac -b:a 192k -shortest \
    -movflags +faststart renders/ather-desk-reel.mp4 >> "$LOG" 2>&1
  echo "FFMPEG_EXIT=$?" >> "$LOG"
  echo "[$(date -u +%H:%M:%S)] DONE $(date -u)" >> "$LOG"
else
  echo "[$(date -u +%H:%M:%S)] FAILED rc=$RC" >> "$LOG"
fi

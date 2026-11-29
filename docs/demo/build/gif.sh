#!/bin/sh
# README highlight GIF from canary-demo.mp4 (silent). The agents scene is left out because replay.gif covers it.
# Each part: start end speed (seconds in the final video).
set -e
D="$HOME/code/canary/docs/demo"; OUT="$HOME/code/canary/docs/screenshots/demo.gif"
W=${W:-960}; FPS=${FPS:-10}
fc=""; labels=""; i=0
for part in "24.0 33.5 1.5" "47.5 58.5 1.6" "61.5 72.0 1.4" "117.5 122.0 1" "131.0 137.0 1"; do
  set -- $part
  fc="$fc[0:v]trim=$1:$2,setpts=(PTS-STARTPTS)/$3,fps=$FPS,scale=$W:-1:flags=lanczos[p$i];"
  labels="$labels[p$i]"; i=$((i+1))
done
fc="${fc}${labels}concat=n=$i:v=1:a=0,split[x][y];[x]palettegen=max_colors=128:stats_mode=diff[pal];[y][pal]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle"
ffmpeg -v error -y -i "$D/canary-demo.mp4" -filter_complex "$fc" -loop 0 "$OUT"
ls -la "$OUT"

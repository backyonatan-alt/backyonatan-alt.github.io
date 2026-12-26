# usage: cut.sh <spine clip> <race frames dir> <out prefix>. Titles t0..t2.png and race frames come from ov.js
S="$1";R="$2";O="$3"
FC="[0:v]setpts=(PTS-STARTPTS)*0.6,fps=30[a];[1:v]setpts=(PTS-STARTPTS)*0.833,fps=30[b];[2:v]setpts=(PTS-STARTPTS)*0.54,fps=30[c];[a][4]overlay[A];[b][5]overlay[B];[c][6]overlay[C];[3:v]format=yuv420p,setpts=PTS-STARTPTS[D];[A][B][C][D]concat=n=4:v=1"
i(){ ffmpeg -v error -y -ss 0 -t 6.9 -i "$S" -ss 7.05 -t 8.9 -i "$S" -ss 16.05 -t 7.9 -i "$S" -framerate 30 -i "$R/%04d.jpg" -i t0.png -i t1.png -i t2.png -filter_complex "$FC$1[v]" -map "[v]" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart "$2"; }
i "" "$O-9x16.mp4" & i ",crop=1080:1350:0:290" "$O-4x5.mp4" & wait

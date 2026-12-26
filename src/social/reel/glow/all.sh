rm -rf o1350 o1920 ob
for j in "night 1920 o1920" "night 1350 o1350" "begin 1920 ob"; do for i in 0 1 2 3; do node g.js $j $i/4 & done; wait; done
for h in 1350 1920; do ffmpeg -y -loglevel error -framerate 30 -i o$h/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -movflags +faststart night-$h.mp4 & done; wait
V="[0:v]fps=30,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1"
for h in 1920 1350; do X=""; [ $h = 1350 ] && X=",crop=1080:1350:0:290"; ffmpeg -y -loglevel error -framerate 30 -i ob/%04d.jpg -framerate 30 -i ../begin/rf/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -filter_complex "$V$X[v]" -map "[v]" -map 2:a -shortest -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -movflags +faststart begin-$h.mp4 & done; wait; echo DONE

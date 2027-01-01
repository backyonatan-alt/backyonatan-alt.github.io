export NODE_PATH=$(npm root -g)
for h in 1350 1920; do rm -rf f$h; for i in 0 1 2 3; do node fr.js $h f$h $i/4 & done; wait
ffmpeg -y -loglevel error -framerate 30 -i f$h/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -movflags +faststart pair-$h.mp4; done; ls -la *.mp4

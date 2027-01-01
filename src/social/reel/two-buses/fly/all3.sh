export NODE_PATH=$(npm root -g);H=$1;rm -rf g$H;for i in 0 1; do node fr3.js $H g$H $i/2 & done;wait
ffmpeg -y -v error -framerate 30 -i g$H/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -c:a aac -movflags +faststart out-$H.mp4;echo done $H

rm -rf fr; for i in 0 1 2 3; do node g.js fr $i/4 & done; wait
ffmpeg -y -loglevel error -framerate 30 -i fr/%04d.jpg -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -movflags +faststart 9x16.mp4
ffmpeg -y -loglevel error -i 9x16.mp4 -vf crop=1080:1350:0:290 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a copy -movflags +faststart 4x5.mp4; echo done

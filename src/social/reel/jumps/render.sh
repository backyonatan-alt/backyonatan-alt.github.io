# render.sh <work dir> <fontsource dir> <audio wav> <out prefix>: both cuts. Frames are redrawn every time.
set -e; cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g)
for f in 916 45; do rm -rf $1/f$f; for i in 0 1 2 3; do SHARD=$i/4 node reel.js $2 $1/f$f $f & done; wait
 n=4x5; [ $f = 916 ] && n=9x16
 ffmpeg -v error -y -framerate 30 -i $1/f$f/%04d.jpg -i $3 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart -map_metadata -1 $4-$n.mp4; done

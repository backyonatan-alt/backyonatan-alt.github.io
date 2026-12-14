#!/bin/bash
# Cuts the Ben Gurion launch reel from Yonatan's phone screen recordings (rec1..rec7.mp4).
# usage: cut.sh <raw dir> <work dir> <out.mp4> [45]
set -e
R=$1; WK=$2; OUT=$3; M=$4
mkdir -p $WK; HERE=$(dirname "$0")
node $HERE/overlays.js $WK $M
if [ "$M" = 45 ]; then H=1350; else H=1920; fi
# seg: name file start end speed yoff(4:5 only)
seg(){ n=$1; f=$R/$2.mp4; s=$3; e=$4; sp=$5; yo=$6
  w=$(ffprobe -v error -select_streams v -show_entries stream=width -of csv=p=0 $f)
  if [ $w = 1180 ]; then c="crop=1155:2053:12:338"; else c="crop=579:1030:6:170"; fi
  if [ "$M" = 45 ]; then post=",crop=1080:1350:0:$yo"; else post=""; fi
  ffmpeg -v error -y -ss $s -to $e -i $f -i $WK/$n.png -filter_complex "[0:v]$c,scale=1080:1920:flags=lanczos,setpts=PTS/$sp,fps=30$post[v];[v][1:v]overlay=0:0[o]" -map "[o]" -an -c:v libx264 -crf 18 -pix_fmt yuv420p $WK/$n.mp4; }
seg a1 rec2 0 12 2.4 285
seg a2 rec2 47.5 58.6 2.5 285
seg b rec3 0 5.6 1.4 500
seg c rec1 0.3 10.3 2 285
seg d rec5 5 11 1.5 285
seg e rec6 3.6 13 3 285
ffmpeg -v error -y -loop 1 -t 3 -i $WK/end.png -vf "fps=30,scale=1080:$H" -c:v libx264 -crf 18 -pix_fmt yuv420p $WK/end.mp4
printf "file a1.mp4\nfile a2.mp4\nfile b.mp4\nfile c.mp4\nfile d.mp4\nfile e.mp4\nfile end.mp4\n" > $WK/list.txt
ffmpeg -v error -y -f concat -i $WK/list.txt -c:v libx264 -crf 21 -pix_fmt yuv420p -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT

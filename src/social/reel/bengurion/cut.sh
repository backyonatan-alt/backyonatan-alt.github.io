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
# Real speed (Yonatan, 14 Dec: the fast version was jumpy), soft fades between shots.
# 15 Dec re-records (English interface): new1 = El Al landing from Budapest in follow mode,
# new3 = tap a Transavia plane, card opens, follow. The landing stops at 68.3, before the
# "landed" snap. rec2/rec3 (night landing, tail-first taxi) are no longer used.
seg a1 new1 59.3 63.8 1 285
seg a2 new1 63.8 68.3 1 285
# starts at 5.7: before that his finger drags the map and the view jumps to the plane (shaky)
seg b new3 5.7 10.9 1 500
# Gate zoom: new4 (15 Dec, his third try) is three smooth pinches with two short pauses.
# The pauses are cut out (the frames there are identical, so the joins do not jump).
# Earlier tries: rec1 hand zoom (too shaky), then push-ins on two stills.
zoomseg(){ f=$R/new4.mp4; if [ "$M" = 45 ]; then post=",crop=1080:1350:0:285"; else post=""; fi
  ffmpeg -v error -y -i $f -i $WK/c.png -filter_complex "[0:v]select='between(t,0.5,3.28)+between(t,3.85,5.68)+between(t,6.25,9.7)',setpts=N/60/TB,crop=1155:2053:12:338,scale=1080:1920:flags=lanczos,fps=30$post[v];[v][1:v]overlay=0:0[o]" -map "[o]" -an -c:v libx264 -crf 18 -pix_fmt yuv420p $WK/c.mp4; }
zoomseg
seg d rec5 5.3 10.5 1 285
seg e rec6 7 11.2 1 285
ffmpeg -v error -y -loop 1 -t 3.4 -i $WK/end.png -vf "fps=30,scale=1080:$H" -c:v libx264 -crf 18 -pix_fmt yuv420p $WK/end.mp4
# a1+a2 are one continuous shot: plain join. Everything else gets a 0.4 s crossfade.
printf "file a1.mp4\nfile a2.mp4\n" > $WK/list.txt
ffmpeg -v error -y -f concat -i $WK/list.txt -c copy $WK/a.mp4
python3 - $WK $OUT <<'P'
import subprocess,sys
wk,out=sys.argv[1],sys.argv[2]; names=['a','b','c','d','e','end']; X=0.4
dur=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{wk}/{n}.mp4'])) for n in names]
fc=[];last='0:v';off=0
for i in range(1,len(names)):
    off+=dur[i-1]-X
    fc.append(f'[{last}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[x{i}]'); last=f'x{i}'
cmd=['ffmpeg','-v','error','-y']
for n in names: cmd+=['-i',f'{wk}/{n}.mp4']
cmd+=['-filter_complex',';'.join(fc),'-map',f'[{last}]','-c:v','libx264','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',out]
subprocess.check_call(cmd)
P
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT

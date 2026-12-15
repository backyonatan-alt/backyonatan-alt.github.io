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
seg b new3 3.5 8.7 1 500
# Gate zoom: Yonatan found his hand zoom shaky (15 Dec). Two still frames of rec1 (wide view,
# then the gate) with a slow steady push-in each, crossfaded, instead of the finger zoom.
still(){ n=$1; f=$R/$2.mp4; t=$3; z=$4; d=$5; yo=$6; N=$(python3 -c "print(int($d*30))")
  if [ "$M" = 45 ]; then post=",crop=1080:1350:0:$yo"; else post=""; fi
  ffmpeg -v error -y -ss $t -i $f -frames:v 1 -vf "crop=1155:2053:12:338,scale=4320:7680:flags=lanczos" $WK/$n-still.png
  ffmpeg -v error -y -loop 1 -i $WK/$n-still.png -i $WK/c.png -filter_complex "[0:v]zoompan=z='1+($z-1)*on/$N':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$N:s=1080x1920:fps=30$post[v];[v][1:v]overlay=0:0[o]" -map "[o]" -frames:v $N -an -c:v libx264 -crf 18 -pix_fmt yuv420p $WK/$n.mp4; }
still c1 rec1 0.4 1.35 3.8 285
still c2 rec1 10.2 1.12 4.2 285
seg d rec5 5.3 10.5 1 285
seg e rec6 7 11.2 1 285
ffmpeg -v error -y -loop 1 -t 3.4 -i $WK/end.png -vf "fps=30,scale=1080:$H" -c:v libx264 -crf 18 -pix_fmt yuv420p $WK/end.mp4
# a1+a2 are one continuous shot: plain join. Everything else gets a 0.4 s crossfade.
printf "file a1.mp4\nfile a2.mp4\n" > $WK/list.txt
ffmpeg -v error -y -f concat -i $WK/list.txt -c copy $WK/a.mp4
python3 - $WK $OUT <<'P'
import subprocess,sys
wk,out=sys.argv[1],sys.argv[2]; names=['a','b','c1','c2','d','e','end']; X=0.4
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

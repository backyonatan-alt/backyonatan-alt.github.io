# audio.sh <memo wav> <out wav>: his voice memo of 30 Dec 2026, cut to the reel (38 s)
ffmpeg -v error -y -ss 0.25 -i $1 -af "atrim=0:35.65,highpass=f=70,afade=in:d=0.05,afade=out:st=35.4:d=0.25,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,apad=whole_dur=38" -ac 2 $2

"""Finds hard cuts and blinks in a reel. usage: python3 check_cuts.py video.mp4 [more.mp4]
Yonatan, 1 Jan 2027: transitions between parts must be soft. Run on every cut before he sees it.
Measures how much the picture changes from frame to frame; a sudden change in that (over LIMIT) is a hard cut or a blink.
Scale: his "too coarse" cut scored 8.1, the one he approved 2.7. It cannot judge taste: also look at the frames around each join."""
import subprocess,sys,numpy as np
LIMIT=4;bad=0
for f in sys.argv[1:]:
    fps=eval(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=108:192','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,192,108).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2));j=np.abs(np.diff(d));out=[]
    for i in np.argsort(-j):
        if j[i]<LIMIT: break
        t=(i+1)/fps
        if all(abs(t-o[0])>.2 for o in out): out.append((t,j[i]))
    print(f"{f.split('/')[-1]}: max {j.max():.1f}",'OK' if not out else 'HARD at '+', '.join(f'{t:.1f}s ({v:.0f})' for t,v in sorted(out)));bad|=bool(out)
sys.exit(bad)

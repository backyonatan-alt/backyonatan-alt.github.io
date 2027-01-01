#!/usr/bin/env python3
"""Ben Gurion launch reel with Yonatan's voice (memo of 15 Dec 2026).
usage: voice.py <raw dir> <work dir> <out.mp4> [45]
Shots are timed to the pauses in his memo. Subtitles follow the script wording:
nobody here can hear Hebrew, so he confirms the wording. 0.9 s of silence is added
before "at night the lights come on" so the gate zoom can finish."""
import subprocess, sys, json, os
R, WK, OUT = sys.argv[1:4]; M45 = len(sys.argv) > 4 and sys.argv[4] == '45'
HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(WK, exist_ok=True)
H = 1350 if M45 else 1920
def sh(*a): subprocess.check_call(list(a))
# subtitles: key -> (start, end, text) on the reel clock
SUBS = {
 's1': (0.40, 2.45, 'שאבתי השראה<br>מפרויקטים דומים בחו״ל'),
 's1b': (2.45, 4.75, 'והחלטתי שאני חייב<br>לבנות אחד משלנו'),
 's2': (5.10, 8.00, 'קבלו את נתב״ג ב-3D'),
 's3': (8.15, 10.85, 'המטוסים אמיתיים, בזמן אמת'),
 's4': (11.30, 15.75, 'אפשר להתקרב, מכל שדה התעופה<br>ועד שער העלייה למטוס'),
 's5': (16.90, 18.75, 'בלילה האורות נדלקים'),
 's6': (19.15, 22.20, 'ויש גם אירועי עבר,<br>והאזנה לפיקוח הטיסה'),
}
json.dump({k: [v[2]] for k, v in SUBS.items()}, open(f'{WK}/tx.json', 'w'), ensure_ascii=False)
env = dict(os.environ, TXJSON=f'{WK}/tx.json')
subprocess.check_call(['node', f'{HERE}/overlays.js', WK] + (['45'] if M45 else []), env=env)
HI, LO = 'crop=1155:2053:12:338', 'crop=579:1030:6:170'
def post(yo): return f',crop=1080:1350:0:{yo}' if M45 else ''
def seg(n, f, s, e, crop, yo=285, pre=''):
    sh('ffmpeg','-v','error','-y','-ss',str(s),'-to',str(e),'-i',f'{R}/{f}.mp4','-vf',
       f'{pre}{crop},scale=1080:1920:flags=lanczos,fps=30{post(yo)}','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{WK}/{n}.mp4')
seg('a', 'new1', 60.05, 68.3, LO)            # El Al landing, 8.25 s
seg('b', 'new3', 5.7, 9.3, HI, 500)          # card open, follow zoom, 3.6 s
# gate zoom: pauses between his three pinches removed, then 1.1x -> about 6.05 s
sh('ffmpeg','-v','error','-y','-i',f'{R}/new4.mp4','-vf',
   "select='between(t,1.25,3.28)+between(t,3.85,5.68)+between(t,6.25,9.05)',setpts=N/60/TB/1.1,"
   f"{HI},scale=1080:1920:flags=lanczos,fps=30{post(285)}",'-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{WK}/c.mp4')
seg('d', 'rec5', 5.9, 8.6, HI)               # lights come on, 2.7 s
seg('e', 'rec6', 7, 11.4, LO)                # luggage crisis replay, 4.4 s
sh('ffmpeg','-v','error','-y','-loop','1','-t','3.4','-i',f'{WK}/end.png','-vf',f'fps=30,scale=1080:{H}','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',f'{WK}/end.mp4')
names = ['a','b','c','d','e','end']; X = 0.4
dur = [float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{WK}/{n}.mp4'])) for n in names]
fc = []; last = '0:v'; off = 0
for i in range(1, len(names)):
    off += dur[i-1] - X
    fc.append(f'[{last}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[x{i}]'); last = f'x{i}'
total = off + dur[-1]
cmd = ['ffmpeg','-v','error','-y']
for n in names: cmd += ['-i', f'{WK}/{n}.mp4']
keys = list(SUBS)
for k in keys: cmd += ['-i', f'{WK}/{k}.png']
for j, k in enumerate(keys):
    s, e, _ = SUBS[k]
    fc.append(f"[{last}][{len(names)+j}:v]overlay=0:0:enable='between(t,{s},{e})'[s{j}]"); last = f's{j}'
# voice: memo 0.75-16.6, 0.9 s of silence, memo 16.6-23.0
ai = len(names) + len(keys)
cmd += ['-i', f'{R}/voice.m4a']
fc.append(f'[{ai}:a]atrim=0.75:16.6,asetpts=PTS-STARTPTS[v1];[{ai}:a]atrim=16.6:23.0,asetpts=PTS-STARTPTS,adelay=900:all=1[v2];'
          f'[v1][v2]concat=n=2:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11,apad[au]')
cmd += ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-map', '[au]', '-t', f'{total:.3f}',
        '-c:v','libx264','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart', OUT]
subprocess.check_call(cmd); print(round(total, 2))

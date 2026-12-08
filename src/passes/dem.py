"""Relief grid and shaded texture for the passes 3D draft.
python3 -I dem.py <srtm tiles dir> <out dir>
Tiles: SRTM 1 arc-second .hgt.gz, N31-N33, E034-E035 (see src/streams/README.md for the download)."""
import sys, gzip, json, numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
LA0, LA1, LO0, LO1 = 31.30, 33.35, 34.25, 35.95
rows = []
for la in (33, 32, 31):
    row = []
    for lo in (34, 35):
        a = np.frombuffer(gzip.open(f'{src}/N{la}E0{lo}.hgt.gz').read(), '>i2').reshape(3601, 3601)
        row.append(a[:3600, :3600])
    rows.append(np.hstack(row))
Z = np.vstack(rows).astype(np.float32)          # top-left = 34N,34E, 1"
Z[Z < -1000] = 0
Z = Z.clip(-440, None)
r0, r1 = int((34 - LA1) * 3600), int((34 - LA0) * 3600)
c0, c1 = int((LO0 - 34) * 3600), int((LO1 - 34) * 3600)
Z = Z[r0:r1, c0:c1]
def down(a, k):
    h, w = a.shape[0] // k * k, a.shape[1] // k * k
    return a[:h, :w].reshape(h // k, k, w // k, k).mean((1, 3))
T = down(Z, 3)      # texture grid, 3"
# sea: exact zero blocks west of the coast (flood from the west edge)
sea = np.zeros(T.shape, bool)
flat = T < 2.5
for i in range(T.shape[0]):
    j = 0
    while j < T.shape[1] and flat[i, j]: j += 1
    sea[i, :j] = True
T[sea] = 0
M = down(T, 2)      # mesh grid, 6"
# hillshade, light from the north-west, vertical x6
EX = 6.0
dy = 92.6; dx = 92.6 * np.cos(np.radians(32.3))
gy, gx = np.gradient(T * EX, dy, dx)
az, alt = np.radians(315), np.radians(42)
lx, ly, lz = np.sin(az) * np.cos(alt), np.cos(az) * np.cos(alt), np.sin(alt)
n = np.sqrt(gx * gx + gy * gy + 1)
sh = (-gx * lx + gy * ly + lz) / n          # rows run south, so north-facing slope has gy>0
sh = np.clip(sh, 0, 1)
sh = 0.28 + 0.72 * (sh / np.sin(alt)).clip(0, 1.25) / 1.25
# pale tint by height
stops = [(-430, (196, 205, 200)), (-200, (214, 219, 208)), (0, (226, 228, 212)), (150, (236, 230, 210)),
         (400, (228, 212, 182)), (700, (212, 190, 158)), (1000, (196, 172, 142)), (2800, (245, 243, 240))]
hs = np.array([s[0] for s in stops], np.float32)
rgb = np.stack([np.interp(T, hs, [s[1][k] for s in stops]) for k in range(3)], -1)
rgb = rgb * (sh[..., None] * 1.22).clip(0, 1.12)
rgb[sea] = (176, 200, 216)
Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).save(f'{out}/tex.png')
(M + 1000).clip(0, 65535).astype('<u2').tofile(f'{out}/dem.bin')
json.dump({'w': M.shape[1], 'h': M.shape[0], 'la0': LA0, 'la1': LA1, 'lo0': LO0, 'lo1': LO1}, open(f'{out}/dem.json', 'w'))
print(M.shape, T.shape, M.min(), M.max())

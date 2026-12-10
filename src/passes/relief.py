"""Relief grid and three shaded textures (styles a, b, c) for the passes 3D design options.
python3 -I relief.py <srtm tiles dir> <out dir>
Writes dem.bin (uint16, metres + 1000, 4 arc-second grid), dem.json, tex_a.png, tex_b.png, tex_c.png (2 arc-second)."""
import sys, gzip, json, numpy as np
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
LA0, LA1, LO0, LO1 = 31.30, 33.35, 34.25, 35.95
rows = []
for la in (33, 32, 31):
    rows.append(np.hstack([np.frombuffer(gzip.open(f'{src}/N{la}E0{lo}.hgt.gz').read(), '>i2').reshape(3601, 3601)[:3600, :3600] for lo in (34, 35)]))
Z = np.vstack(rows).astype(np.float32)
Z[Z < -1000] = 0; Z = Z.clip(-440, None)
Z = Z[int((34 - LA1) * 3600):int((34 - LA0) * 3600), int((LO0 - 34) * 3600):int((LO1 - 34) * 3600)]
def down(a, k):
    h, w = a.shape[0] // k * k, a.shape[1] // k * k
    return a[:h, :w].reshape(h // k, k, w // k, k).mean((1, 3))
def blur(a, r):                       # box blur twice, radius r pixels
    for _ in range(2):
        for ax in (0, 1):
            p = np.concatenate([np.repeat(a.take([0], ax), r + 1, ax), a, np.repeat(a.take([-1], ax), r, ax)], ax)
            c = np.cumsum(p, ax, dtype=np.float64)
            n = a.shape[ax]
            a = ((c.take(range(2 * r + 1, 2 * r + 1 + n), ax) - c.take(range(0, n), ax)) / (2 * r + 1)).astype(np.float32)
    return a
T = down(Z, 2)                        # 2 arc-seconds, about 62 m
H, W = T.shape
sea = np.zeros(T.shape, bool)
for i in range(H):
    j = 0
    while j < W and T[i, j] < 2.5: j += 1
    sea[i, :j] = True
T[sea] = 0
DY = 61.7; DX = 61.7 * np.cos(np.radians(32.3)); EX = 5.0
gy, gx = np.gradient(T, DY, DX)
lake = blur(((np.abs(gx) + np.abs(gy) < 1e-4) & (T < -150)).astype(np.float32), 4) > 0.7     # flat and below sea level
# Kinneret and Dead Sea: the survey (Feb 2000) is noisy over water, so take everything up to 5 m above the most common level in a box around each lake
for a0, a1, o0, o1 in ((32.69, 32.90, 35.50, 35.66), (31.30, 31.78, 35.33, 35.60)):
    r0, r1, c0, c1 = int((LA1 - a1) * 1800), int((LA1 - a0) * 1800), int((o0 - LO0) * 1800), int((o1 - LO0) * 1800)
    v = T[r0:r1, c0:c1]; u, n_ = np.unique(np.round(v), return_counts=True); lev = u[n_.argmax()]
    m = blur((v <= lev + 5).astype(np.float32), 6) > 0.5
    im_ = Image.fromarray((np.pad(m, 1) * 255).astype(np.uint8)).copy(); ImageDraw.floodfill(im_, (0, 0), 128); m = np.array(im_)[1:-1, 1:-1] != 128      # fill the holes
    v[m] = lev; lake[r0:r1, c0:c1] |= m; print('lake level', lev, 'px', int(m.sum()))
gy, gx = np.gradient(T, DY, DX)
water = sea | lake
# light from the north-west
az, alt = np.radians(318), np.radians(38)
lx, ly, lz = np.sin(az) * np.cos(alt), np.cos(az) * np.cos(alt), np.sin(alt)
n = np.sqrt((gx * EX) ** 2 + (gy * EX) ** 2 + 1)
lam = ((-gx * EX * lx + gy * EX * ly + lz) / n).clip(0, 1) / np.sin(alt)        # 1 on flat ground
# cast shadows: march toward the light (north-west = up and left in the grid)
Zx = T * EX; shadow = np.zeros(T.shape, np.float32); rise = np.tan(alt) * np.hypot(DX, DY)
for k in range(1, 70):
    s = np.full(T.shape, -1e9, np.float32); s[k:, k:] = Zx[:-k, :-k]
    shadow = np.maximum(shadow, ((s - k * rise) > Zx + 4).astype(np.float32))
shadow = blur(shadow, 2)
ao = ((T - blur(T, 6)) / 40).clip(-1, 1) * 0.5 + ((T - blur(T, 30)) / 160).clip(-1, 1) * 0.5      # valleys negative, ridges positive
coast = blur(water.astype(np.float32), 18)          # 0 inland, 1 open water
def ramp(stops):
    hs = np.array([s[0] for s in stops], np.float32)
    return np.stack([np.interp(T, hs, [s[1][k] for s in stops]) for k in range(3)], -1).astype(np.float32)
def mix(a, b, t): return a + (np.array(b, np.float32) - a) * t[..., None]
def save(rgb, name): Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).save(f'{out}/{name}', optimize=False)

# A: vivid atlas
rgb = ramp([(-430, (30, 104, 88)), (-250, (44, 132, 86)), (-60, (62, 156, 78)), (0, (58, 156, 76)), (50, (92, 174, 76)), (140, (156, 196, 84)),
            (280, (230, 204, 88)), (450, (240, 170, 66)), (650, (222, 122, 52)), (900, (188, 82, 44)), (1300, (146, 60, 44)), (2000, (190, 160, 150)), (2600, (250, 248, 246))])
light = (0.50 + 0.62 * lam) * (1 - 0.42 * shadow) * (1 + 0.22 * ao)
rgb = rgb * light[..., None]
rgb = mix(rgb, (255, 244, 200), (lam - 1).clip(0, 0.3) * 0.9)            # warm highlights on lit slopes
w = np.stack([np.interp(coast, [0.5, 0.75, 1], [c0, c1, c2]) for c0, c1, c2 in ((120, 40, 14), (214, 168, 108), (220, 206, 168))], -1)
rgb[water] = w[water]
save(rgb, 'tex_a.png')

# B: night
rgb = ramp([(-430, (10, 20, 34)), (0, (20, 32, 50)), (300, (34, 48, 70)), (700, (52, 66, 92)), (1200, (76, 88, 112)), (2600, (150, 160, 180))])
light = (0.34 + 0.95 * lam) * (1 - 0.55 * shadow) * (1 + 0.3 * ao)
rgb = rgb * light[..., None]
rgb = mix(rgb, (120, 160, 210), (lam - 1).clip(0, 0.3) * 0.5)
w = np.stack([np.interp(coast, [0.5, 0.62, 1], [c0, c1, c2]) for c0, c1, c2 in ((40, 9, 5), (86, 20, 9), (110, 32, 16))], -1)
rgb[water] = w[water]
save(rgb, 'tex_b.png')

# C: white model
rgb = np.full(T.shape + (3,), (250, 247, 240), np.float32)
light = (0.56 + 0.50 * lam) * (1 - 0.40 * shadow) * (1 + 0.16 * ao)
rgb = rgb * light[..., None]
rgb = mix(rgb, (120, 130, 150), (shadow * 0.25))                          # cool shadows
w = np.stack([np.interp(coast, [0.5, 0.8, 1], [c0, c1, c2]) for c0, c1, c2 in ((150, 176, 190), (202, 214, 222), (226, 232, 236))], -1)
rgb[water] = w[water]
save(rgb, 'tex_c.png')

# D: natural terrain (A made realistic): olive plains, khaki and brown hills, drier toward the south and the Jordan valley
rgb = ramp([(-430, (176, 164, 124)), (-250, (160, 158, 112)), (-100, (132, 148, 92)), (0, (104, 136, 78)), (60, (112, 142, 80)), (160, (138, 152, 90)),
            (300, (166, 160, 104)), (480, (178, 154, 106)), (700, (164, 132, 92)), (950, (140, 108, 80)), (1400, (118, 92, 74)), (2000, (170, 160, 150)), (2600, (246, 246, 246))])
lat = (LA1 - (np.arange(H) + .5) / H * (LA1 - LA0))[:, None] * np.ones((1, W), np.float32)
dry = ((31.75 - lat) / 0.45).clip(0, 1) * 0.6
rgb = mix(rgb, (190, 168, 124), dry)
light = (0.50 + 0.56 * lam) * (1 - 0.40 * shadow) * (1 + 0.20 * ao)
rgb = rgb * light[..., None]
w = np.stack([np.interp(coast, [0.5, 0.66, 1], [c0, c1, c2]) for c0, c1, c2 in ((84, 52, 34), (146, 104, 80), (160, 136, 116))], -1)
rgb[water] = w[water]
save(rgb, 'tex_d.png')

# E: streams-story look: near-black stage, land a shade lighter with a faint relief
rgb = np.full(T.shape + (3,), (13, 19, 33), np.float32)
light = (0.62 + 0.55 * lam) * (1 - 0.30 * shadow) * (1 + 0.25 * ao)
rgb = rgb * light[..., None] + ((T.clip(0, 1200) / 1200) * 10)[..., None]
rgb[water] = (6, 10, 19)
save(rgb, 'tex_e.png')

# F: "model on a dark table" look (Yonatan's reference, 10 Dec): dry grass plains, moss hills, red rock on steep slopes, slate water
rgb = ramp([(-430, (150, 140, 104)), (-200, (158, 152, 108)), (0, (172, 168, 112)), (60, (166, 164, 106)), (150, (140, 146, 88)), (280, (112, 124, 70)),
            (450, (98, 110, 62)), (650, (112, 106, 64)), (850, (126, 96, 66)), (1200, (120, 84, 64)), (2000, (150, 138, 128)), (2600, (230, 228, 224))])
rs = np.random.RandomState(7)
def cloud(r): return blur(rs.rand(*T.shape).astype(np.float32), r) - 0.5
rgb = rgb * (1 + 1.6 * cloud(40) + 1.0 * cloud(10))[..., None]          # soft mottling, like grass in patches
slope = np.hypot(gx, gy)
rgb = mix(rgb, (142, 86, 64), ((slope - 0.22) / 0.35).clip(0, 1) * 0.75)   # bare red rock where it is steep
rgb = mix(rgb, (176, 160, 118), dry * 0.8)
light = (0.56 + 0.50 * lam) * (1 - 0.34 * shadow) * (1 + 0.22 * ao)
rgb = rgb * light[..., None]
w = np.stack([np.interp(coast, [0.5, 0.64, 1], [c0, c1, c2]) for c0, c1, c2 in ((96, 58, 34), (128, 88, 56), (146, 112, 82))], -1)
rgb[water] = w[water]
save(rgb, 'tex_f.png')

M = down(T, 2)
(M + 1000).clip(0, 65535).astype('<u2').tofile(f'{out}/dem.bin')
json.dump({'w': M.shape[1], 'h': M.shape[0], 'la0': LA0, 'la1': LA1, 'lo0': LO0, 'lo1': LO1}, open(f'{out}/dem.json', 'w'))
print('mesh', M.shape, 'texture', T.shape, 'lake px', int(lake.sum()))

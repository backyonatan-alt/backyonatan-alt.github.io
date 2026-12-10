"""The Yarkon is a river only from its springs at Tel Afek (Rosh HaAyin) to the sea. Upstream of them, Nahal Kanah, Nahal Shilo and the
wadis that feed them are dry most of the year. Yonatan asked (10 Dec) that the map show this, so the flow-model lines upstream of the
springs are drawn as dry wadis (thin and dashed on the page).
dry(streams) takes streams.json rows [name, km2, [lon,lat,...], ...] and returns, for each row, a list of [ll, dry] pieces."""
SPRING_LO = 34.932   # Tel Afek, the springs; east of it the Yarkon basin is dry
SOUTH_LA = 32.0      # the Ayalon branch (Latrun, Modiin) joins the Yarkon in Tel Aviv, not at the springs; it is left as it was

def basin(S):
    """Rows whose water reaches Nahal Yarkon, following segment ends to the next segment's start."""
    key = lambda lo, la: (round(lo, 4), round(la, 4))
    start = {}
    for k, s in enumerate(S): start.setdefault(key(s[2][0], s[2][1]), []).append(k)
    down = {k: [j for j in start.get(key(s[2][-2], s[2][-1]), []) if j != k] for k, s in enumerate(S)}
    # a segment can also end on the middle of a longer one
    mid = {}
    for k, s in enumerate(S):
        for i in range(2, len(s[2]) - 2, 2): mid.setdefault(key(s[2][i], s[2][i + 1]), []).append(k)
    for k, s in enumerate(S):
        if not down[k]: down[k] = [j for j in mid.get(key(s[2][-2], s[2][-1]), []) if j != k]
    memo = {}
    def reach(k, seen=()):
        if k in memo: return memo[k]
        if S[k][0] == 'נחל ירקון': memo[k] = True; return True
        r = any(reach(j, seen + (k,)) for j in down[k] if j not in seen)
        memo[k] = r; return r
    return {k for k in range(len(S)) if reach(k)}

def dry(S):
    B = basin(S); out = []
    for k, s in enumerate(S):
        ll = s[2]
        if k not in B or s[0] == 'נחל ירקון': out.append([[ll, 0]]); continue
        pieces, cur, cd = [], [], None
        for i in range(0, len(ll), 2):
            d = 1 if ll[i] > SPRING_LO and ll[i + 1] > SOUTH_LA else 0
            if cd is not None and d != cd:
                cur += ll[i:i + 2]; pieces.append([cur, cd]); cur = ll[i - 2:i]   # overlap one point so the line stays joined
            cur += ll[i:i + 2]; cd = d
        if len(cur) >= 4: pieces.append([cur, cd])
        out.append(pieces)
    return out

if __name__ == '__main__':
    import json, sys
    S = json.load(open(sys.argv[1], encoding='utf-8'))
    B = basin(S); print('yarkon basin rows', len(B), sorted({S[k][0] for k in B}))

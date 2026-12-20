"""Download senior individual IJF results 2012-2026 from data.ijf.org.

python3 fetch.py            # event lists + contests, skips events already saved
Raw files go to raw/ (gitignored): raw/lists/YYYY.json, raw/events/ID.json.gz (every contest),
raw/results/ID.json.gz (top 8 per weight). Run it again to fill gaps or add new events.
"""
import gzip, json, os, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'raw')
API = 'https://data.ijf.org/api/get_json'
PAUSE = 1.5  # seconds between requests

# rank_name -> tier code. Anything else is skipped.
TIERS = {
    'Olympic Games': 'OG', 'World Championships': 'WC', 'Masters': 'MS',
    'Grand Slam': 'GS', 'Grand Prix': 'GP',
    'European Championships': 'CC', 'Asian Championships': 'CC', 'African Championships': 'CC',
    'Panamerica Championships': 'CC', 'Oceanian Championships': 'CC',
    'European Open': 'CO', 'Asian Open': 'CO', 'African Open': 'CO', 'Panamerica Open': 'CO',
    'Oceanian Open': 'CO', 'World Cup': 'CO',
}
SKIP_WORDS = ('congress', 'test event', 'small states', 'ibsa', 'kata', 'team', 'east asian', 'military', 'cadet', 'junior')


def get(params):
    q = urllib.parse.urlencode({f'params[{k}]': v for k, v in params.items()})
    for attempt in range(5):
        try:
            req = urllib.request.Request(f'{API}?{q}', headers={'User-Agent': 'Mozilla/5.0 (data-stories research)', 'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception as e:  # network hiccup, back off
            print('  retry', attempt, e, file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(params)


def events():
    out = []
    for y in range(2012, 2027):
        p = os.path.join(RAW, 'lists', f'{y}.json')
        if not os.path.exists(p) or y >= 2026:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'wb').write(get({'action': 'competition.get_list', 'year': y}))
            time.sleep(PAUSE)
        for c in json.load(open(p)):
            name = c['name'].lower()
            if (c['rank_name'] in TIERS and c['is_teams'] == '0' and 'sen' in (c['ages'] or [])
                    and c['has_results'] != '0' and not any(w in name for w in SKIP_WORDS)):
                out.append(dict(id=c['id_competition'], date=c['date_from'].replace('/', '-'),
                                name=c['name'].strip(), tier=TIERS[c['rank_name']], rank=c['rank_name'],
                                country=c['country_short'], city=(c.get('city') or '').strip()))
    return out


def main():
    evs = events()
    json.dump(evs, open(os.path.join(HERE, 'events.json'), 'w'), indent=0, ensure_ascii=False)
    print(len(evs), 'events')
    os.makedirs(os.path.join(RAW, 'events'), exist_ok=True)
    for i, e in enumerate(evs):
        p = os.path.join(RAW, 'events', e['id'] + '.json.gz')
        if os.path.exists(p):
            continue
        data = get({'action': 'contest.find', 'id_competition': e['id'], 'id_weight': 0,
                    'order_by': 'cnum', 'limit': 0})
        with gzip.open(p, 'wb') as f:
            f.write(data)
        print(i, e['date'], e['tier'], e['name'], len(data) // 1024, 'KB', flush=True)
        time.sleep(PAUSE)
    # final placings (top 8 per weight) for each event
    os.makedirs(os.path.join(RAW, 'results'), exist_ok=True)
    for e in evs:
        p = os.path.join(RAW, 'results', e['id'] + '.json.gz')
        if os.path.exists(p):
            continue
        with gzip.open(p, 'wb') as f:
            f.write(get({'action': 'competition.results', 'id_competition': e['id']}))
        time.sleep(PAUSE)


if __name__ == '__main__':
    main()

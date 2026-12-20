"""Writes la_cards.json: one card per Israeli LA 2028 candidate, with the comparison group from
world/world.json (athletes worldwide at the same point of an Olympic cycle, 2012-2024 Games).
Sport-specific group when it has 15+ athletes, else all four sports pooled."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
w = json.load(open(f'{H}/world/world.json'))
E = w['erows']
def bk(x): return 'gold' if x['best'] == 'G' else ('multi' if x['n'] >= 2 else 'single')
def grp(sport, key, color=None):
    f = lambda x: bk(x) == key and (color is None or x['best'] == color)
    sub = [x for x in E if x['sport'] == sport and f(x)]
    pooled = len(sub) < 15
    if pooled: sub = [x for x in E if f(x)]
    return pooled, sub
C = [
 dict(id='windsurfW', who=['תמר שטיינברג', 'שרון קנטור'], ev='גלשנות, נשים', sub='iQFOiL. רק אחת תיסע', meds=[[2025,'S','שטיינברג'],[2026,'G','שטיינברג'],[2026,'S','קנטור']], sport='windsurf', key='gold', color=None,
      grp_he='גולשים וגולשות עם זהב באחת משתי אליפויות העולם הראשונות במחזור',
      who_en=['Tamar Steinberg', 'Sharon Kantor'], ev_en='Windsurfing, women', sub_en='iQFOiL. Only one of them goes', meds_en=['Steinberg','Steinberg','Kantor'],
      grp_en='Windsurfers with a gold at one of the first two World Championships of the cycle'),
 dict(id='judoW63', who=['כרם פרימו'], ev='ג׳ודו, עד 63 ק״ג', sub='נשים', meds=[[2026,'S','פרימו']], sport='judo', key='single', color='S',
      grp_he='ג׳ודוקאים וג׳ודוקאיות עם כסף אחד בשתי אליפויות העולם הראשונות במחזור',
      who_en=['Keren Primo'], ev_en='Judo, under 63 kg', sub_en='Women', meds_en=['Primo'],
      grp_en='Judoka with one silver at the first two World Championships of the cycle'),
 dict(id='judoWp78', who=['רז הרשקו'], ev='ג׳ודו, מעל 78 ק״ג', sub='נשים. כסף בפריז', meds=[[2026,'B','הרשקו']], sport='judo', key='single', color='B',
      grp_he='ג׳ודוקאים וג׳ודוקאיות עם ארד אחד בשתי אליפויות העולם הראשונות במחזור',
      who_en=['Raz Hershko'], ev_en='Judo, over 78 kg', sub_en='Women. Silver in Paris', meds_en=['Hershko'],
      grp_en='Judoka with one bronze at the first two World Championships of the cycle'),
 dict(id='floorM', who=['ארטיום דולגופיאט'], ev='התעמלות, קרקע', sub='גברים. זהב בטוקיו, כסף בפריז', meds=[[2026,'B','דולגופיאט']], sport='floor', key='single', color='B',
      grp_he='ספורטאים עם ארד אחד בשתי אליפויות העולם הראשונות במחזור, בארבעת הענפים',
      who_en=['Artem Dolgopyat'], ev_en='Gymnastics, floor', sub_en='Men. Gold in Tokyo, silver in Paris', meds_en=['Dolgopyat'],
      grp_en='Athletes with one bronze at the first two World Championships of the cycle, all four sports'),
 dict(id='keirinM', who=['מיכאל יעקובלב'], ev='קירין', sub='אופני מסלול, גברים', meds=[[2024,'S','יעקובלב']], sport='keirin', key='single', color='S',
      grp_he='ספורטאים עם כסף אחד בשלוש אליפויות העולם הראשונות במחזור, בארבעת הענפים',
      who_en=['Mikhail Yakovlev'], ev_en='Keirin', sub_en='Track cycling, men', meds_en=['Yakovlev'],
      grp_en='Athletes with one silver at the first three World Championships of the cycle, all four sports'),
]
for c in C:
    pooled, sub = grp(c['sport'], c['key'], c['color'])
    c['pooled'] = pooled; c['n'] = len(sub); c['m'] = sum(x['om'] != '-' for x in sub); c['g'] = sum(x['om'] == 'G' for x in sub)
    c['dots'] = sorted([[x['name'], x['om'], x['games'], x['sport']] for x in sub], key=lambda d: ('GSB-'.index(d[1]), d[0]))
    print(c['id'], c['m'], '/', c['n'], 'gold', c['g'], 'pooled' if pooled else '')
NOWHERE = dict(lam=8/9, gold_share=1/8)   # Israeli medals not foreseen after two Worlds of the cycle: 8 in 9 Games 1992-2024, 1 gold (Reuveny)
json.dump(dict(cards=C, nowhere=NOWHERE), open(f'{H}/la_cards.json', 'w'), ensure_ascii=False)

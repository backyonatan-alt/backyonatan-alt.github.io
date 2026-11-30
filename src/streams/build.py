# python3 src/streams/build.py  -> src/streams/draft.html (local preview, data inlined). No site page yet.
import os
h=os.path.dirname(os.path.abspath(__file__)); r=lambda p:open(os.path.join(h,p),encoding='utf-8').read()
page=r('page.html').replace('/*DATA*/null',r('data.json')).replace('/*MAP*/null',r('../settlements/map.json'))
open(os.path.join(h,'draft.html'),'w',encoding='utf-8').write(page); print('draft.html',len(page)//1024,'KB')

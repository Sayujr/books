import json,re,html,urllib.request
E=html.escape
HP=json.loads(open('/Users/sayuj/projects/wanderingmirages/plan/handpicked.js').read()[len('window.HP='):-1])
M=json.load(open('../../reviews-map.json'));I=json.load(open('../../isbn.json'))
exc={}
for pg in (1,2):
  for p in json.load(urllib.request.urlopen(f"https://public-api.wordpress.com/wp/v2/sites/wanderingmirages.wordpress.com/posts?categories=3328&per_page=100&page={pg}&_fields=link,excerpt")):
    e=html.unescape(re.sub('<[^>]+>','',p['excerpt']['rendered'])).strip()
    e=re.sub(r'^[^·]*·\s*My rating[^·]*·\s*','',e);e=re.sub(r"^[A-Z][A-Z0-9 :,'’-]{8,}?\s+(?=[A-Z][a-z])",'',e)
    m=re.match(r'^(.{20,240}?[.!?])(\s|$)',e);exc[p['link']]=m.group(1) if m else ''
TITLES={'india':'Five books to understand India','books-about-books':'Books about books','philosophy':'Philosophy to start with','classics':'Classics','translated':'Translated novels','history-civilizations':'How civilizations rise and fall','sci-fi':'Science fiction','economics':'Economics without the jargon'}
PAL=['#ffe8a8','#ffd9c9','#cce3fd','#caecc8','#e4deff','#ffd1e3','#f6e3c6','#bfeee5']
OVR=json.load(open('picks.json')) if __import__('os').path.exists('picks.json') else {}
used=set();built={};T={t['slug']:t for t in HP['topics']}
for slug in ['sci-fi','books-about-books','india','economics','history-civilizations','translated','philosophy','classics']:
  t=T[slug];pick=[];auth=set();pre=set()
  books=sorted(t['books'],key=lambda b:(-b[3],-b[5],b[0]))
  if slug in OVR:books=[b for g in OVR[slug] for b in t['books'] if b[4]==g]+books
  for b in books:
    a=b[1].split(',')[0].strip()
    if b[0] in used or a in auth or b[0][:16] in pre:continue
    used.add(b[0]);auth.add(a);pre.add(b[0][:16]);pick.append(b)
    if len(pick)==5:break
  built[slug]=pick
pages=[];cards=''
for n,t in enumerate(HP['topics']):
  slug=t['slug'];pick=built[slug];title=TITLES[slug];body=''
  for k,b in enumerate(pick,1):
    t0,au,c,rc,g,hasr,isb=b;rv=M.get(g);line=exc.get(rv[1],'') if rv else ''
    btns=(f'<a href="{rv[1]}" style="display:inline-block;border:1px solid #d9d4cb;border-radius:99px;padding:6px 14px;font-size:.85em;font-weight:600;text-decoration:none;color:#1d1b19;margin-right:8px">My review</a>' if rv else '')+(f'<a href="https://bookshop.org/a/133102/{isb}" target="_blank" rel="noopener sponsored" style="display:inline-block;background:#ffd28a;border-radius:99px;padding:6px 14px;font-size:.85em;font-weight:700;text-decoration:none;color:#1d1b19">Buy at Bookshop.org</a>' if isb else '')
    body+=f'<div style="display:flex;gap:24px;align-items:flex-start;padding:22px 0;border-top:1px solid #e8e1d4"><div style="font-size:3em;line-height:1;color:#d9cfbf;width:44px;flex:none">{k}</div><img src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/{c}._SY300_.jpg" alt="{E(t0)}" style="width:110px;aspect-ratio:2/3;object-fit:cover;border-radius:6px;box-shadow:0 10px 18px -10px rgba(0,0,0,.5);flex:none"><div style="flex:1"><p style="margin:0;font-size:1.6em;line-height:1.15;font-weight:600">{E(t0)}</p><p style="margin:4px 0 10px;color:#6b665f">{E(au)} · ★★★★★{" · read "+str(rc)+" times" if rc>1 else ""}</p>{("<p style=\"margin:0 0 12px;line-height:1.55;border-left:3px solid #b3261e;padding-left:12px\">"+E(line)+"</p>") if line else ""}{btns}</div></div>'
  pages.append(dict(slug=slug,title=title,html=body,desc=f'{title}: five of my five-star books, with links to my reviews.'))
  fan=''.join(f'<img src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/{b[2]}._SY200_.jpg" alt="" style="width:54px;aspect-ratio:2/3;object-fit:cover;border-radius:4px;margin-left:{0 if i==0 else -14}px;transform:rotate({(i-1)*7}deg);box-shadow:0 6px 10px -6px rgba(0,0,0,.5)">' for i,b in enumerate(pick[:3]))
  cards+=f'<a href="https://wanderingmirages.wordpress.com/hand-picked/{slug}/" style="display:block;background:{PAL[n%8]};border-radius:18px;padding:18px;text-decoration:none;color:#1d1b19"><div style="display:flex;justify-content:center;align-items:flex-end;height:90px">{fan}</div><p style="margin:12px 0 0;text-align:center;font-size:1.25em;font-weight:600">{E(title)}</p></a>'
json.dump(dict(index='<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px">'+cards+'</div>',pages=pages),open('hp.json','w'),ensure_ascii=False)
print({s:[b[0][:22] for b in v] for s,v in built.items()})

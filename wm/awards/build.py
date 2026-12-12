import json,html,re,os,sys,subprocess,urllib.request,urllib.parse
SHA=sys.argv[1] if len(sys.argv)>1 else 'main'
L={l['id']:l for l in json.load(open('lists.json'))}
AN=json.load(open('/Users/sayuj/projects/wanderingmirages/plan/award_names.json'))
E=html.escape;sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:40]
CATS=['Top of the pile','Best read-aloud','Comfort read of the year','Best company','Best world to get lost in','Most beautiful prose','Biggest idea','Biggest wake-up call','Off the map','Most provocative','Darkly funny','Overhyped','Best non-fiction','Best genre fiction','Best audiobook','Best-looking book','The Lindy','Auto-buy author','Gateway book','Gateway book for men','Called it early','How history should be written','Most useful book','Best imagined society','Best biography','Worth the long wait']
REN={"Book that felt like home":"Comfort read of the year","Most charming novel":"Best company","Best space opera":"Best genre fiction","Author I'd read anything by":"Auto-buy author","Book that turned me to fiction":"Gateway book","Read it before it was famous":"Called it early","Best world to get lost in":"Best world to get lost in","Weirdest book I loved":"Off the map","Most fun with a grim subject":"Darkly funny","Best-looking book":"Best-looking book","Best running novel":None}
AU={'Dungeon Crawler Carl':'Matt Dinniman','Mythos':'Stephen Fry','Evicted':'Matthew Desmond','The Denial of Death':'Ernest Becker','Yellowface':'R.F. Kuang','Red Rising':'Pierce Brown','Everything Is Tuberculosis':'John Green','The Inner Game of Tennis':'W. Timothy Gallwey','Martyr!':'Kaveh Akbar','Oryx and Crake':'Margaret Atwood','Lies My Teacher Told Me':'James W. Loewen','Being a Beast':'Charles Foster','Easy Strength':'Dan John','What I Talk About When I Talk About Running':'Haruki Murakami','The Anarchy':'William Dalrymple','Daytripper':'Fábio Moon and Gabriel Bá','Matt Dinniman':''}
W={}  # (col,cat) -> item
def add(col,cat,x):
  if cat and x.get('title'): W.setdefault((col,cat),[]).append(x)
for col,lid in (('2026','awards-2026'),('2025','awards-2025'),('2024','awards-2024'),('All time','awards-alltime')):
  for x in L[lid]['items']:
    c=REN.get(x['award'],x['award']) if x['award'] in REN else x['award']
    if c in CATS: add(col,c,dict(x))
for y,d in AN.get('winners',{}).items():
  for c,v in d.items():
    if c not in CATS: continue
    W.pop((y,c),None)
    for t in (v if isinstance(v,list) else [v]):
      t=re.sub(r' \(check.*\)$','',t)
      if c=='Auto-buy author': add(y,c,{'title':t,'author':'','book':'Dungeon Crawler Carl'})
      else: add(y,c,{'title':t,'author':AU.get(t,'')})
UA={'User-Agent':'Mozilla/5.0'}
def cover(x):
  if x.get('cover'): return x['cover']
  t=x.get('book') or x['title']; f='img/'+sl(t)+'.jpg'
  if not os.path.exists(f):
    q=urllib.parse.urlencode({'title':t,'author':AU.get(t,x.get('author','')),'limit':3,'fields':'cover_i'})
    try:
      j=json.load(urllib.request.urlopen(urllib.request.Request('https://openlibrary.org/search.json?'+q,headers=UA),timeout=20))
      c=[d['cover_i'] for d in j['docs'] if d.get('cover_i')]
      if c:
        open(f+'.r','wb').write(urllib.request.urlopen(urllib.request.Request('https://covers.openlibrary.org/b/id/%s-L.jpg'%c[0],headers=UA),timeout=20).read())
        subprocess.run(['sips','-s','format','jpeg','-Z','600',f+'.r','--out',f],capture_output=True);os.remove(f+'.r')
    except Exception as e: print('cover fail',t,e)
  return 'https://cdn.jsdelivr.net/gh/Sayujr/books@%s/wm/awards/%s'%(SHA,f) if os.path.exists(f) else ''
def tile(cat,x,w=150):
  c=cover(x);im=f'<img src="{E(c)}" alt="{E(x["title"])}" style="width:{w-24}px;height:{int((w-24)*1.5)}px;object-fit:cover;border-radius:3px;display:block;margin:0 auto"/>' if c else ''
  q=f'<p style="margin:6px 0 0;font-size:11px;line-height:1.35;color:#6b665f;font-style:italic">{E(x["quote"])}</p>' if x.get('quote') else ''
  return (f'<div style="width:{w}px;background:#fff;border:1px solid #e8e6e2;border-radius:10px;padding:12px;box-sizing:border-box;text-align:center">'
   f'<p style="margin:0 0 10px;min-height:34px;font-size:13px;font-weight:700;line-height:1.3;color:#1d1b19">{E(cat)}</p>{im}'
   f'<p style="margin:8px 0 0;font-size:11px;font-weight:700;letter-spacing:.06em;color:#b5651d">WINNER</p>'
   f'<p style="margin:2px 0 0;font-size:13px;font-weight:600;line-height:1.3">{E(x["title"])}</p><p style="margin:2px 0 0;font-size:12px;color:#6b665f">{E(x.get("author") or "")}</p>{q}</div>')
ROW='<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:stretch;margin:0 0 8px">'
P='<a href="#%s" style="display:inline-block;padding:7px 14px;margin:4px;border:1px solid #e9c46a;border-radius:99px;font-size:13px;font-weight:600;letter-spacing:.03em;text-decoration:none;color:#e9c46a">%s</a>'
PA=P.replace('border:1px solid #e9c46a;','background:#e9c46a;').replace('color:#e9c46a','color:#1d1b19')
COLS=[c for c in ['2026','2025','2024','2023','2022'] if any(k[0]==c for k in W)]+['All time']
aid=lambda c:'mine-'+sl(c)
h='<h2 id="mine">Top Picks: Special Awards</h2><p style="color:#6b665f;margin:0 0 12px">My top picks of each year by category, plus all time.</p>'
h+='<div style="background:#1d1b19;border-radius:14px;padding:12px 10px;margin:0 0 20px;text-align:center">'+''.join((PA if i==0 else P)%(aid(c),c) for i,c in enumerate(COLS))+P%('y2026','Mirage Awards')+P%('covers','Covers')+'</div>'
for c in COLS:
  ts=[tile(cat,x) for cat in CATS for x in W.get((c,cat),[])]
  if ts: h+=f'<h3 id="{aid(c)}" style="margin:22px 0 10px">{E(c)}</h3>'+ROW+''.join(ts)+'</div>'
ind=[x for x in L['awards-industry-2026']['items'] if x.get('title') and x.get('quote')]
h+='<h2 id="y2026" style="margin-top:34px">The 2026 Mirage Awards</h2><p style="color:#6b665f;margin:0 0 12px">Industry awards, given every year and decided by reader votes and my own judgment. Voting is open at the top of this page.</p>'+ROW+''.join(tile(x['award'],x) for x in ind)+'</div>'
h+='<div style="margin-top:28px">'+open('../drafts/covers-section.html').read()+'</div>'
h+='<p style="margin:24px 0 0">Which book would you give an award to this year, and for what? Tell me in the comments.</p>'
open('../drafts/my-awards.html','w').write(h)
KC=['Best read-aloud','Best picture book','Best chapter book','Most requested again','Best bedtime book','Made us laugh most','Best new book','Best book to screen']
k=[x for c in KC for x in L['awards-kids-2026']['items'] if x.get('title') and x['award']==c]
ka=[x for c in KC for x in L['awards-kids-alltime']['items'] if x.get('title') and x['award']==c]
open('../drafts/kids-awards-section.html','w').write('<h3 id="awards">Children\'s Special Awards 2026</h3>'+ROW+''.join(tile(x['award'],x) for x in k)+'</div><h3 id="awards-all-time" style="margin-top:22px">Children\'s Special Awards: all time</h3>'+ROW+''.join(tile(x['award'],x) for x in ka)+'</div>')
print(len(h),{c:sum(1 for k in W if k[0]==c) for c in COLS})
SP={c:[{'cat':cat,'title':x['title'],'author':x.get('author',''),'cover':cover(x)} for cat in CATS for x in W.get((c,cat),[])] for c in COLS}
json.dump(SP,open('../../special.json','w'),ensure_ascii=False)

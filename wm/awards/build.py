import json,html,re,os,sys,subprocess,urllib.request,urllib.parse
SHA=sys.argv[1] if len(sys.argv)>1 else 'main'
L={l['id']:l for l in json.load(open('lists.json'))}
DEF=json.load(open('defs.json'))
AN=json.load(open('/Users/sayuj/projects/wanderingmirages/plan/award_names.json'))
E=html.escape;sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:40]
CATS=['Top of the pile','Best read-aloud','Comfort read of the year','Best company','Best world to get lost in','Most beautiful prose','Biggest idea','Biggest wake-up call','Off the map','Most provocative','Darkly funny','Overhyped','Best non-fiction','Best genre fiction','Best audiobook','Best-looking book','The Lindy','Auto-buy author','Gateway book','Gateway book for men','Called it early','How history should be written','Most useful book','Best imagined society','Best biography','Long time coming']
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
import math
from kids_tile import kids_tile
def wreath(col):
  lv=''
  for side in (1,-1):
    pts=[]
    for i in range(11):
      t=255-i*13;r=math.radians(t);pts.append((105-side*86*math.cos(r),62-52*math.sin(r)))
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    lv+=f'<path d="{d}" stroke="{col}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    for j in range(1,len(pts)):
      (x0,y0),(x1,y1)=pts[j-1],pts[j]
      dirn=math.degrees(math.atan2(y1-y0,x1-x0))+90
      for o in (-38,38):
        lv+=f'<ellipse cx="0" cy="-6" rx="2.4" ry="6" transform="translate({x1:.1f} {y1:.1f}) rotate({dirn+o:.0f})" fill="{col}"/>'
  return f'<svg width="184" height="105" viewBox="0 0 210 120" style="position:absolute;left:-2px;top:0">{lv}</svg>'
YR={}
def tile(cat,x,w=196,mode='special',yr=''):
  dark=mode=='mirage'
  bg,bd,fg,sub,lc=(('#14213d','#14213d','#fff','#c9cfdc','#f2c14e') if dark else ('#fffaf0','#ead9b5','#1d1b19','#6b665f','#b5651d'))
  tag=(yr+' ' if yr else '')+('MIRAGE AWARD' if dark else 'SPECIAL AWARD')
  c=cover(x)
  seal=f'<div style="position:absolute;right:-12px;top:-12px;width:50px;height:50px;border-radius:50%;background:#f2c14e;box-shadow:inset 0 0 0 3px #fff8,0 4px 10px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;text-align:center;font:800 7.5px/1.15 sans-serif;letter-spacing:.05em;color:#1d1b19">★<br>WINNER</div>'
  im=f'<div style="position:relative;width:118px;margin:8px auto 0"><img src="{E(c)}" alt="{E(x["title"])}" style="width:118px;height:177px;object-fit:cover;border-radius:3px;display:block;box-shadow:0 8px 14px -8px rgba(0,0,0,.55)"/></div>' if c else ''
  q=f'<p style="margin:6px 0 0;font-size:11px;line-height:1.35;color:{sub};font-style:italic">{E(x["quote"])}</p>' if x.get('quote') else ''
  head=(f'<div title="{E(DEF.get(cat,str()))}" style="position:relative;width:180px;height:103px;margin:0 auto"><img src="https://cdn.jsdelivr.net/gh/Sayujr/books@{SHA}/wm/awards/img/{'laurel-gold' if dark else 'laurel-copper'}.svg" alt="" style="position:absolute;left:-2px;top:0;width:184px;height:105px"/>'
   f'<div style="position:absolute;top:12px;left:36px;right:36px;bottom:12px;display:flex;flex-direction:column;align-items:center;justify-content:center">'
   f'<div style="font-size:7.5px;font-weight:800;letter-spacing:.13em;color:{lc}">{E(tag)}</div>'
   f'<div style="font-family:Georgia,\'Newsreader\',serif;font-weight:700;font-size:{15 if len(cat)<18 else 13}px;line-height:1.08;margin-top:4px">{E(cat)}</div></div></div>')
  return (f'<div style="width:{w}px;background:{bg};border:1px solid {bd};border-radius:12px;padding:12px 8px 14px;box-sizing:border-box;text-align:center;color:{fg}">'
   f'{head}{im}<p style="margin:10px 0 0;font-size:13px;font-weight:700;line-height:1.3">{E(x["title"])}</p><p style="margin:2px 0 0;font-size:12px;color:{sub}">{E(x.get("author") or "")}</p>{q}</div>')
ROW='<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:stretch;margin:0 0 8px">'
P='<a href="#%s" style="display:inline-block;padding:7px 14px;margin:4px;border:1px solid #e9c46a;border-radius:99px;font-size:13px;font-weight:600;letter-spacing:.03em;text-decoration:none;color:#e9c46a">%s</a>'
PA=P.replace('border:1px solid #e9c46a;','background:#e9c46a;').replace('color:#e9c46a','color:#1d1b19')
COLS=[c for c in ['2026','2025','2024','2023','2022'] if any(k[0]==c for k in W)]+['All time']
aid=lambda c:'mine-'+sl(c)
hx=W.get(('2025','Top of the pile'),[None])[0]
hero=''
if hx:
  wins=[c for (y,c),v in W.items() if y=='2025']
  others=[(c,W[('2025',c)][0]) for c in CATS if ('2025',c) in W and c!='Top of the pile' and W[('2025',c)][0]['title']!=hx['title']][:6]
  strip=''.join(f'<div style="width:86px;text-align:center"><img src="{E(cover(x))}" alt="{E(x["title"])}" style="width:86px;height:129px;object-fit:cover;border-radius:5px;display:block;box-shadow:0 8px 14px -8px rgba(0,0,0,.6)"/><p style="margin:6px 0 0;font-size:11px;line-height:1.25;color:#e9e4da">{E(c)}</p></div>' for c,x in others)
  hero=(f'<div style="display:flex;flex-wrap:wrap;gap:28px;align-items:center;background:linear-gradient(120deg,#1d1b19,#2f2a24);color:#fff;border-radius:22px;padding:30px;margin:0 0 30px">'
   f'<img src="{E(cover(hx))}" alt="{E(hx["title"])}" style="width:200px;height:300px;object-fit:cover;border-radius:8px;box-shadow:0 24px 40px -18px rgba(0,0,0,.8)"/>'
   f'<div style="flex:1;min-width:260px"><p style="margin:0 0 8px;font-size:.8em;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#ffd28a">2025 Special Awards · Top of the pile</p><p style="margin:0;font-size:2.6em;line-height:1.05;font-weight:600">{E(hx["title"])}</p><p style="margin:8px 0 18px;font-size:1.1em;color:#e9e4da">{E(hx.get("author") or "")}</p>'
   f'<div style="display:flex;gap:12px;flex-wrap:wrap">{strip}</div><p style="margin:16px 0 0"><a href="#mine-2025" style="color:#ffd28a;font-weight:700;text-decoration:none">All {len(wins)} awards for 2025 →</a></p></div></div>')
h=hero+'<h2 id="mine">Top Picks: Special Awards</h2>'
h+='<div style="background:#1d1b19;border-radius:14px;padding:12px 10px;margin:0 0 20px;text-align:center">'+''.join((PA if i==0 else P)%(aid(c),c) for i,c in enumerate(COLS))+P%('y2026','Mirage Awards')+P%('covers','Covers')+P%('categories','Categories')+'</div>'
for c in COLS:
  ts=[tile(cat,x,yr=('' if c=='All time' else c)) for cat in CATS for x in W.get((c,cat),[])]
  if ts: h+=f'<h3 id="{aid(c)}" style="margin:22px 0 10px">{E(c)}</h3>'+ROW+''.join(ts)+'</div>'
ind=[x for x in L['awards-industry-2026']['items'] if x.get('title') and x.get('quote')]
h+='<h2 id="y2026" style="margin-top:34px">The 2026 Mirage Awards</h2>'+'<p style="margin:0 0 12px"><a href="https://wanderingmirages.wordpress.com/my-awards/vote/" style="display:inline-block;background:#ffd28a;color:#1d1b19;border-radius:99px;padding:6px 14px;font-weight:700;font-size:.9em;text-decoration:none">Vote in the 2026 Mirage Awards →</a></p>'+ROW+''.join(tile(x['award'],x,mode='mirage',yr='2026') for x in ind)+'</div>'
h+='<div style="margin-top:28px">'+open('../drafts/covers-section.html').read()+'</div>'
dl=lambda cs:''.join(f'<p style="margin:0 0 8px"><b>{E(c)}</b>: {E(DEF[c])}</p>' for c in cs if c in DEF)
h+=('<h2 id="categories" style="margin-top:34px">The categories</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px">'
  '<div style="background:#fffaf0;border:1px solid #ead9b5;border-radius:12px;padding:16px 18px"><h3 style="margin:0 0 10px;color:#b5651d">Special Awards</h3>'+dl(CATS)+'</div>'
  '<div style="background:#14213d;color:#fff;border-radius:12px;padding:16px 18px"><h3 style="margin:0 0 10px;color:#f2c14e">Mirage Awards</h3>'+dl([x['award'] for x in ind])+'</div></div>')
h+='<p style="margin:24px 0 0">Which book would you give an award to this year, and for what? Tell me in the comments.</p>'
open('../drafts/my-awards.html','w').write(h)
KC=['Best read-aloud','Best picture book','Best chapter book','Most requested again','Best bedtime book','Made us laugh most','Best new book','Best book to screen']
k=[x for c in KC for x in L['awards-kids-2026']['items'] if x.get('title') and x['award']==c]
ka=[x for c in KC for x in L['awards-kids-alltime']['items'] if x.get('title') and x['award']==c]
open('../drafts/kids-awards-section.html','w').write('<h3 id="awards">Children\'s Special Awards 2026</h3>'+ROW+''.join(kids_tile(x['award'],x['title'],x.get('author') or '',cover(x),x.get('quote',''),title_attr=DEF.get(x['award'],'')) for x in k)+'</div><h3 id="awards-all-time" style="margin-top:22px">Children\'s Special Awards: all time</h3>'+ROW+''.join(kids_tile(x['award'],x['title'],x.get('author') or '',cover(x),x.get('quote',''),title_attr=DEF.get(x['award'],'')) for x in ka)+'</div>')
print(len(h),{c:sum(1 for k in W if k[0]==c) for c in COLS})
SP={c:[{'cat':cat,'title':x['title'],'author':x.get('author',''),'cover':cover(x)} for cat in CATS for x in W.get((c,cat),[])] for c in COLS}
json.dump(SP,open('../../special.json','w'),ensure_ascii=False)

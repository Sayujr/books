import json,html,sys
from urllib.parse import urlparse
SHA=sys.argv[1]
B='https://cdn.jsdelivr.net/gh/Sayujr/books@%s/wm/covers/'%SHA
d=json.load(open('covers.json'))
e=html.escape
def site(u):
  h=urlparse(u).netloc.replace('www.','')
  return {'casualoptimist.com':'The Casual Optimist','lithub.com':'Lit Hub','flavorwire.com':'Flavorwire','lambdaliterary.org':'Lambda Literary'}.get(h,h)
def card(img,t,a,des,note,src,w=150):
  im='<img src="%s" alt="%s" style="width:%dpx;height:%dpx;object-fit:cover;border-radius:4px;box-shadow:0 4px 14px rgba(0,0,0,.25);display:block"/>'%(B+img,e(t),w,int(w*1.5)) if img else '<div style="width:%dpx;height:%dpx;background:#ddd;border-radius:4px"></div>'%(w,int(w*1.5))
  s='<div style="width:%dpx">%s<p style="margin:8px 0 0;font-weight:700;font-size:14px;line-height:1.3">%s</p>'%(w,im,e(t))
  if a:s+='<p style="margin:2px 0 0;font-size:13px">%s</p>'%e(a)
  if des:s+='<p style="margin:2px 0 0;font-size:12px;color:#777">Cover by %s</p>'%e(des)
  if note:s+='<p style="margin:4px 0 0;font-size:12px;line-height:1.35">%s</p>'%note
  if src:s+='<p style="margin:4px 0 0;font-size:12px"><a href="%s">%s</a></p>'%(e(src),site(src))
  return s+'</div>'
row='<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:stretch">'
o=['<h2 id="covers">Judging books by their covers</h2>']
def aw(name,x,w=150):
  im='<img src="%s" alt="%s" style="width:%dpx;height:%dpx;object-fit:cover;border-radius:3px;display:block;margin:0 auto"/>'%(B+x['file'],e(x['title']),w-24,int((w-24)*1.5)) if x.get('file') else ''
  return ('<div style="width:%dpx;background:#fff;border:1px solid #e8e6e2;border-radius:10px;padding:12px;box-sizing:border-box;text-align:center">'
   '<p style="margin:0 0 10px;min-height:34px;font-size:13px;font-weight:700;line-height:1.3;color:#1d1b19">%s</p>%s'
   '<p style="margin:8px 0 0;font-size:11px;font-weight:700;letter-spacing:.06em;color:#b5651d">WINNER</p>'
   '<p style="margin:2px 0 0;font-size:13px;font-weight:600;line-height:1.3">%s</p><p style="margin:2px 0 0;font-size:12px;color:#6b665f">%s</p>'
   '<p style="margin:2px 0 0;font-size:11px;color:#8a857d">%s</p></div>')%(w,e(name),im,e(x['title']),e(x.get('author') or ''),('Cover by '+e(x['designer'])) if x.get('designer') else '')
CATS=['Best cover','Boldest cover','Stopped me in the shop','No words needed','Made to be held','Type that steals the show','Better than the book']
TW={'Made to be held':['Watergate','Egg','The Joy of Quiz','Futurability','The World Goes On','The Copenhagen Trilogy','Natural Beauty','Yr Dead','Thirst','Free Therapy','The Dimensions of a Cave'],
    'No words needed':['Nineteen Eighty-Four','Thus Bad Begins','The Book of Disquiet: The Complete Edition','The Longing for Less','As It Turns Out','Blackouts','I Remember',"I Who Have Never Known Men (Collector's Edition)"],
    'Type that steals the show':['Hurricane Season','Retrospective','Splinters']}
allx=d['years']+d['went_through_something']
pick=lambda t:[x for x in allx if x['title']==t][0]
Y=sorted({x['year'] for x in d['years']},reverse=True)
win={}
for y in Y:
  xs=[x for x in d['years'] if x['year']==y];used=set()
  for cat,role in (('Best cover','most-cited'),('Boldest cover','daring')):
    c=[x for x in xs if x['role']==role and x['title'] not in used][:1]
    if c:win[(y,cat)]=c[0];used.add(c[0]['title'])
  for cat,ts in TW.items():
    c=[x for x in d['went_through_something'] if x['year']==y and x['title'] in ts and x['title'] not in used][:1]
    if c:win[(y,cat)]=c[0];used.add(c[0]['title'])
X=json.load(open('extra.json'))
for cat,dd in X.items():
  for y,x in dd.items():
    if y.isdigit() and x and x.get('file'):win[(int(y),cat)]=x
AT={'Stopped me in the shop':'Super Sad True Love Story','Best cover':'1Q84','Boldest cover':'Thus Bad Begins','No words needed':'Nineteen Eighty-Four','Made to be held':'Watergate','Type that steals the show':'Hurricane Season'}
P='<a href="#%s" style="display:inline-block;padding:7px 14px;margin:4px;border:1px solid #e9c46a;border-radius:99px;font-size:13px;font-weight:600;letter-spacing:.03em;text-decoration:none;color:#e9c46a">%s</a>'
PA='<a href="#%s" style="display:inline-block;padding:7px 16px;margin:4px;background:#e9c46a;border-radius:99px;font-size:13px;font-weight:700;letter-spacing:.03em;text-decoration:none;color:#1d1b19">%s</a>'
NEW=[y for y in Y if y>=2019];OLD=[y for y in Y if y<2019]
o.append('<div style="background:#1d1b19;border-radius:14px;padding:12px 10px;margin:0 0 20px;text-align:center">'+PA%('callt','All time')+''.join(P%('c%d'%y,y) for y in NEW)+'<details style="display:inline-block;vertical-align:top;margin:4px"><summary style="display:inline-block;padding:7px 14px;border:1px solid #e9c46a;border-radius:99px;font-size:13px;font-weight:600;color:#e9c46a;cursor:pointer;list-style:none">2018 and earlier ▾</summary><div style="margin-top:6px">'+''.join(P%('c%d'%y,y) for y in OLD)+'</div></details></div>')
o.append('<h3 id="callt">All time</h3>'+row+''.join(aw(c,pick(AT[c])) for c in CATS if c in AT)+'</div><h3>Year by year</h3>')
for y in Y:
  o.append('<h4 id="c%d" style="margin:22px 0 8px">%d</h4>'%(y,y)+row+''.join(aw(c,win[(y,c)]) for c in CATS if (y,c) in win)+'</div>')
open('../drafts/covers-section.html','w').write('\n'.join(o))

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
row='<div style="display:flex;flex-wrap:wrap;gap:22px;align-items:flex-start">'
o=['<h2 id="covers">Judging books by their covers</h2>']
def aw(name,x,w=130):
  return '<div style="width:%dpx"><p style="margin:0 0 6px;font-size:12px;font-weight:700;color:#b5651d;text-transform:uppercase;letter-spacing:.04em">%s</p>'%(w,e(name))+card(x['file'],x['title'],x['author'],x.get('designer'),None,None,w)[len('<div style="width:%dpx">'%w):]
for y in sorted({x['year'] for x in d['years']},reverse=True):
  xs=[x for x in d['years'] if x['year']==y]
  best=[x for x in xs if x['role']=='most-cited'][:1]; bold=[x for x in xs if x['role']=='daring'][:1]
  o.append('<h3 id="c%d">%d</h3>'%(y,y)+row+''.join([aw('Best cover',x) for x in best]+[aw('Boldest cover',x) for x in bold])+'</div>')
AT=[('Best cover that hides its own title','Nineteen Eighty-Four'),('Best die-cut','Watergate'),('Best cover you can hold like an object','Egg'),('Best type','Hurricane Season'),('Best use of holes','Natural Beauty')]
at=[(n,x) for n,t in AT for x in d['went_through_something'] if x['title']==t]
o.insert(1,'<h3 id="callt">All time</h3>'+row+''.join(aw(n,x) for n,x in at)+'</div>')
o.insert(1,'<p style="font-size:15px;line-height:2"><a href="#callt">All time</a> · '+' · '.join('<a href="#c%d">%d</a>'%(y,y) for y in sorted({x['year'] for x in d['years']},reverse=True))+'</p>')
open('../drafts/covers-section.html','w').write('\n'.join(o))

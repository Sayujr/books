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
win=sorted([x for x in d['years'] if x['role']=='most-cited'],key=lambda x:-x['year'])
seen=set();win=[x for x in win if not (x['year'] in seen or seen.add(x['year']))]
o.append('<h3>Best cover of the year</h3>'+row+''.join(card(x['file'],'%d: %s'%(x['year'],x['title']),x['author'],x.get('designer'),None,None,130) for x in win)+'</div>')
AT=['Nineteen Eighty-Four','Watergate','Egg','Hurricane Season','Natural Beauty']
at=[x for t in AT for x in d['went_through_something'] if x['title']==t]
o.append('<h3>Best covers of all time</h3>'+row+''.join(card(x['file'],x['title'],x['author'],x.get('designer'),None,None,130) for x in at)+'</div>')
open('../drafts/covers-section.html','w').write('\n'.join(o))

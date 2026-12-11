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
years=sorted({x['year'] for x in d['years']},reverse=True)
o=[]
nav=['<a href="#c2026">2026</a>']+['<a href="#c%d">%d</a>'%(y,y) for y in years]+['<a href="#went">Covers that went through something</a>']
o.append('<!-- wp:html --><p style="font-size:15px;line-height:2">'+' · '.join(nav)+'</p>')
S26=[('offseason','Offseason','"Surreal."'),('dog-days','Dog Days','"Deeply witchy and weird."'),('fallow','Fallow','"Glad such an absurd cover got approved."'),('minihorror','Minihorror','"Like a distressing Disney rave poster."'),('baron',"Baron Wenckheim's Homecoming",'"Not sure how this made it past marketing."'),('true-grit','True Grit (deluxe edition)','Bullet holes through the whole book.'),('rabbi','My Lover, The Rabbi (UK)','"I want to look away but I can\'t."'),('new-world','The Names of the New World','"Bleeding colors and matchstick letters."'),('end','The End of Everything','')]
o.append('<h2 id="c2026">2026 shortlist</h2>'+row+''.join(card('s26-%s.jpg'%f,t,None,None,e(q),'https://lithub.com/' if f!='end' else None,130) for f,t,q in S26)+'</div>')
for y in years:
  xs=[x for x in d['years'] if x['year']==y]
  xs.sort(key=lambda x:x['role']!='most-cited')
  o.append('<h2 id="c%d">%d</h2>'%(y,y)+row+''.join(card(x['file'],x['title'],x['author'],x.get('designer'),'<strong>Most praised</strong>' if x['role']=='most-cited' else '<strong>Boldest</strong>',x['source']) for x in xs)+'</div>')
w=sorted(d['went_through_something'],key=lambda x:-x['year'])
o.append('<h2 id="went">Covers that went through something</h2>'+row+''.join(card(x['file'],'%s (%d)'%(x['title'],x['year']),x['author'],x.get('designer'),e(x['what_happened']),x['source'],130) for x in w)+'</div>')
o.append('<p style="margin-top:30px"><a href="#top">Back to the top</a> · <a href="/my-awards/">My awards</a></p><!-- /wp:html -->')
open('../drafts/covers.html','w').write('\n'.join(o))

import re
import json,html,re
L={l['id']:l for l in json.load(open('lists.json'))}
E=html.escape;sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def card(x):
    img=f'<img src="{E(x["cover"])}" alt="{E(x["title"])}" style="width:64px;height:auto;border-radius:3px;flex:none;display:block">' if x.get('cover') else ''
    return f'<div style="display:flex;gap:14px;align-items:center;background:#1c1a17;border-radius:12px;padding:12px;margin:0 0 10px">{img}<div style="line-height:1.4"><span style="font-size:.72em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#e9c46a">{E(x["award"])}</span><br><b style="color:#fff">{E(x["title"])}</b> <span style="color:#bdb5a6;font-size:.85em">{E(x["author"])}</span><br><span style="color:#cfc8bb;font-size:.9em;font-style:italic">{E(x["quote"])}</span></div></div>'
def section(lid,head,anchor):
    it=[x for x in L[lid]['items'] if x.get('title') and x.get('quote')]
    return f'<h3 id="{anchor}" style="color:#e9c46a;margin:26px 0 10px">{head}</h3>'+''.join(card(x) for x in it)
order=[('awards-industry-2026','2026 Book Awards','y2026'),('awards-2026','My favourites of 2026','mine2026'),('awards-2025','My favourites of 2025','y2025'),('awards-2024','My favourites of 2024','y2024'),('awards-alltime','All time','alltime')]
CH='display:inline-block;font-size:.8em;font-weight:600;border-radius:99px;padding:6px 12px;margin:0 6px 8px 0;text-decoration:none;border:1px solid #e9c46a;color:#e9c46a'
h='<div style="background:#111;border-radius:14px;padding:20px 18px">'
h+='<p style="color:#cfc8bb;margin:0 0 12px">The 2026 Book Awards look at the whole year in books: prizes, sales, covers, debuts and adaptations. The other lists are my favourites from my own reading.</p>'
h+='<p>'+''.join(f'<a href="#{a}" style="{CH}">{lab}</a>' for (_,t,a),lab in zip(order,['2026 Book Awards','My 2026','2025','2024','All time']))+'</p>'
for lid,t,a in order: h+=section(lid,t,a)
h+='<p style="color:#cfc8bb;margin:20px 0 0">Which book would you give an award to this year, and for what? Tell me in the comments.</p></div>'
cs=open('../drafts/covers-section.html').read()
m=re.search(r'<a href="#y2026"[^>]*>',h)
if m and 'href="#covers"' not in h:
  i=h.index('</p>',m.end());h=h[:i]+m.group(0).replace('#y2026','#covers')+'Covers</a>'+h[i:]
h=h+'<div style="margin-top:28px">'+cs+'</div>'
open('../drafts/my-awards.html','w').write(h)
# kids awards section html
k=[x for x in L['awards-kids-2026']['items'] if x.get('title') and x.get('quote')]
open('../drafts/kids-awards-section.html','w').write('<h3 id="awards">My children\'s book awards 2026</h3><div style="background:#111;border-radius:14px;padding:14px">'+''.join(card(x) for x in k)+'</div>')
print(len(h),len(k))

import json,re,html
B=json.load(open('books.json'))+json.load(open('books2.json'))
C=json.load(open('covers.json'))
C.update({"My Father's Dragon":255052,"Charlotte's Web":8461797,"The Lion, the Witch and the Wardrobe":10626869})
AGES=[('0 to 1','Board books','#ffe8a8'),('1 to 3','Toddlers','#ffd9c9'),('3 to 5','Picture books','#ffd1e3'),('5 to 7','Early readers','#e4deff'),('6 to 9','First chapter books','#cce3fd'),('8 to 12','Middle grade','#bfeee5'),('12 and up','Young adult','#caecc8')]
GEN=['Animals','Adventure','Fantasy','Science fiction','Mystery','Funny','Kindness and feelings','Myths and folk tales','True stories','Poetry','History','Achievers','Indian traditional stories','Traditional stories','Inspirational stories']
GC=['#caecc8','#ffd9c9','#e4deff','#cce3fd','#e0e0e0','#ffe8a8','#ffd1e3','#f7d9ca','#bfeee5','#f9dca4','#f6e3c6','#d9f0ff','#ffe0b8','#efe0ff','#e2f5d5']
OCC=['Bedtime','Group read-aloud','Funny','Long car trip','First book to read alone','Before the film','Holidays']
sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def cov(t,w):
    c=C.get(t)
    if c: return f'<img src="https://covers.openlibrary.org/b/id/{c}-M.jpg" alt="{html.escape(t)}" style="width:{w};height:auto;border-radius:4px;box-shadow:0 6px 12px -6px rgba(0,0,0,.5);display:block">'
    return f'<div style="width:{w};aspect-ratio:2/3;border-radius:4px;background:#1f2f4d;color:#fff;font-size:.7em;font-weight:600;display:flex;align-items:center;justify-content:center;text-align:center;padding:6px">{html.escape(t)}</div>'
CHIP='display:inline-block;font-size:.8em;font-weight:600;border-radius:99px;padding:5px 11px;margin:0 6px 8px 0;color:#1d1b19;text-decoration:none'
h='<div style="background:linear-gradient(135deg,#ffe8a8,#ffc9b5 50%,#c9e6ff);border-radius:14px;padding:22px 10px;margin:0 0 22px;display:flex;justify-content:center">'
for i,t in enumerate(["Where the Wild Things Are","The Gruffalo","Charlotte's Web","The Lion, the Witch and the Wardrobe","Wonder","The Wild Robot"]):
    h+=f'<div style="width:92px;margin-left:{0 if i==0 else -16}px;transform:rotate({(i-2.5)*5}deg)">'+cov(t,'92px')+'</div>'
h+='</div>'
h+='<p style="margin:0 0 6px;font-size:.8em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Age</p><div style="display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px">'
for a,lab,col in AGES:
    h+=f'<a href="#age-{sl(a)}" style="flex:1 1 110px;text-align:center;background:{col};border-radius:12px;padding:8px 6px;color:#1d1b19;text-decoration:none;font-size:.85em;line-height:1.3"><b>{a}</b><br>{lab}</a>'
h+='</div><p style="margin:0 0 6px;font-size:.8em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Genre</p><p>'+''.join(f'<a href="#g-{sl(g)}" style="{CHIP};background:{GC[i]}">{g}</a>' for i,g in enumerate(GEN))+'</p>'
h+='<p style="margin:0 0 6px;font-size:.8em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Occasion</p><p>'+''.join(f'<a href="#o-{sl(o)}" style="{CHIP};background:#1f2f4d;color:#fff">{o}</a>' for o in OCC)+'</p>'
h+='<h3>Book of the month</h3><div style="display:flex;gap:16px;align-items:flex-start;background:#1f2f4d;color:#fff;border-radius:12px;padding:16px;margin:0 0 24px"><img src="https://covers.openlibrary.org/b/id/1072931-M.jpg" alt="The Magician\'s Nephew" style="width:84px;height:auto;border-radius:4px;flex:none"><div style="line-height:1.45"><b style="font-size:1.15em">The Magician\'s Nephew</b><br><span style="font-size:.9em">C. S. Lewis</span><br><span style="font-size:.8em;font-weight:600;color:#ffd28a">8 to 12 · Fantasy · Before the film</span><br>How Narnia began. Greta Gerwig\'s film comes out on 12 February 2027.</div></div>'
for a,lab,col in AGES:
    bs=[b for b in B if b[2]==a]
    h+=f'<h3 id="age-{sl(a)}" style="background:{col};border-radius:10px;padding:8px 12px">{a} · {lab}</h3><div style="display:flex;flex-wrap:wrap;gap:14px;margin:0 0 22px">'
    for t,au,ag,gs,os,note in bs:
        h+=f'<div id="b-{sl(t)}" style="flex:0 1 150px;background:#f6f2ea;border-radius:10px;padding:10px">'+cov(t,'100%')+f'<b style="display:block;margin-top:8px;line-height:1.25">{t}</b><span style="font-size:.8em">{html.escape(au)}</span><br><span style="font-size:.72em;font-weight:600;color:#b3261e">{" · ".join(dict.fromkeys(gs+os))}</span><p style="font-size:.85em;line-height:1.4;margin:6px 0 0">{note}</p></div>'
    h+='</div>'
def idx(title,items,key,prefix):
    o=f'<h3>{title}</h3>'
    for it in items:
        bs=[b for b in B if it in b[key]]
        o+=f'<p id="{prefix}-{sl(it)}" style="margin:14px 0 6px;font-weight:700">{it}</p><div style="display:flex;flex-wrap:wrap;gap:8px">'+''.join(f'<a href="#b-{sl(b[0])}" title="{html.escape(b[0])}" style="width:56px;display:block">'+cov(b[0],'56px')+'</a>' for b in bs)+'</div>'
    return o
h+=idx('Books by genre',GEN,3,'g')+idx('Books by occasion',OCC,4,'o')
h+='<h3>Read-aloud log</h3><div style="display:flex;gap:16px;align-items:flex-start;background:#f6f2ea;border-radius:10px;padding:14px;margin:0 0 14px"><img src="https://covers.openlibrary.org/b/id/10626869-M.jpg" alt="The Lion, the Witch and the Wardrobe" style="width:56px;height:auto;border-radius:3px;flex:none"><div style="line-height:1.45"><b>The Lion, the Witch and the Wardrobe</b><p style="margin:8px 0;border-left:3px solid #b3261e;padding-left:10px">The best part: we\'d happily go back to tea with the faun.</p><p style="margin:8px 0;border-left:3px solid #b3261e;padding-left:10px">We talked about: why Edmund lets Lucy down.</p></div></div>'
open('../drafts/childrens-books.html','w').write(h)
missing=[x for x in GEN+OCC if not any(x in b[3]+b[4] for b in B)]
print(len(B),len(h),'empty:',missing)

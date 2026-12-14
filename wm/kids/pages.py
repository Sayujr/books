import json,re,html,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('build.py').read())
D=json.load(open('../../kids/data.json'));CAT=D['books'];BY={b['t'].lower():b for b in CAT}
R=json.load(open('/Users/sayuj/projects/wanderingmirages/research/kids-parents-verified.json'))
G2A={'Animals':['animals'],'Adventure':['adventure'],'Fantasy':['magic'],'Mystery':['mystery'],'Funny':['funny'],'Kindness and feelings':['feelings'],'Myths and folk tales':['folk tale'],'Traditional stories':['folk tale'],'Indian traditional stories':['India'],'True stories':['true story'],'Poetry':['rhyme'],'History':['history'],'Science fiction':['science'],'Achievers':[],'Inspirational stories':[]}
O2A={'Bedtime':['bedtime calm'],'Group read-aloud':['read-aloud'],'First book to read alone':['first reader'],'Funny':['funny']}
HUB='https://wanderingmirages.wordpress.com/childrens-books/'
PICK='https://books.wanderingmirages.com/kids/'
E=html.escape
def ccov(b,w='100%'):
    if b.get('c'):return f'<img src="{b["c"]}" alt="{E(b["t"])}" loading="lazy" style="width:{w};aspect-ratio:2/3;object-fit:cover;border-radius:5px;box-shadow:0 6px 12px -6px rgba(0,0,0,.45);display:block">'
    return f'<div style="width:{w};aspect-ratio:2/3;border-radius:5px;background:#1f2f4d;color:#fff;font-size:{".55em" if w.endswith("px") and int(w[:-2])<80 else ".8em"};font-weight:600;display:flex;align-items:center;justify-content:center;text-align:center;padding:4px;box-sizing:border-box;overflow:hidden;line-height:1.15">{E(re.sub(r"\s*\(.*?\)","",b["t"]))}</div>'
def agetxt(b):return f'ages {b["age"][0]} to {b["age"][1]}' if b.get('age') else ''
def card(b,why=''):
    badges=''.join(f'<span style="font-size:11px;padding:2px 8px;border-radius:99px;background:#fff3cf;margin:0 4px 4px 0;display:inline-block">{TL[x]}</span>' for x in b.get('lib',[]))
    meta=' · '.join(x for x in [E(b['a']),agetxt(b)] if x)
    return f'<div>{ccov(b)}<p style="margin:8px 0 0;font-weight:600;line-height:1.25">{E(b["t"])}</p><p style="margin:2px 0 0;font-size:.8em;color:#6b665f">{meta}</p>'+(f'<p style="margin:4px 0 0;font-size:.85em;line-height:1.4">{E(b["s"])}</p>' if b.get('s') else '')+(f'<p style="margin:4px 0 0;font-size:.78em;font-weight:600;color:#b3261e">{E(b["aw"])}</p>' if b.get('aw') else '')+(f'<p style="margin:4px 0 0;font-size:.78em;font-weight:600;color:#b3261e">{why}</p>' if why else '')+(f'<div style="margin-top:6px">{badges}</div>' if badges else '')+'</div>'
def grid(bs,why=lambda b:''):return '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:22px;margin:0 0 26px">'+''.join(card(b,why(b)) for b in bs)+'</div>'
CTA=lambda q='':f'<p style="text-align:center;margin:18px 0 28px"><a href="{PICK}{q}" style="display:inline-block;background:#ffd28a;color:#1d1b19;border-radius:99px;padding:12px 26px;font-weight:700;text-decoration:none;box-shadow:0 6px 14px -8px rgba(0,0,0,.4)">Loved one of these? Find the next book →</a></p>'
BANDS=[('0 to 2',0,2),('3 to 5',3,5),('6 to 8',6,8),('9 to 12',9,12)]
def crumb(*parts):return '<p style="font-size:.85em;color:#6b665f;margin:0 0 14px"><a href="'+HUB+'" style="color:#6b665f">Children\'s books</a> › '+' › '.join(parts)+'</p>'
def pill(t,href,on=False):return f'<a href="{href}" style="display:inline-block;padding:6px 12px;margin:0 6px 8px 0;border-radius:99px;font-size:.82em;font-weight:600;text-decoration:none;{"background:#1d1b19;color:#fff" if on else "border:1px solid #d9d4cb;color:#1d1b19"}">{t}</a>'
def by_band(bs):
    out='<p style="margin:0 0 6px;font-size:.75em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Age</p><p>'+''.join(pill(n,'#age-'+sl(n)) for n,a,z in BANDS if any(b.get('age') and b['age'][0]<=z and b['age'][1]>=a for b in bs))+'</p>'
    seen=set()
    for n,a,z in BANDS:
        sub=[b for b in bs if b.get('age') and b['age'][0]<=z and b['age'][1]>=a and b['t'] not in seen]
        if not sub:continue
        seen|={b['t'] for b in sub}
        out+=f'<h3 id="age-{sl(n)}">Ages {n}</h3>'+grid(sub)
    rest=[b for b in bs if b['t'] not in seen]
    if rest:out+='<h3>All ages</h3>'+grid(rest)
    return out
_fan=''.join(f'<span style="display:inline-block;width:34px;margin-left:{0 if k==0 else -10}px;transform:rotate({(k-1)*10}deg);vertical-align:middle">{ccov(BY[t.lower()],"34px")}</span>' for k,t in enumerate(["The Gruffalo","The Wild Robot","Charlotte's Web"]) if t.lower() in BY)
KBOX=f'<p style="text-align:right;margin:0 0 12px"><a href="{PICK}" style="display:inline-flex;align-items:center;gap:12px;background:linear-gradient(120deg,#ffe8a8,#ffc9de 50%,#bfe3ff);color:#1d1b19;border-radius:22px;padding:10px 16px;text-decoration:none;font-weight:700;box-shadow:0 8px 18px -10px rgba(0,0,0,.35)"><span>{_fan}</span><span style="font-size:1.05em">Loved a book?</span><span style="background:#1d1b19;color:#ffd28a;border-radius:99px;padding:7px 14px;font-size:.9em">Find their next one →</span></a></p>'
P=[]
def page(slug,title,desc,body):P.append(dict(slug=slug,title=title,desc=desc[:155],html=KBOX+body))
# genre and occasion pages
for g in GEN:
    bs=[BY[x['t'].lower()] for x in CAT if g in x.get('g',[])]+[b for b in CAT if set(b['ap'])&set(G2A.get(g,[])) and g not in b.get('g',[])]
    bs=list({b['t']:b for b in bs}.values())
    others=''.join(pill(x,HUB+sl(x)+'/',x==g) for x in GEN)
    page(sl(g),f"{g} books for kids",f"Children's {g.lower()} books by age, from picture books to middle grade, with a line on each.",crumb('Genre',g)+f'<p style="margin:0 0 6px;font-size:.75em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Other genres</p><p>{others}</p>'+by_band(bs)+CTA())
def ages(v):
    n=[int(z) for z in re.findall(r'\d+',v or '')]
    return [n[0],n[-1]] if n else None
_OLDF={b['title'].lower()[:20]:b.get('cover') for b in R['before_the_film']}
FILM=[]
for x in json.load(open('/Users/sayuj/projects/wanderingmirages/research/kids-films-2027.json'))['items']:
    c=x.get('cover') or next((v for k,v in _OLDF.items() if k and x['title'].lower().startswith(k[:12])),'') or ''
    FILM.append(dict(t=x['title'],a=x.get('author',''),age=ages(x.get('age','')),ap=[],s=x.get('summary',''),c=c,film=(x.get('platform','')+', '+x.get('date','')).strip(', '),conf=x['date_confidence']))
for o in OCC:
    if o=='Before the film':
        body=crumb('Occasion',o)+'<h2>Coming with a date</h2>'+grid([b for b in FILM if b['conf']!='announced, no date'],lambda b:E(b.get('film','')))+'<h2>Announced, no date yet</h2>'+grid([b for b in FILM if b['conf']=='announced, no date'],lambda b:E(b.get('film','')))+CTA();page('before-the-film','Read it before the film: children\'s books coming to the screen','Children\'s books with films and series on the way, with dates, so kids can read them first.',body);continue
    bs=[BY[x['t'].lower()] for x in CAT if o in x.get('o',[])]+[b for b in CAT if set(b['ap'])&set(O2A.get(o,[])) and o not in b.get('o',[])]
    bs=list({b['t']:b for b in bs}.values())
    others=''.join(pill(x,HUB+sl(x)+'/' if x!='Before the film' else HUB+'before-the-film/',x==o) for x in OCC)
    page(sl(o) if o!='Funny' else 'funny-reads',f"{o} books for kids" if o not in('Long car trip','Holidays') else f"Children's books for {o.lower()}s" if o=='Long car trip' else "Children's books for the holidays",f"Children's books for {o.lower()}, sorted by age, with a line on each.",crumb('Occasion',o)+f'<p style="margin:0 0 6px;font-size:.75em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Other occasions</p><p>{others}</p>'+by_band(bs)+CTA())
# research list pages
LISTS=[]
for name,bs in R['age_pages'].items():
    t=re.sub(r'\s*\(.*?\)','',name);m=re.search(r'\(([^)]*)\)',name);rng=m.group(1) if m else ''
    s=sl(t)+('-'+sl(rng) if rng and 'any' not in rng else '');LISTS.append((name,s,bs))
    page(s,name.replace('-',' to ').replace('(','for ages ').replace(')','').replace('for ages any age','for ages'),f"{name}: {len(bs)} children's books with ages and a line on each.",crumb('Lists',E(name))+grid([BY[b['title'].lower()] for b in bs])+CTA())
# books like pages
for p in R['pairings']:
    x=BY[p['x'].lower()];y=BY[p['y'].lower()]
    pool=[b for b in CAT if b['t'] not in (x['t'],y['t'])]
    sc=sorted(pool,key=lambda b:-(len(set(b['ap'])&set(x['ap']))*3+(1 if 'fav' in b.get('lib',[]) else 0)))[:4]
    sc=[b for b in sc if set(b['ap'])&set(x['ap'])]
    body=crumb('If they loved',E(x['t']))+f'<div style="display:flex;gap:16px;align-items:center;background:#f6f2ea;border-radius:12px;padding:14px;margin:0 0 20px"><div style="width:70px;flex:none">{ccov(x)}</div><p style="margin:0;line-height:1.5">If your child loved <b>{E(x["t"])}</b> by {E(x["a"])}, start with <b>{E(y["t"])}</b>. {E(p["link"])}</p></div>'+grid([y],lambda b:'The closest match')+('<h3>More to try</h3>'+grid(sc,lambda b:'Also: '+', '.join(sorted(set(b['ap'])&set(x['ap'])))) if sc else '')+CTA('?book='+html.escape(x['t']).replace(' ','%20'))
    page('books-like-'+sl(x['t']),f"Books like {x['t']}",f"Children's books like {x['t']}: what to read next, with the reason for each match.",body)
TT={'animals':'Animal books for kids','kindness-and-feelings':'Books about kindness and feelings for kids','achievers':'Books about achievers for kids','true-stories':'True stories for kids','myths-and-folk-tales':'Myths and folk tales for kids','poetry':'Poetry for kids','indian-traditional-stories':'Indian traditional stories for kids','traditional-stories':'Traditional stories for kids','inspirational-stories':'Inspirational stories for kids','first-book-to-read-alone':'First books to read alone','group-read-aloud':'Books to read aloud to a group','science-fiction':'Science fiction for kids'}
P=[dict(p,title=TT.get(p['slug'],p['title'])) for p in P if p['slug']!='funny-reads']
json.dump(P,open('../drafts/kids-pages.json','w'),ensure_ascii=False)
# hub
H2='<h2 style="font-size:1.7em;margin:1.4em 0 .5em">'
CARD='flex:1 1 150px;border-radius:14px;padding:12px;text-decoration:none;color:#1d1b19;display:block'
AGEC=['#ffe8a8','#ffd9c9','#cce3fd','#caecc8','#e4deff','#ffd1e3']
def bcard(lab,t,au,tags,note,col,q):
    return f'<a href="{PICK}?book={q}" style="display:flex;gap:18px;align-items:flex-start;background:{col};color:#fff;border-radius:18px;padding:20px;text-decoration:none"><div style="width:120px;flex:none">'+cov(t,'120px')+f'</div><div style="line-height:1.4"><p style="margin:0 0 8px;font-size:.78em;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#ffd28a">{lab}</p><p style="margin:0;font-size:1.55em;line-height:1.15;font-weight:600">{t}</p><p style="margin:6px 0 8px">{au}</p><p style="margin:0 0 10px;font-size:.82em;font-weight:700;color:#ffd28a">{tags}</p><p style="margin:0;font-size:.95em">{note}</p></div></a>'
def bbig(lab,t,au,tags,note,col,q):
    return f'<a href="{PICK}?book={q}" style="grid-row:span 2;display:flex;flex-direction:column;align-items:center;text-align:center;background:{col};color:#fff;border-radius:22px;padding:28px;text-decoration:none"><div style="width:190px">'+cov(t,'190px')+f'</div><p style="margin:18px 0 6px;font-size:.8em;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#ffd28a">{lab}</p><p style="margin:0;font-size:2.1em;line-height:1.1;font-weight:600">{t}</p><p style="margin:6px 0 10px;font-size:1.05em">{au}</p><p style="margin:0 0 12px;font-size:.85em;font-weight:700;color:#ffd28a">{tags}</p><p style="margin:0;font-size:1em;max-width:420px">{note}</p></a>'
def inner(lab,t,au,tags,note,q):
    return f'<a href="{PICK}?book={q}" style="display:flex;gap:16px;align-items:flex-start;background:rgba(255,255,255,.07);border-radius:16px;padding:14px;text-decoration:none;color:#fff"><div style="width:110px;flex:none">'+cov(t,'110px')+f'</div><div style="line-height:1.4;min-width:0"><p style="margin:0 0 6px;font-size:.75em;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#ffd28a">{lab}</p><p style="margin:0;font-size:1.45em;line-height:1.1;font-weight:600">{t}</p><p style="margin:4px 0 6px;font-size:.92em;color:#d9d3c7">{au}</p><p style="margin:0 0 8px;font-size:.82em;font-weight:700;color:#ffd28a">{tags}</p><p style="margin:0;font-size:.92em;color:#e9e4da">{note}</p></div></a>'
hub=KBOX+'<h2 style="font-size:1.7em;margin:1.4em 0 .5em">This month</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:18px;margin:0 0 26px">'
hub+=f'<a href="{PICK}?book=All%20the%20Blues%20in%20the%20Sky" style="min-width:0;display:flex;flex-wrap:wrap;gap:24px;align-items:center;background:#23392d;color:#fff;border-radius:24px;padding:28px;text-decoration:none"><div style="width:190px;flex:none">'+cov('All the Blues in the Sky','190px')+'</div><div style="flex:1;min-width:200px"><p style="margin:0 0 8px;font-size:.8em;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#ffd28a">New pick</p><p style="margin:0;font-size:2.3em;line-height:1.05;font-weight:600">All the Blues in the Sky</p><p style="margin:8px 0 6px;font-size:1.1em">Renée Watson</p><p style="margin:0 0 12px;font-size:.88em;font-weight:700;color:#ffd28a">Ages 8 to 12 · Kindness and feelings · 2026 Newbery Medal</p><p style="margin:0;font-size:1.02em">Sage, 13, joins a grief group after her best friend dies.</p></div></a>'
hub+='<div style="min-width:0;background:#1f2f4d;color:#fff;border-radius:24px;padding:24px"><p style="margin:0 0 14px;font-size:.8em;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#ffd28a">Books of the month</p><div style="display:flex;flex-direction:column;gap:12px">'
hub+=inner('Chapter book',"The Magician's Nephew",'C. S. Lewis','Ages 8 to 12 · Fantasy · Before the film',"How Narnia began. Greta Gerwig's film comes out on 12 February 2027.","The%20Magician's%20Nephew")
hub+=inner('Picture book','How the Grinch Stole Christmas!','Dr. Seuss','Ages 3 to 5 · Funny · Holidays',"The Grinch steals the Whos' presents and learns that Christmas does not depend on gifts.",'How%20the%20Grinch%20Stole%20Christmas!')+'</div></div></div>'
hub+='<div style="display:flex;flex-wrap:wrap;gap:24px;align-items:center;background:linear-gradient(160deg,#bde0fe,#fff1c1);border-radius:24px;padding:24px;margin:0 0 26px"><a href="https://challenges.wanderingmirages.com/kids/" style="flex:none;width:200px"><img src="https://challenges.wanderingmirages.com/img/kids-poster.png" alt="Kids Book Bingo card" style="width:200px;border-radius:16px;box-shadow:0 14px 28px -16px rgba(0,0,0,.45);display:block"></a><div style="flex:1;min-width:220px;color:#202e4d"><p style="margin:0 0 6px;font-size:.8em;font-weight:800;letter-spacing:.12em;text-transform:uppercase">2027 reading challenge</p><p style="margin:0 0 8px;font-size:2em;line-height:1.05;font-weight:700">Kids Book Bingo</p><p style="margin:0 0 14px;font-size:1.02em">Twelve squares to colour in, from an animal story to a book with a film. Print the card for the fridge, and finish a row for a certificate.</p><a href="https://challenges.wanderingmirages.com/kids/" style="display:inline-block;background:#ff6b6b;color:#fff;border-radius:99px;padding:11px 18px;font-weight:700;text-decoration:none;margin:0 8px 8px 0">Print the bingo card</a><a href="https://challenges.wanderingmirages.com/" style="display:inline-block;background:#202e4d;color:#fff;border-radius:99px;padding:11px 18px;font-weight:700;text-decoration:none;margin:0 8px 8px 0">See the grown-ups&#39; challenge</a></div></div>'
hub+='<h2 style="font-size:1.7em;margin:1.4em 0 .5em">By age</h2><div style="display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px">'
for i,(name,s,bs) in enumerate(LISTS[:6]):
    st=''.join(f'<div style="width:46px;margin-left:{0 if k==0 else -14}px;transform:rotate({(k-1)*6}deg)">{ccov(BY[b["title"].lower()],"46px")}</div>' for k,b in enumerate([b for b in bs if b.get('cover')][:3]))
    m=re.search(r'(\d+)\s*-\s*(\d+)',name);lab=f'Ages {m.group(1)} to {m.group(2)}' if m else name
    kind=re.sub(r'\s*(for|to read aloud)?\s*(babies|\d+-\d+ year olds|\(\d+-\d+\)|\d+-\d+)\s*','',name).strip() or name
    hub+=f'<a href="{HUB}{s}/" style="{CARD};background:{AGEC[i]}"><div style="display:flex;justify-content:center;height:80px;align-items:flex-end">{st}</div><p style="margin:8px 0 0;text-align:center;font-weight:700">{lab}</p><p style="margin:0;text-align:center;font-size:.82em">{E(kind)}</p></a>'
hub+='</div>'
hub+=AW.replace('<h3','<h2').replace('</h3>','</h2>')
hub+='<p style="margin:0 0 6px;font-size:.75em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Genre</p><p>'+''.join(f'<a href="{HUB}{sl(g)}/" style="{CHIP};background:{GC[i]}">{g}</a>' for i,g in enumerate(GEN))+'</p>'
hub+='<p style="margin:0 0 6px;font-size:.75em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Occasion</p><p>'+''.join(f'<a href="{HUB}{"before-the-film" if o=="Before the film" else sl(o)}/" style="{CHIP};background:#1f2f4d;color:#fff">{o}</a>' for o in OCC)+'</p>'
hub+='<p style="margin:0 0 6px;font-size:.75em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">More lists</p><p>'+''.join(f'<a href="{HUB}{s}/" style="{CHIP};border:1px solid #d9d4cb;background:#fff">{E(re.sub(r"\s*\(.*?\)","",n))}</a>' for n,s,b in LISTS[6:])+'</p>'
PAN='flex:1 1 260px;min-width:0;border-radius:14px;padding:14px;text-decoration:none;color:#1d1b19;display:block'
strip=lambda bs:'<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:10px">'+''.join(f'<div style="width:64px">{ccov(b,"64px")}</div>' for b in bs)+'</div>'
pr=R['pairings'][:2]
hub+='<div style="display:flex;flex-wrap:wrap;gap:12px;margin:14px 0 24px">'
hub+=f'<a href="{HUB}before-the-film/" style="{PAN};background:#fff3dc"><b style="font-size:1.2em">Read it before the film</b>{strip(FILM[:10])}</a></div>'
PC=['#ffe8a8','#ffd9c9','#cce3fd','#caecc8','#e4deff','#ffd1e3']
hub+='<h2 style="font-size:1.7em;margin:1.4em 0 .5em">If they loved…</h2><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px;margin:0 0 8px">'+''.join(f'<a href="{HUB}books-like-{sl(p["x"])}/" style="display:block;background:{PC[n%6]};border-radius:16px;padding:14px;text-decoration:none;color:#1d1b19"><div style="display:flex;align-items:center;justify-content:center;gap:10px"><div style="width:64px;flex:none">{ccov(BY[p["x"].lower()],"64px")}</div><span style="font-size:1.4em">→</span><div style="width:64px;flex:none">{ccov(BY[p["y"].lower()],"64px")}</div></div><p style="margin:10px 0 0;font-size:.72em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#6b665f;text-align:center">Loved</p><p style="margin:0;font-size:.95em;font-weight:800;line-height:1.25;text-align:center">{E(p["x"])}</p><p style="margin:6px 0 0;font-size:.72em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#6b665f;text-align:center">Try</p><p style="margin:0;font-size:.95em;font-weight:800;line-height:1.25;text-align:center;color:#b3261e">{E(p["y"])}</p><p style="margin:10px 0 0;text-align:center"><span style="display:inline-block;background:#1d1b19;color:#fff;border-radius:99px;padding:5px 12px;font-size:.75em;font-weight:700">More like this →</span></p></a>' for n,p in enumerate(R['pairings']))+'</div>'+CTA()
hub+='<h2 style="font-size:1.7em;margin:1.4em 0 .5em">Our shelf</h2>'
for a,lab,col in AGES:
    bs=[b for b in B if b[2]==a]
    if not bs:continue
    hub+=f'<details id="age-{sl(a)}" style="margin:0 0 10px"{" open" if a==AGES[0][0] else ""}><summary style="cursor:pointer;display:inline-block;background:{col};border-radius:99px;padding:8px 16px;font-weight:700;list-style:none">{a} · {lab} ({len(bs)})</summary><div style="display:flex;flex-wrap:wrap;gap:14px;margin:12px 0 18px">'
    for t,au,ag,gs,os,note,_cv,tg in bs:
        hub+=f'<div id="b-{sl(t)}" style="flex:0 1 150px;background:#f6f2ea;border-radius:10px;padding:10px">'+cov(t,'100%')+f'<b style="display:block;margin-top:8px;line-height:1.25">{t}</b>{("<span style=\"font-size:.85em\" title=\""+", ".join(TL[x] for x in tg)+"\">"+" ".join(TI[x] for x in tg)+"</span><br>") if tg else ""}<span style="font-size:.8em">{html.escape(au)}</span><br><span style="font-size:.72em;font-weight:600;color:#b3261e">{" · ".join(dict.fromkeys(gs+os))}</span><p style="font-size:.85em;line-height:1.4;margin:6px 0 0">{note}</p></div>'
    hub+='</div></details>'
hub+=H2.replace('<h2','<h2 id="read-aloud"')+'Read-aloud diary</h2><div style="display:flex;gap:16px;align-items:flex-start;background:#f6f2ea;border-radius:10px;padding:14px;margin:0 0 14px"><img src="https://covers.openlibrary.org/b/id/10626869-M.jpg" alt="The Lion, the Witch and the Wardrobe" style="width:56px;height:auto;border-radius:3px;flex:none"><div style="line-height:1.45"><b>The Lion, the Witch and the Wardrobe</b><p style="margin:8px 0;border-left:3px solid #b3261e;padding-left:10px">The best part: we\'d happily go back to tea with the faun.</p><p style="margin:8px 0;border-left:3px solid #b3261e;padding-left:10px">We talked about: why Edmund lets Lucy down.</p></div></div>'
open('../drafts/kids-hub.html','w').write(hub)
print(len(P),'pages',len(hub))

import json,re,html
R=json.load(open('/Users/sayuj/projects/wanderingmirages/research/kids-parents-verified.json'))
LL={l['id']:l for l in json.load(open('/Users/sayuj/projects/wanderingmirages/plan/lists.json'))}
C=json.load(open('covers.json'))
sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
G2A={'Animals':['animals'],'Adventure':['adventure'],'Fantasy':['magic'],'Mystery':['mystery'],'Funny':['funny'],'Kindness and feelings':['feelings'],'Myths and folk tales':['folk tale'],'Traditional stories':['folk tale'],'Indian traditional stories':['India','folk tale'],'True stories':['true story'],'Poetry':['rhyme'],'History':['history'],'Science fiction':['science'],'Achievers':['true story'],'Inspirational stories':['bravery']}
O2A={'Bedtime':['bedtime calm'],'Group read-aloud':['read-aloud'],'First book to read alone':['first reader'],'Funny':['funny']}
def ages(s):
    n=[int(x) for x in re.findall(r'\d+',s or '')]
    if not n:return None
    if 'up' in s:return [n[0],14]
    return [n[0],n[-1]]
cat={}
def add(t,a,ag,ap,s,c,**k):
    key=t.lower()
    if key in cat:
        e=cat[key];e['ap']=sorted(set(e['ap'])|set(ap));e['s']=e['s'] or s;e['c']=e['c'] or c;e['age']=e['age'] or ag
        for kk,v in k.items():e.setdefault(kk,v)
        return
    cat[key]=dict(t=t,a=a,age=ag,ap=sorted(set(ap)),s=s or '',c=c or '',**k)
for x in LL['kids']['items']:
    gs=[g.strip() for g in x['genres'].split(',') if g.strip()];os_=[o.strip() for o in x['occasions'].split(',') if o.strip()]
    ap=[a for g in gs for a in G2A.get(g,[])]+[a for o in os_ for a in O2A.get(o,[])]
    c=x.get('cover') or (f"https://covers.openlibrary.org/b/id/{C[x['title']]}-M.jpg" if C.get(x['title']) else '')
    add(x['title'],x['author'],ages(x['age']),ap,re.sub(r'<[^>]+>|Read my review','',x['note']).strip(),c,lib=x.get('tags',[]),g=gs,o=os_)
PAGES=[]
for name,bs in R['age_pages'].items():
    for b in bs:
        add(b['title'],b['author'],ages(b.get('age')),b.get('appeal',[]),b.get('summary'),b.get('cover'),aw=b.get('award',''),pg=[name])
        e=cat[b['title'].lower()];e.setdefault('pg',[]);name in e['pg'] or e['pg'].append(name)
for p in R['pairings']:
    add(p['x'],p['x_author'],None,p.get('x_appeal',[]),'',p.get('x_cover'))
    add(p['y'],p['y_author'],None,p.get('y_appeal',[]),'',p.get('y_cover'))
for b in R['before_the_film']:
    add(b['title'],b['author'],ages(b.get('age')),[],'',b.get('cover'),film=b['date_platform'])
    cat[b['title'].lower()]['film']=b['date_platform']
CAT=list(cat.values())
PAIRS=[dict(x=p['x'],y=p['y'],why=p['link']) for p in R['pairings']]
json.dump(dict(books=CAT,pairs=PAIRS),open('../../kids/data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(CAT),'books')

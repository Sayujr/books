import json,re,subprocess,urllib.request,urllib.parse,os,sys
R='/Users/sayuj/projects/wanderingmirages/research/covers_2010_2025.json'
d=json.load(open(R))
UA={'User-Agent':'Mozilla/5.0'}
def slug(s):return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:40]
def get(u,f):
  try:
    b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20).read()
    if len(b)<2000:return False
    open(f+'.raw','wb').write(b)
    subprocess.run(['sips','-s','format','jpeg','-Z','600',f+'.raw','--out',f],capture_output=True)
    os.remove(f+'.raw');return os.path.exists(f)
  except Exception as e:print('ERR',u,e);return False
def ol(t,a):
  q=urllib.parse.urlencode({'title':t,'author':a or '','limit':3,'fields':'cover_i'})
  try:
    j=json.load(urllib.request.urlopen(urllib.request.Request('https://openlibrary.org/search.json?'+q,headers=UA),timeout=20))
    for x in j['docs']:
      if x.get('cover_i'):return 'https://covers.openlibrary.org/b/id/%s-L.jpg'%x['cover_i']
  except Exception as e:print('OLERR',t,e)
items=[('y',x) for x in d['years']]+[('w',x) for x in d['went_through_something']]
for k,x in items:
  f='%s-%s-%s.jpg'%(k,x['year'],slug(x['title']))
  x['file']=f
  if os.path.exists(f):continue
  ok=x.get('image') and get(x['image'],f)
  if not ok:
    u=ol(x['title'],x.get('author'));ok=u and get(u,f)
  if not ok:print('MISSING',f);x['file']=None
json.dump(d,open('covers.json','w'),indent=1)

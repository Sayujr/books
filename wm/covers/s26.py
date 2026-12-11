import subprocess,urllib.request,os
L=[("offseason","https://s26162.pcdn.co/wp-content/uploads/2025/12/Avigayl-Sharp-Offseason.jpg"),("dog-days","https://s26162.pcdn.co/wp-content/uploads/2025/12/Emily-LaBarge-Dog-Days.jpg"),("fallow","https://s26162.pcdn.co/wp-content/uploads/2026/08/9780374621148-scaled.avif"),("minihorror","https://s26162.pcdn.co/wp-content/uploads/2026/11/Minihorror-509x815-1.jpg"),("baron","https://s26162.pcdn.co/wp-content/uploads/2026/11/91fIt5-1DEL._SL1500_.avif"),("true-grit","https://s26162.pcdn.co/wp-content/uploads/2026/11/unknown.jpg"),("rabbi","https://s26162.pcdn.co/wp-content/uploads/2026/11/81ZzG9XXdBL._SL1500_.jpg"),("new-world","https://s26162.pcdn.co/wp-content/uploads/2026/06/9780374619701-scaled.avif")]
for n,u in L:
  f='s26-%s.jpg'%n
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read()
  open(f+'.raw','wb').write(b);subprocess.run(['sips','-s','format','jpeg','-Z','600',f+'.raw','--out',f],capture_output=True);os.remove(f+'.raw');print(f,os.path.getsize(f) if os.path.exists(f) else 'FAIL')

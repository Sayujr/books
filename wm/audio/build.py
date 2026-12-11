import html,re
I='https://m.media-amazon.com/images/I/'
A=[ # title, author, narrator, length, bucket, tags, img, note
("Once a Runner","John L. Parker Jr.","Patrick Lawlor","8h 33m","5 to 10 hours",["Long runs"],"51G0SAojRPL","A college miler gives up everything to train for one race. Runners pass this novel to each other."),
("Racing the Rain","John L. Parker Jr.","Jim Meskimen","10h 48m","10 to 20 hours",["Long runs"],"51lztrFvGtL","The prequel to Once a Runner follows Quenton Cassidy as a boy in Florida."),
("The Running Ground","Nicholas Thompson","Nicholas Thompson","6h 27m","5 to 10 hours",["Long runs","Read by the author"],"61sTnzAU7NL","A father and son story about running, told by the author himself."),
("Revisiting Mahabharata with Devdutt Pattanaik","Devdutt Pattanaik","Devdutt Pattanaik","5h 15m","5 to 10 hours",["Read by the author","Road trips"],"51-Dxp+f-zL","Pattanaik walks through the epic and what it says about duty and choice."),
("Harry Potter and the Sorcerer's Stone (Full-Cast Edition)","J.K. Rowling","Hugh Laurie, Riz Ahmed and others","8h 41m","5 to 10 hours",["Full cast","Road trips"],"51ym2M+-kiL","A full cast of actors performs the first book, with Hugh Laurie as Dumbledore."),
("Pride and Prejudice","Jane Austen","Marisa Abela, Harris Dickinson, Glenn Close and others","4h 34m","Under 5 hours",["Full cast"],"518WZRzMndL","This Audible drama adapts the novel for a full cast in under five hours."),
("The End of Everything","M. John Harrison","Russ Bain","3h 50m","Under 5 hours",["Commute"],"513j1twszGL","The 2026 Booker winner is short enough to finish in a few commutes."),
("The God of Small Things","Arundhati Roy","Sneha Mathan","11h 45m","10 to 20 hours",["Road trips"],"417SKT1Z9jL","Twins in Kerala and the day that changed their family."),
("Anna Karenina","Leo Tolstoy","Maggie Gyllenhaal","35h 35m","20 hours and up",["Star narrators"],"51Rex9UOXdL","Maggie Gyllenhaal reads all of Tolstoy's novel."),
("Adventures of Huckleberry Finn","Mark Twain","Elijah Wood","10h 10m","10 to 20 hours",["Star narrators","Road trips"],"517qEjjMXyL","Elijah Wood reads Huck's journey down the Mississippi."),
("A Christmas Carol","Charles Dickens","Tim Curry","3h 31m","Under 5 hours",["Star narrators","Commute"],"51tVYzkGA4L","Tim Curry reads the Dickens classic in about three and a half hours."),
("All Systems Red","Martha Wells","Kevin R. Free","3h 17m","Under 5 hours",["Commute"],"41pWTv4OU-L","A security robot that would rather watch TV has to protect its humans. It is the first Murderbot novella."),
("The Year of Magical Thinking","Joan Didion","Vanessa Redgrave","1h 28m","Under 5 hours",["Star narrators","Commute"],"513oKbpMTgL","Didion's account of the year after her husband died, read by Vanessa Redgrave."),
("Winnie-the-Pooh","A. A. Milne","Peter Dennis","2h 46m","Under 5 hours",["For kids","Road trips"],"51PF3vtsvbL","The original Pooh stories, gently read for families."),
("Alice's Adventures in Wonderland","Lewis Carroll","Scarlett Johansson","2h 44m","Under 5 hours",["For kids","Star narrators"],"51ziBffUrxL","Scarlett Johansson reads Alice for children and adults."),
("Great Poems for Children","Edward Lear, Lewis Carroll and others","Alex Jennings, Emilia Fox and others","1h 9m","Under 5 hours",["For kids"],"51QByJ-jp6L","Classic children's poems read by British actors in about an hour."),
]
LEN=["Under 5 hours","5 to 10 hours","10 to 20 hours","20 hours and up"]
FOR=["Long runs","Road trips","Commute","Read by the author","Full cast","Star narrators","For kids"]
sl=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
CH='display:inline-block;font-size:.8em;font-weight:600;border-radius:99px;padding:5px 11px;margin:0 6px 8px 0;text-decoration:none'
import random;random.seed(4)
h='<div style="background:#1d1b19;border-radius:14px;padding:22px;margin:0 0 22px"><div style="display:flex;gap:3px;align-items:flex-end;height:40px">'+''.join(f'<div style="flex:1;height:{random.randint(8,40)}px;background:#ffd28a;border-radius:3px"></div>' for _ in range(48))+'</div><div style="display:flex;gap:8px;margin-top:16px;overflow:hidden">'+''.join(f'<img src="{I}{a[6]}._SL200_.jpg" alt="{html.escape(a[0])}" style="width:64px;height:64px;border-radius:6px;flex:none">' for a in A[:8])+'</div></div>'
h+='<p style="margin:0 0 6px;font-size:.8em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Length</p><p>'+''.join(f'<a href="#len-{sl(l)}" style="{CH};background:#f6f2ea;color:#1d1b19">{l}</a>' for l in LEN)+'</p>'
h+='<p style="margin:0 0 6px;font-size:.8em;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a8276">Best for</p><p>'+''.join(f'<a href="#for-{sl(f)}" style="{CH};background:#23392d;color:#fff">{f}</a>' for f in FOR)+'</p>'
for l in LEN:
    h+=f'<h3 id="len-{sl(l)}">{l}</h3>'
    for t,au,nar,ln,b,tags,img,note in [a for a in A if a[4]==l]:
        h+=f'<div id="a-{sl(t)}" style="display:flex;gap:14px;align-items:flex-start;background:#f6f2ea;border-radius:10px;padding:12px;margin:0 0 12px"><img src="{I}{img}._SL300_.jpg" alt="{html.escape(t)}" style="width:84px;height:84px;border-radius:6px;flex:none"><div style="line-height:1.45"><b>{html.escape(t)}</b><br><span style="font-size:.85em">{html.escape(au)} · Narrated by {html.escape(nar)}</span><br><span style="font-size:.75em;font-weight:600;color:#b3261e">{ln} · {" · ".join(tags)}</span><p style="font-size:.9em;margin:6px 0 0">{html.escape(note)}</p></div></div>'
h+='<h3>Best for</h3>'
for f in FOR:
    bs=[a for a in A if f in a[5]]
    h+=f'<p id="for-{sl(f)}" style="margin:14px 0 6px;font-weight:700">{f}</p><div style="display:flex;flex-wrap:wrap;gap:8px">'+''.join(f'<a href="#a-{sl(a[0])}" title="{html.escape(a[0])}"><img src="{I}{a[6]}._SL150_.jpg" alt="{html.escape(a[0])}" style="width:56px;height:56px;border-radius:6px;display:block"></a>' for a in bs)+'</div>'
open('../drafts/audiobooks.html','w').write(h);print(len(h))

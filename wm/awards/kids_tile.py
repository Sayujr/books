import html,re
E_=html.escape
F="font-family:'Fredoka','Nunito','Trebuchet MS',sans-serif"
STAR='<svg width="{s}" height="{s}" viewBox="0 0 256 256" fill="{c}" aria-hidden="true"><path d="M234.29,114.85l-45,38.83L203,211.75a16.4,16.4,0,0,1-24.5,17.82L128,198.49,77.47,229.57A16.4,16.4,0,0,1,53,211.75l13.76-58.07-45-38.83A16.46,16.46,0,0,1,31.08,86l59-4.76,22.76-55.08a16.36,16.36,0,0,1,30.27,0l22.75,55.08,59,4.76a16.46,16.46,0,0,1,9.37,28.86Z"/></svg>'
def kids_tile(cat,title,author,cover,quote='',w=196,title_attr=''):
  stars=''.join(STAR.format(s=s,c=c) for s,c in ((16,'#ffc83d'),(22,'#ff5fa2'),(16,'#4fb3ff')))
  wm=lambda l,c:f'<span style="display:inline-block;width:30px;height:30px;line-height:30px;border-radius:9px;background:{c};color:#fff;{F};font-weight:700;font-size:18px">{l}</span>'
  im=f'<img src="{E_(cover)}" alt="{E_(title)}" style="width:104px;height:156px;object-fit:cover;border-radius:4px;border:3px solid #fff;display:block;margin:8px auto 0;box-shadow:0 8px 14px -8px rgba(0,0,0,.6)"/>' if cover else ''
  q=f'<p style="margin:6px 0 0;font-size:11px;line-height:1.35;color:#c9cff0;font-style:italic">{E_(quote)}</p>' if quote else ''
  return (f'<div style="width:{w}px;background:linear-gradient(180deg,#2b3480,#3d2a78);border:2px solid #ffc83d;border-radius:16px;padding:12px 8px 12px;box-sizing:border-box;text-align:center;color:#fff;font-family:'Nunito','Trebuchet MS',sans-serif">'
   f'<div style="display:flex;align-items:center;justify-content:center;gap:5px">{wm("W","#ff5fa2")}{wm("M","#4fb3ff")}<span style="{F};font-weight:600;font-size:10px;line-height:1.1;color:#ffc83d;text-align:left">Kids<br>Awards</span></div>'
   f'<div style="display:flex;align-items:center;justify-content:center;gap:3px;margin-top:6px">{stars}</div>'
   f'<div style="font-size:8px;font-weight:800;letter-spacing:.15em;color:#c9cff0;margin-top:4px">SPECIAL AWARD</div>'
   f'<div title="{E_(title_attr)}" style="{F};font-weight:700;font-size:{18 if len(cat)<18 else 16}px;line-height:1.1;margin-top:3px">{E_(cat)}</div>'
   f'{im}<p style="margin:9px 0 0;font-size:13px;font-weight:700;line-height:1.25;{F}">{E_(title)}</p><p style="margin:2px 0 0;font-size:12px;color:#c9cff0">{E_(author)}</p>{q}'
   f'<span style="display:inline-block;margin-top:9px;background:#ffc83d;color:#2a2360;border-radius:99px;padding:4px 10px;font-size:9px;font-weight:800;{F}">Wandering Mirages Kids Awards</span></div>')

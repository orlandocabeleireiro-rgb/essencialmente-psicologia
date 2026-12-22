import subprocess, pathlib
here=pathlib.Path(__file__).parent.resolve()
HEAD="""<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=DM+Sans:wght@400;600&display=swap" rel="stylesheet"><style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1200px;height:630px;overflow:hidden}body{font-family:'DM Sans',sans-serif;position:relative}.serif{font-family:'Cormorant Garamond',serif;font-weight:500}.eb{font-size:20px;letter-spacing:.16em;text-transform:uppercase;font-weight:600}</style></head><body>"""
ler=HEAD+"""<div style="position:absolute;inset:0;background:#F7F5F0"></div>
<svg style="position:absolute;inset:0" width="1200" height="630"><path d="M560 0 H1200 V630 H640 C 560 470 700 300 560 0Z" fill="#1E4D4E"/><circle cx="1130" cy="70" r="150" fill="#163B3C"/></svg>
<div style="position:absolute;left:70px;top:64px;width:520px">
<div style="display:flex;align-items:center;gap:14px"><img src="logo.png" style="width:56px;height:56px;border-radius:50%"><p style="font-size:20px;color:#1E4D4E;font-weight:600">EssencialMente</p></div>
<p class="eb" style="color:#5F806A;margin-top:56px">Grupo online · Janeiro</p>
<h1 class="serif" style="font-size:96px;line-height:.95;color:#1D2B2B;margin-top:16px">Ler para<br><em style="color:#1E4D4E">cuidar</em></h1>
<p style="font-size:26px;line-height:1.35;color:#4E5C5A;margin-top:26px">Leitura e reflexão para mulheres, com a psicóloga Hérica Melo</p>
<p style="font-size:22px;color:#1E4D4E;font-weight:600;margin-top:26px">4 sábados · 13h Lisboa · 10h Brasília</p>
</div>
<div style="position:absolute;left:640px;top:115px;display:flex;gap:22px">
<img src="capa-aurora.jpg" style="width:160px;height:240px;object-fit:cover;border-radius:6px;box-shadow:0 18px 36px rgba(0,0,0,.35);transform:rotate(-4deg) translateY(20px)">
<img src="capa-sintomas.jpg" style="width:160px;height:240px;object-fit:cover;border-radius:6px;box-shadow:0 18px 36px rgba(0,0,0,.35)">
<img src="capa-vertigem.jpg" style="width:160px;height:240px;object-fit:cover;border-radius:6px;box-shadow:0 18px 36px rgba(0,0,0,.35);transform:rotate(4deg) translateY(20px)">
</div>
<p style="position:absolute;left:640px;width:524px;top:430px;text-align:center;color:#F7F5F0;font-size:24px" class="serif"><em>Que livro lemos juntas?</em></p>
<p style="position:absolute;left:640px;width:524px;top:478px;text-align:center;color:#BFD2C3;font-size:18px;font-weight:600;letter-spacing:.06em">VOTE E ENTRE NA LISTA DE ESPERA</p>
</body></html>"""
site=HEAD+"""<div style="position:absolute;inset:0;background:#F7F5F0"></div>
<svg style="position:absolute;inset:0" width="1200" height="630"><path d="M0 470 C 300 400 700 600 1200 440 L1200 630 L0 630Z" fill="#E4EBE3"/><path d="M0 520 C 340 450 760 650 1200 500" stroke="#5F806A" stroke-width="2" fill="none"/><circle cx="1050" cy="150" r="210" fill="#E4EBE3"/></svg>
<img src="logo.png" style="position:absolute;left:910px;top:60px;width:280px;height:280px;border-radius:50%;box-shadow:0 20px 50px rgba(29,43,43,.15)">
<div style="position:absolute;left:80px;top:80px;width:760px">
<p class="eb" style="color:#5F806A">EssencialMente · Psicologia online</p>
<h1 class="serif" style="font-size:78px;line-height:1.02;color:#1D2B2B;margin-top:24px">Compreender emoções, relações <em style="color:#1E4D4E">e as mudanças da vida.</em></h1>
<p style="font-size:26px;color:#4E5C5A;margin-top:28px">Psicoterapia online para Portugal e o Brasil · Hérica Melo</p>
</div>
<p style="position:absolute;left:80px;bottom:52px;font-size:22px;color:#1E4D4E;font-weight:600">essencialmentepsi.com</p>
</body></html>"""
for name,h in [('og-ler-para-cuidar',ler),('og-essencialmente',site)]:
    f=here/f'{name}.html'; f.write_text(h,encoding='utf-8')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1200,630','--virtual-time-budget=6000',f'--screenshot={here}/{name}.png',f.as_uri()],check=True,capture_output=True)
from PIL import Image
for name in ['og-ler-para-cuidar','og-essencialmente']:
    Image.open(f'{name}.png').convert('RGB').save(f'{name}.jpg',quality=88)
a=Image.open('og-ler-para-cuidar.jpg');b=Image.open('og-essencialmente.jpg');c=Image.new('RGB',(1200,1270),'white');c.paste(a,(0,0));c.paste(b,(0,640));c.resize((800,847)).save('/tmp/og.png')

import subprocess, pathlib
here = pathlib.Path(__file__).parent.resolve()
HEAD = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:'DM Sans',sans-serif;color:#1D2B2B;background:#F7F5F0;position:relative}
.serif{font-family:'Cormorant Garamond',serif;font-weight:500}
.eyebrow{font-size:30px;letter-spacing:.16em;text-transform:uppercase;font-weight:600;color:#5F806A}
.logo{position:absolute;top:250px;left:50%;transform:translateX(-50%);width:120px;height:120px;border-radius:50%}
.foot{position:absolute;bottom:110px;left:0;right:0;text-align:center;font-size:30px;color:#4E5C5A}
.sticker{border:3px dashed #9FB5A5;border-radius:36px;display:flex;align-items:center;justify-content:center;color:#9FB5A5;font-size:28px;letter-spacing:.06em}
</style></head><body>"""
END = "</body></html>"

s1 = HEAD + """
<svg style="position:absolute;inset:0" width="1080" height="1920"><path d="M0 1380 C 300 1260 620 1520 1080 1340 L1080 1920 L0 1920Z" fill="#E4EBE3"/><path d="M0 1460 C 340 1350 700 1600 1080 1430" stroke="#5F806A" stroke-width="3" fill="none"/></svg>
<img class="logo" src="logo.png">
<div style="position:absolute;top:430px;left:90px;right:90px;text-align:center">
<p class="eyebrow">Novo na EssencialMente</p>
<h1 class="serif" style="font-size:150px;line-height:.98;margin-top:50px">Em janeiro<br>vamos <em style="color:#1E4D4E">ler<br>juntas</em></h1>
<p style="font-size:42px;line-height:1.4;margin-top:60px;color:#4E5C5A">Um grupo online de leitura e reflexão para mulheres, com a psicóloga Hérica Melo e a mediadora de leitura Lívia Teixeira.</p>
</div>
<div style="position:absolute;top:1530px;left:0;right:0;text-align:center">
<p class="serif" style="font-size:64px;color:#1E4D4E"><em>Ler para cuidar</em></p>
<p style="font-size:32px;margin-top:14px;color:#1D2B2B">4 sábados · 13h Lisboa · 10h Brasília</p>
<p style="font-size:28px;margin-top:40px;color:#5F806A;font-weight:600">Toque para escolher o livro →</p>
</div>
""" + END

def book(t, a, d, bg, fg, sub):
    return f"""<div style="background:{bg};border-radius:28px;padding:44px 52px;display:flex;align-items:center;gap:40px">
<div style="width:120px;height:170px;border-radius:8px 14px 14px 8px;background:{fg};opacity:.9;flex:none;display:flex;align-items:flex-end;padding:14px"><div style="height:4px;width:60px;background:{bg}"></div></div>
<div><p class="serif" style="font-size:72px;line-height:1;color:{fg}"><em>{t}</em></p><p style="font-size:28px;font-weight:600;color:{sub};margin-top:10px">{a}</p><p style="font-size:30px;line-height:1.35;margin-top:14px;color:{fg};opacity:.85">{d}</p></div></div>"""

def cov(t, a, d):
    return f"""<div style="flex:1;display:flex;flex-direction:column;align-items:center;text-align:center">
<img src="capa-{t.lower()}.jpg" style="width:270px;height:405px;object-fit:cover;border-radius:8px;box-shadow:0 20px 40px rgba(29,43,43,.22)">
<p class="serif" style="font-size:52px;line-height:1;margin-top:30px"><em>{t}</em></p>
<p style="font-size:24px;font-weight:600;color:#5F806A;margin-top:8px">{a}</p>
<p style="font-size:26px;line-height:1.3;margin-top:10px;color:#4E5C5A">{d}</p></div>"""

s2 = HEAD + """
<img class="logo" src="logo.png">
<div style="position:absolute;top:420px;left:50px;right:50px">
<p class="eyebrow" style="text-align:center">Vote até 30 de dezembro</p>
<h1 class="serif" style="font-size:104px;line-height:1;margin-top:34px;text-align:center">Que livro lemos<br><em style="color:#1E4D4E">juntas?</em></h1>
<div style="display:flex;gap:30px;margin-top:70px">
""" + cov("Aurora", "Marcela Ceribelli", "Exaustão, limites e autocobrança") \
    + cov("Sintomas", "Marcela Ceribelli", "Relações e desilusões amorosas") \
    + cov("Vertigem", "Lela Brandão", "Ansiedade, desempenho e corpo") + """
</div>
<div class="sticker" style="height:200px;margin:60px 30px 0">espaço para o sticker de sondagem</div>
</div>
""" + END

s3 = HEAD.replace("background:#F7F5F0;position:relative", "background:#1E4D4E;position:relative;color:#F7F5F0") + """
<svg style="position:absolute;inset:0" width="1080" height="1920"><circle cx="1000" cy="260" r="260" fill="#163B3C"/><path d="M0 1560 C 320 1460 680 1680 1080 1520" stroke="#5F806A" stroke-width="3" fill="none"/></svg>
<img class="logo" src="logo.png" style="box-shadow:0 0 0 6px rgba(247,245,240,.15)">
<div style="position:absolute;top:420px;left:90px;right:90px">
<p class="eyebrow" style="color:#BFD2C3">Lista de espera aberta</p>
<h1 class="serif" style="font-size:132px;line-height:1;margin-top:40px">Quer<br><em>participar?</em></h1>
<div style="margin-top:56px;font-size:36px;line-height:1.4;color:#D7E1D9">
<p style="padding:26px 0;border-top:1px solid rgba(247,245,240,.25)">4 encontros por videochamada</p>
<p style="padding:26px 0;border-top:1px solid rgba(247,245,240,.25)">Sábados às 13h (Lisboa) · 10h (Brasília)</p>
<p style="padding:26px 0;border-top:1px solid rgba(247,245,240,.25)">23 e 30 de janeiro, 13 e 20 de fevereiro</p>
<p style="padding:26px 0;border-top:1px solid rgba(247,245,240,.25)">Grupo pequeno, de 8 a 12 mulheres</p>
<p style="padding:26px 0;border-top:1px solid rgba(247,245,240,.25);border-bottom:1px solid rgba(247,245,240,.25);color:#F7F5F0;font-weight:600">Encontro aberto gratuito: 10 de janeiro</p>
</div>
<div class="sticker" style="height:160px;margin-top:50px;border-color:#BFD2C3;color:#BFD2C3">espaço para o sticker de link</div>
</div>
<p class="foot" style="color:#BFD2C3">essencialmentepsi.com/ler-para-cuidar</p>
""" + END

for i, html in enumerate([s1, s2, s3], 1):
    f = here / f"s{i}.html"
    f.write_text(html, encoding="utf-8")
    out = here / f"EssencialMente-story-ler-para-cuidar-{i}.png"
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--virtual-time-budget=6000", f"--screenshot={out}", f.as_uri()],
                   check=True, capture_output=True)
    print(out)

import base64
logo="data:image/png;base64,"+base64.b64encode(open("logo.png","rb").read()).decode()
CSS="""
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=DM+Sans:wght@400;500;700&display=swap');
@page{size:A4 %(o)s;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:'DM Sans',sans-serif;color:#1D2B2B;font-size:11pt;line-height:1.55;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:%(w)s;height:%(h)s;padding:18mm 18mm 0;position:relative;page-break-after:always;background:#F7F5F0;overflow:hidden}
.pg:last-child{page-break-after:auto}
.cover{background:#1E4D4E;color:#F7F5F0}
.top{display:flex;align-items:center;gap:10px;font-size:9pt;letter-spacing:.14em;text-transform:uppercase;color:#5F806A}
.cover .top{color:#C9D6CC}
.top img{width:34px;height:34px;border-radius:50%%;background:#fff}
h1{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:40pt;line-height:1.02;margin:22mm 0 6mm;color:#fff}
h1 em{color:#B9CDBE}
h2{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:24pt;line-height:1.1;margin:0 0 4mm;color:#1E4D4E}
h3{font-size:11.5pt;margin:0 0 1.5mm;color:#1E4D4E}
.eyebrow{font-size:8.5pt;letter-spacing:.16em;text-transform:uppercase;color:#5F806A;font-weight:500;margin:0 0 3mm}
.lead{font-size:13pt;color:#D7E1D9;max-width:140mm}
p{margin:0 0 3mm}
.muted{color:#4E5C5A}
.card{background:#fff;border:1px solid #E3E0D7;border-radius:5mm;padding:5mm 6mm;margin-bottom:3.5mm}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm}
.grid .card{margin:0}
.num{font-family:'Cormorant Garamond',serif;font-size:20pt;color:#5F806A;line-height:1;margin-bottom:1.5mm}
.band{background:#E4EBE3;border-radius:5mm;padding:5mm 6mm;margin-top:4mm}
.dark{background:#1E4D4E;color:#F2F5F1;border-radius:5mm;padding:5mm 6mm;margin-top:4mm}
.dark h3{color:#fff}
.foot{position:absolute;left:18mm;right:18mm;bottom:9mm;border-top:1px solid #D8D4C9;padding-top:3mm;font-size:7.5pt;color:#4E5C5A;display:flex;justify-content:space-between;gap:6mm}
.cover .foot{border-color:rgba(247,245,240,.25);color:#C9D6CC}
table{width:100%%;border-collapse:separate;border-spacing:0;background:#fff;border:1px solid #D8D4C9;border-radius:4mm;overflow:hidden;font-size:9pt}
th{background:#1E4D4E;color:#fff;font-weight:500;text-align:left;padding:2.5mm 3mm;vertical-align:top}
th small{display:block;color:#C9D6CC;font-weight:400;font-size:7.5pt;margin-top:1mm}
td{border-top:1px solid #E3E0D7;border-left:1px solid #E3E0D7;padding:2.5mm 3mm;vertical-align:top}
td:first-child{border-left:0}
.ex td{color:#4E5C5A;font-style:italic;background:#F7F5F0}
ul{margin:0;padding-left:5mm}li{margin-bottom:1.5mm}
"""
FOOT='<div class="foot"><span>EssencialMente · Hérica Melo · Psicóloga · OPP 029584 · CRP 21/00803 · essencialmentepsi.com</span><span>Material educativo. Não substitui o acompanhamento psicológico.</span></div>'
def top(t): return f'<div class="top"><img src="{logo}"><span>EssencialMente · {t}</span></div>'
def doc(pages,orient="portrait"):
    w,h=("210mm","297mm") if orient=="portrait" else ("297mm","210mm")
    return f'<!doctype html><html lang="pt"><head><meta charset="utf-8"><style>{CSS%{"o":orient,"w":w,"h":h}}</style></head><body>'+"".join(pages)+'</body></html>'

# 1 Registo de pensamentos (landscape)
rows="".join('<tr style="height:23mm">'+'<td></td>'*6+'</tr>' for _ in range(4))
reg=[
f'''<div class="pg cover">{top("Material gratuito")}<h1 style="margin-top:16mm">Registo de <em>pensamentos</em></h1>
<p class="lead">Uma ferramenta da Terapia Cognitivo-Comportamental para perceber o que pensa, o que sente e o que faz quando algo a/o incomoda.</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-top:12mm">
<div><p class="num" style="color:#B9CDBE">01</p><h3 style="color:#fff">Repare na situação</h3><p style="color:#D7E1D9">Quando sentir uma emoção forte, anote onde estava e o que aconteceu. Só os factos.</p></div>
<div><p class="num" style="color:#B9CDBE">02</p><h3 style="color:#fff">Apanhe o pensamento</h3><p style="color:#D7E1D9">Pergunte-se: "O que me passou pela cabeça naquele momento?" Escreva a frase tal como surgiu.</p></div>
<div><p class="num" style="color:#B9CDBE">03</p><h3 style="color:#fff">Olhe de outro ângulo</h3><p style="color:#D7E1D9">Que provas tenho a favor e contra? O que diria a um amigo nesta situação? Há outra forma de ver?</p></div>
</div>
<p style="color:#C9D6CC;margin-top:10mm;font-size:10pt">Dê uma nota de 0 a 100 à intensidade da emoção, antes e depois. Não se trata de "pensar positivo", mas de pensar de forma mais equilibrada. Ao fim de alguns registos, costumam aparecer padrões.</p>
{FOOT}</div>''',
f'''<div class="pg">{top("Registo de pensamentos")}<h2 style="margin-top:6mm">O meu registo</h2>
<table><colgroup><col style="width:19%"><col style="width:20%"><col style="width:12%"><col style="width:16%"><col style="width:21%"><col style="width:12%"></colgroup><tr><th>Situação<small>Onde estava, o que aconteceu</small></th><th>Pensamento<small>O que me passou pela cabeça</small></th><th>Emoção<small>Qual e quanto (0–100)</small></th><th>O que fiz<small>Como reagi</small></th><th>Outro olhar<small>Uma forma mais equilibrada de ver</small></th><th>Emoção depois<small>0–100</small></th></tr>
<tr class="ex"><td>Enviei uma mensagem a uma amiga e ela não respondeu.</td><td>"Fiz alguma coisa de errado. Está chateada comigo."</td><td>Ansiedade 70</td><td>Reli a mensagem várias vezes.</td><td>"Pode estar ocupada. Já aconteceu antes e estava tudo bem."</td><td>Ansiedade 35</td></tr>
{rows}</table>
{FOOT}</div>''']
open("registo.html","w").write(doc(reg,"landscape"))

# 2 Guia para pais
tips=[("Escolha bem o momento","Conversas no carro, a cozinhar ou num passeio costumam correr melhor do que um \"temos de falar\" à mesa."),
("Ouça mais do que fala","Resista à vontade de corrigir ou aconselhar logo. Muitas vezes o que o seu filho ou filha precisa primeiro é de ser ouvido."),
("Pergunte com curiosidade","Troque \"Porque fizeste isso?\" por \"O que estava a acontecer?\" As perguntas abertas convidam a falar; as acusações fecham a porta."),
("Valide antes de explicar","\"Percebo que isso te deixou mesmo chateado\" não é concordar com tudo. É mostrar que a emoção faz sentido para quem a sente."),
("Respeite o espaço","Querer mais privacidade é normal nesta fase. Esteja disponível sem invadir: \"Se quiseres falar, estou aqui.\""),
("Fale de si","Partilhar uma dificuldade que teve na idade dele ou dela aproxima mais do que um sermão."),
("Combine regras em conjunto","Ecrãs, horários e saídas funcionam melhor quando as regras são explicadas e, sempre que possível, negociadas."),
("Cuide também de si","Pais cansados e sob pressão têm menos paciência. Pedir apoio para si também é cuidar da família.")]
cards="".join(f'<div class="card"><p class="num">{i+1:02d}</p><h3>{t}</h3><p class="muted" style="margin:0">{d}</p></div>' for i,(t,d) in enumerate(tips))
pais=[
f'''<div class="pg cover">{top("Guia para pais")}<h1>Como conversar com o seu filho <em>adolescente</em></h1>
<p class="lead">Na adolescência, as portas do quarto fecham-se mais vezes e as conversas ficam mais curtas. Isso não quer dizer que o seu filho ou filha não precise de si. Quer dizer que a forma de estar presente muda.</p>
<p class="lead" style="margin-top:6mm">Este guia reúne ideias simples, testadas em 16 anos de trabalho com adolescentes, jovens e as suas famílias.</p>
<div style="position:absolute;left:18mm;bottom:26mm;right:18mm;display:flex;gap:8mm;color:#C9D6CC;font-size:10pt"><span>8 ideias para o dia a dia</span><span>·</span><span>Sinais que merecem atenção</span><span>·</span><span>Onde pedir ajuda</span></div>
{FOOT}</div>''',
f'''<div class="pg">{top("Guia para pais")}<p class="eyebrow" style="margin-top:6mm">No dia a dia</p><h2>8 ideias para abrir a conversa</h2><div class="grid">{cards}</div>{FOOT}</div>''',
f'''<div class="pg">{top("Guia para pais")}<p class="eyebrow" style="margin-top:6mm">Quando ficar atento</p><h2>Sinais que merecem uma conversa</h2>
<p class="muted">Mudanças de humor fazem parte da adolescência. O que pede atenção é quando várias destas mudanças duram semanas e afetam o dia a dia:</p>
<div class="card"><ul>
<li>Isolamento: deixa de estar com amigos ou de fazer o que gostava.</li>
<li>Mudanças fortes no sono ou no apetite.</li>
<li>Tristeza, irritação ou choro frequentes, sem uma causa clara.</li>
<li>Queda acentuada nas notas ou recusa em ir à escola.</li>
<li>Comentários de que é um peso, de que nada vale a pena ou de que não aguenta mais.</li>
<li>Sinais de que se magoa a si próprio, ou mudanças marcadas na relação com a comida ou com o corpo.</li>
</ul></div>
<div class="band"><h3>Como começar</h3><p class="muted" style="margin:0">Diga o que observa, sem acusar: "Tenho reparado que andas mais em baixo. Estou preocupada contigo e quero ajudar." Pode não haver resposta logo. O importante é que saiba que a porta está aberta.</p></div>
<div class="dark"><h3>Onde pedir ajuda</h3><p style="color:#D7E1D9;margin:0 0 2mm">Se os sinais persistem, falar com um psicólogo ajuda a perceber o que se passa e a decidir os próximos passos. A orientação a pais é um bom começo.</p>
<p style="color:#fff;margin:0"><strong>Em perigo imediato:</strong> 112 ou SNS 24 (808 24 24 24) em Portugal · 188 (CVV) ou 192 (SAMU) no Brasil.</p></div>
<p class="muted" style="margin-top:5mm;font-size:10pt">Marcações online em <strong>marcacoes.essencialmentepsi.com</strong></p>
{FOOT}</div>''']
open("pais.html","w").write(doc(pais))

# 3 Mudar de pais
feel=[("A saudade vem em ondas","Pode aparecer num dia bom, com um cheiro, uma música ou uma data. Não quer dizer que a mudança foi um erro."),
("Há um luto pelo que ficou","Mesmo uma mudança desejada traz perdas: pessoas, lugares, rotinas, a língua de casa. A Psicologia chama-lhe luto migratório."),
("A identidade também muda","Durante um tempo, pode sentir que já não é bem \"de lá\" e ainda não é \"de cá\". Essa fase de transição é normal."),
("O cansaço é real","Documentos, casa, trabalho, escola dos filhos: a burocracia dos primeiros meses gasta muita energia.")]
care=[("Crie pequenas rotinas","Um café no mesmo sítio, uma caminhada ao domingo. A rotina dá chão quando tudo é novo."),
("Mantenha laços, sem viver só lá","Combine chamadas regulares com quem ficou, mas reserve tempo para conhecer quem está aqui."),
("Procure a sua comunidade","Grupos de compatriotas, clubes de leitura, desporto ou voluntariado ajudam a criar pertença."),
("Dê tempo a si mesma/o","Adaptar-se costuma levar meses, por vezes anos. Compare-se consigo, não com quem chegou há mais tempo."),
("Celebre o que já conseguiu","Abrir uma conta, encontrar casa, fazer uma amizade: cada passo conta."),
("Cuide do corpo","Sono, alimentação e movimento ajudam a lidar com o stress da mudança.")]
c1="".join(f'<div class="card"><h3>{t}</h3><p class="muted" style="margin:0">{d}</p></div>' for t,d in feel)
c2="".join(f'<div class="card"><p class="num">{i+1:02d}</p><h3>{t}</h3><p class="muted" style="margin:0">{d}</p></div>' for i,(t,d) in enumerate(care))
mud=[
f'''<div class="pg cover">{top("Guia")}<h1>Mudar de país: <em>os primeiros meses</em></h1>
<p class="lead">Mudar de país é um recomeço com muitas camadas: a casa, o trabalho, a língua e também quem somos.</p>
<p class="lead" style="margin-top:6mm">Escrevi este guia como psicóloga e como quem também mudou do Brasil para Portugal. Não há uma forma certa de viver esta fase, mas há coisas que ajudam.</p>
<p style="color:#B9CDBE;margin-top:8mm;font-family:'Cormorant Garamond',serif;font-size:18pt;font-style:italic">— Hérica Melo</p>
{FOOT}</div>''',
f'''<div class="pg">{top("Mudar de país")}<p class="eyebrow" style="margin-top:6mm">O que é comum sentir</p><h2>Não é só consigo</h2>{c1}
<div class="band"><p class="muted" style="margin:0">Estas reações não são sinal de fraqueza nem de que escolheu mal. Fazem parte de uma das maiores mudanças que uma pessoa pode viver.</p></div>{FOOT}</div>''',
f'''<div class="pg">{top("Mudar de país")}<p class="eyebrow" style="margin-top:6mm">O que ajuda</p><h2>6 cuidados para esta fase</h2><div class="grid">{c2}</div>
<div class="dark"><h3>Quando pedir ajuda</h3><p style="color:#D7E1D9;margin:0 0 2mm">Se a tristeza, a ansiedade ou o isolamento duram semanas e começam a pesar no dia a dia, falar com uma psicóloga pode ajudar. As consultas online funcionam onde estiver.</p>
<p style="color:#fff;margin:0"><strong>Em perigo imediato:</strong> 112 ou SNS 24 (808 24 24 24) em Portugal · 188 (CVV) ou 192 (SAMU) no Brasil.</p></div>
<p class="muted" style="margin-top:5mm;font-size:10pt">Marcações online em <strong>marcacoes.essencialmentepsi.com</strong></p>{FOOT}</div>''']
open("mudar.html","w").write(doc(mud))

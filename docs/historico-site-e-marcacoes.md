# Histórico — site essencialmentepsi.com e app de marcações (15–17 dez. 2026)

Resumo do trabalho feito com o Claude sobre o site principal (WordPress) e a app de marcações deste repositório.

---

## 1. Posicionamento definido

**Diretora técnica:** Hérica Melo — psicóloga há 18 anos (16 anos como psicóloga escolar na UFPI / Colégio Técnico de Teresina), doutoramento em Psicologia em Portugal (consumo conspícuo e sustentável), mestrado em Desenvolvimento e Meio Ambiente, especialização avançada em TCC, especialização em Neuropsicologia em curso. OPP n.º 029584 · CRP 21/00803. Coordena o clube de leitura **Livros e Conexões** (só este aparece no site).

**Quatro nichos clínicos:**
1. Adolescentes e famílias (inclui orientação a pais)
2. Carreira e escolhas de vida (orientação vocacional e de carreira)
3. Mudanças, perdas e recomeços (imigração, luto, separações, maternidade)
4. Ansiedade, autoestima e relações (inclui terapia de casal)

**Assinaturas (não são nichos de atendimento):**
- Psicologia e literatura → clube Livros e Conexões (aberto, não terapêutico) + grupos terapêuticos "Leituras que cuidam" (fechados, 6–10 pessoas, 6–8 encontros, entrevista prévia, acordo de sigilo). Inscrições "em breve".
- Comportamento de consumo → secção "Psicologia, consumo e vida contemporânea" com palestras/workshops para escolas, universidades e empresas.

**Preços** (euros baseados na Saúde da Mente; reais = euros × 6):

| Serviço | Portugal | Brasil |
|---|---|---|
| Primeira consulta / Psicoterapia individual (50 min) | 50 € | R$ 300 |
| Pacote 4 sessões | 45 €/sessão | R$ 270/sessão |
| Pacote 8 sessões | 42,50 €/sessão | R$ 255/sessão |
| Orientação de carreira (pacote de 4 sessões) | 45 €/sessão | R$ 270/sessão |
| Orientação a pais de adolescentes | 50 € | R$ 300 |
| Psicoterapia de casal (60 min) | 65 € | R$ 390 |
| Consulta SOS (50 min, no próprio dia, via WhatsApp) | 60 € | R$ 360 |

**Pagamento:** MB Way ou transferência bancária (Portugal); Pix (Brasil). Não há pagamento online.

**Contactos:** WhatsApp Portugal +351 918 398 277 (principal) · WhatsApp Brasil +55 86 99432-4278 · contato@essencialmentepsi.com · Instagram @essencialmente.psi.

---

## 2. Site principal (WordPress — não está neste repositório)

- Tema Kava + Elementor (grátis). As páginas novas **não** usam Elementor: cada uma é um bloco "HTML personalizado" (Gutenberg) com template `elementor_canvas` (sem cabeçalho/rodapé do tema). O cabeçalho, rodapé, CSS e JS vivem dentro do próprio HTML da página.
- Todas as classes CSS têm prefixo `em-` (ex.: `em-btn`, `em-card`, `em-row`, `em-wrap`) dentro de `.em-site`, porque o tema tem classes Bootstrap (`.row`, `.btn`, `.card`) que entravam em conflito.
- A ModSecurity do alojamento bloqueia uploads `.webp` pela REST API (erro 406). Usar JPEG/PNG.

**Páginas publicadas:**

| ID | Página | Endereço |
|---|---|---|
| 2615 | Início (página inicial) | `/` (slug `inicio`) |
| 2629 | Psicologia para adolescentes e famílias | `/psicologia-adolescentes-online/` |
| 2630 | Orientação vocacional e de carreira | `/orientacao-de-carreira-online/` |
| 2631 | Mudanças, perdas e recomeços | `/mudancas-perdas-e-recomecos/` |
| 2632 | Ansiedade, autoestima e relações | `/ansiedade-autoestima-e-relacoes/` |

A antiga "Home Nova" (ID 2416) passou a rascunho (pode ser reposta).

**Secções da página inicial:** cabeçalho fixo com logótipo · herói com foto da Hérica (`/wp-content/uploads/2026/12/herica-melo-psicologa-hd.jpg`, média 2697, 1000×1295; substituiu a de 600×777 em 17/12) · faixa de credenciais (18 anos, 16 anos com adolescentes, doutoramento, TCC) · faixa de temas a deslizar · "Reconhece-se nisto?" · Áreas de acompanhamento (4 cartões com "Saber mais" para as páginas dos nichos) · Serviços e pacotes · Consulta SOS · Grupos e leitura · Psicologia e consumo (palestras) · Direção técnica · Como funciona · Rodapé (contactos, OPP/CRP, Livro de Reclamações, números de emergência).

**Páginas de nicho:** herói, temas/sinais, "Como trabalhamos" (4 passos), formato e valores, perguntas frequentes (`<details>`), apresentação da Hérica, links para as outras áreas.

**Movimento** (bloco `<!--em-motion--> … <!--/em-motion-->` no fim de cada página): entrada do herói, aparecimento das secções com IntersectionObserver, forma orgânica animada atrás da foto, contadores 18/16, faixa de temas em loop, cabeçalho fixo translúcido ao descer, hover em cartões/botões. Tudo desligado com `prefers-reduced-motion`.

**Instagram e números (17/12):** o ícone do Instagram no cabeçalho foi retirado a pedido; ficou o link "@essencialmente.psi" na apresentação e no rodapé. Bloco `<!--em-ig--> … <!--/em-ig-->` no início de cada página com `format-detection: telephone=no` e CSS que anula os links automáticos do telemóvel (`a[x-apple-data-detectors]`), para o CRP 21/00803 e a OPP aparecerem só como texto. `.em-site{overflow-x:clip}` evita deslocamento lateral no telemóvel.

**Botão SOS no cabeçalho (17/12):** pílula âmbar `#E3A63B` com texto escuro e ponto a pulsar (cor escolhida para não copiar o coral da Saúde da Mente), ao lado de "Marcar consulta", em todas as páginas (bloco `<!--em-sos--> … <!--/em-sos-->`). Leva à secção `#sos` da página inicial. No telemóvel os botões encurtam para "SOS" e "Marcar".

**Menu (17/12):** abaixo de 1100 px de largura, a navegação do cabeçalho é substituída por um botão "Menu" (só ícone no telemóvel) que abre um painel com os mesmos links (gerado por JS a partir de `.em-nav`).

**Preços (17/12):** a pedido, o site deixou de mostrar preços (serviços, pacotes, SOS, páginas de nicho). Os valores aparecem **só na app de marcações**; no site há botões "Ver valores e horários" para marcacoes.essencialmentepsi.com.

**Consulta SOS e WhatsApp marcáveis (17/12):** no site, a secção SOS tem agora "Marcar consulta SOS" → `marcacoes.essencialmentepsi.com/?servico=sos` (já não há botões de ligar/WhatsApp nessa secção). Nos serviços entrou "Aconselhamento via WhatsApp" → `?servico=whatsapp`. Na app, ambos são serviços fixos no código (SOS 60 € · R$ 360; WhatsApp 30 € · R$ 180, 50 min, por mensagem ou áudio) que usam a mesma agenda; o `tipo` gravado é "Consulta SOS" ou "Aconselhamento via WhatsApp". O link `?servico=` (sos, whatsapp, primeira) abre a marcação já no passo 2.

**Outras alterações no WordPress:**
- Página inicial corrigida (dava 404 porque "página estática" não tinha página escolhida).
- 1.746 comentários de spam movidos para o lixo; comentários e pingbacks desligados em todo o site.
- Plugins ativos: Elementor, Essential Addons, Header Footer Builder, Smash Balloon Instagram, Templately, UAE, Ultimate Post Kit, UpdraftPlus, Widgets Google Avaliações, WPForms Lite, Yoast Duplicate Post. **Não há plugin de SEO.**

**E-mail:** contato@essencialmentepsi.com é Titan Email (via HostGator). DNS na HostGator Brasil (ns706/ns707.hostgator.com.br). SPF do Titan já existia; DKIM (`titan1._domainkey`) foi criado em 17/12 pelo assistente do Titan.

---

## 3. App de marcações (este repositório)

**Commits de 17/12/2026 (ramo `main`):**
1. `78b518a` — visual igual ao site (cores, letras, logótipo, rodapé, textos com "você").
2. `c40c8c9` — marcação por passos, inspirada em marcacoes.saudedamente.pt:
   1. **Serviço** — cartões com preço €/R$ e duração; "Primeira consulta" (fixa) + tipos de `tiposConsulta`; informação dos pacotes; cartão "Consulta SOS" que abre o WhatsApp.
   2. **Dia e hora** — calendário mensal com dias com vagas destacados (abre no primeiro dia livre); horas agrupadas por psicóloga; na primeira consulta só aparecem horas (psicóloga atribuída pela equipa, só psicólogas com `atendePrimeiraConsulta`); pedido de contacto para a lista de espera.
   3. **Os seus dados** — resumo (serviço, psicóloga, data/hora, valor) + nome, telemóvel, e-mail e autorização de tratamento de dados (não é gravada).
   4. **Confirmação** — próximos passos e formas de pagamento.
- Os preços mostrados vêm do objeto `PRECOS` em `index.html`, por correspondência com o **nome** do tipo de consulta (casal, carreira/vocacional, pais/parental, adolesc, grupo; o resto = psicoterapia individual). Tipos novos com outros nomes precisam de entrada nova em `PRECOS`.
- `sw.js`: cache passou para `essencialmente-shell-v2`.
- `admin.html` não foi alterado.

---

**Fusos horários (17/12):**
- Cada psicóloga tem um fuso (campo `fuso` em `psicologos/{id}`, ex.: `America/Sao_Paulo`; sem campo = `Europe/Lisbon`). Define-se no admin, separador Psicólogos → tocar no nome → "Fuso horário da agenda". A grelha da Agenda mostra "hora de Lisboa/Brasília" por baixo de cada nome.
- `disponibilidade` e `consultas` continuam a gravar `data`/`hora` **no fuso da psicóloga** (nada mudou na gravação nem nos IDs dos horários).
- A página pública converte cada horário para o fuso do cliente (detetado pelo navegador, com seletor "Horários mostrados na hora de:" guardado em `localStorage` `em-fuso`). Funciona para qualquer país. Os horários já passados são escondidos pelo instante real, não pelo relógio local. Na "Primeira consulta", horários iguais de psicólogas em fusos diferentes contam como um só.
- Resumo e confirmação mostram a hora do cliente e, se for diferente, a hora da psicóloga. Clientes com fuso do Brasil veem primeiro o preço em R$.
- E-mails (`functions/index.js`, `notificarNovaConsulta`): "08/01/2027 às 15:00 (hora de Lisboa) · 12:00 em Brasília". **Só entra em vigor depois de publicar as functions** (ver `functions/`).
- Mudar o fuso de uma psicóloga não altera horários já abertos nem consultas marcadas (o admin avisa antes de gravar).
- `sw.js`: cache `essencialmente-shell-v5`.

**Português de Portugal / do Brasil (17/12):**
- A app escolhe a variante pelo fuso do cliente (Brasil → PT-BR; Portugal, Açores, Madeira → PT-PT). Noutros países decide pela língua do navegador (`pt-BR` → Brasil; tudo o resto → Portugal). Ao trocar o fuso no seletor, a variante acompanha.
- Muda: telemóvel/celular, contacto/contato, marcação/agendamento, equipa/equipe, "contacta-a/o"/"entra em contato com você", "consigo"/"com você", exemplo do número (+351 / +55), `lang` da página e o passo 3 ("Os seus dados"/"Seus dados").
- Clientes PT-BR veem o preço em R$ primeiro e os botões de WhatsApp vão para o número do Brasil (+55 86 99432-4278); os restantes para o de Portugal (+351 918 398 277).
- O que é gravado no Firestore não muda. Os textos estão em `tx("PT", "BR")` em `index.html`.

## 4. Pendentes

- [ ] Abrir horários na agenda (admin.html) — hoje não há vagas, por isso o calendário aparece vazio.
- [ ] Criar tipos de consulta com os nomes do site: Psicoterapia individual, Orientação de carreira, Orientação a pais de adolescentes, Psicoterapia de casal (hoje só existe "Acompanhamento").
- [x] Encaminhamento ativo (18/12): **geral@essencialmentepsi.com → essencialmente.p@gmail.com**, com cópia mantida na caixa do Titan. O DKIM (`titan1._domainkey`) foi reconhecido pelo Titan e o nome de exibição de geral@ é "EssencialMente Psicologia". Para mudar: Titan → ⚙ → Preferências → Encaminhamento.
- [ ] Registo da EssencialMente na ERS (depois, acrescentar o n.º no rodapé do site).
- [ ] SEO: instalar Yoast SEO (descrições por página) e registar o site no Google Search Console.
- [ ] Definir no admin o fuso de cada psicóloga (Psicólogos → nome → "Fuso horário da agenda").
- [x] Publicar `notificarNovaConsulta` com o fuso nos e-mails (22/12). As functions só se publicam com a conta Google pessoal do Orlando (proprietária do projeto Firebase); as contas essencialmente.p e hericamelopsi não têm permissão. No Cloud Shell: `npx firebase-tools deploy --only functions:NOME --project essencialmente-psicologia`.
- [ ] Possíveis evoluções da app: escolha de pacote na marcação, NIF para faturação, pagamento online — exigem campos novos no Firestore e atualização das regras de segurança e do admin.

**E-mail de contacto (17/12):** o endereço público passou a ser **geral@essencialmentepsi.com** em todo o site (5 páginas) e no rodapé da app de marcações, em vez de contato@essencialmentepsi.com.

**Google (17/12):**
- Perfil da Empresa "EssencialMente Psicologia | Dra. Hérica Melo" (conta essencialmente.p@gmail.com, verificado): nova descrição sem hipnoterapia, site submetido de novo (https://essencialmentepsi.com/), link de marcação para marcacoes.essencialmentepsi.com, telefone adicional +351 918 398 277. Faltam a foto e o logótipo, que têm de ser carregados à mão. O horário (seg–sex, 8h–18h) está no fuso do Brasil.
- Google Search Console: propriedade de domínio `essencialmentepsi.com` validada por registo TXT no DNS da HostGator (`google-site-verification=…`; **não apagar** esse registo). Mapa do site `https://essencialmentepsi.com/wp-sitemap.xml` enviado. Pedida a indexação da página inicial (estava marcada como 404 desde 14/12) e das 4 páginas dos nichos.

**Pacotes (17/12):** retirada da página de marcações a faixa "Pacotes de psicoterapia individual" (4/8 sessões com valor por sessão mais baixo), por precaução com o art. 20 d) do Código de Ética do CFP (preço como propaganda). Os pacotes passam a ser combinados na primeira consulta. Os valores de cada serviço continuam visíveis, de forma neutra.

**SEO no WordPress (17/12):** criado o mu-plugin `wp-content/mu-plugins/em-seo.php` (cópia em `docs/wordpress/em-seo.php`). Dá a cada uma das 5 páginas um título e uma descrição próprios, mais as etiquetas Open Graph com a foto HD. Para mudar os textos, edita-se o mapa em `em_seo_dados()` (pelo Gestor de Ficheiros do cPanel).

**"Programa" em vez de "Pacote" (17/12):** na app ("Orientação de carreira") e no site (página inicial e página de carreira), "Pacote de 4 sessões" passou a "Programa de 4 sessões". A frase "Valores, pacotes de sessões e horários…" passou a "Valores e horários disponíveis na página de marcações."

**Agenda (17/12):** horário da Hérica (hora de Portugal): terça a sexta às 10:00, 16:00, 17:00 e 18:00; sábado às 10:00 e 11:00. São inícios de hora em hora, porque as consultas têm 50 min. Abertos os horários de 18/12 a 30/12, exceto 24 e 25/12. Fechadas as meias-horas e as 19:00 que estavam livres em 17, 18 e 22/12.

**Novos valores (17/12):** primeira consulta, psicoterapia individual, acompanhamento, adolescentes e orientação a pais: 45 € · R$ 280. Psicoterapia de casal (60 min): 60 € · R$ 360. Orientação de carreira: 35 € · R$ 210 por sessão. Consulta SOS (50 min, no próprio dia, por videochamada): 55 € · R$ 330. Aconselhamento via WhatsApp: 25 € · R$ 150. Novo serviço "Psicoterapia breve / Triagem" (30 min): 30 € · R$ 180 (entrada no `PRECOS` por /breve|triagem/; o tipo foi criado no painel).
Pacotes (não aparecem na página pública; são combinados na primeira consulta): 4 sessões a 35 € · R$ 210 por sessão; 8 sessões a 32,50 € · R$ 200 por sessão.

**Correção (17/12):** a Consulta SOS **não** é por WhatsApp. É uma consulta por videochamada, marcada na página de marcações, e os textos voltaram a dizer isso (app e site).

**Tipos de consulta (17/12):** removido o tipo "Acompanhamento", porque é o mesmo que "Psicoterapia individual". Ficam: Psicoterapia individual, Orientação de carreira, Orientação a pais de adolescentes, Psicoterapia de casal, Psicoterapia breve / Triagem (mais os fixos no código: Primeira consulta, Aconselhamento via WhatsApp, Consulta SOS).

**Primeira consulta = Triagem (17/12):** a "Primeira consulta" passou a ser a triagem: 30 min, 30 € · R$ 180, com o título "Primeira consulta / Triagem". O nome gravado no Firestore continua a ser "Primeira consulta" (campo `nome`; o título visível é o campo `titulo`), para não estragar o separador Triagem, a lista de espera e as consultas. Removido o tipo separado "Psicoterapia breve / Triagem".

**Três áreas em vez de quatro nichos (17/12):** a secção "Áreas" da página inicial tem agora 3 eixos, cada um com uma linha "Na adolescência", e por baixo uma faixa em destaque "Adolescentes e famílias · 16 anos de experiência":
- 01 Mudanças e recomeços: página 2631, `/mudancas-perdas-e-recomecos/` (o endereço manteve-se). Inclui a mudança de carreira, com ligação à página de orientação de carreira.
- 02 Relacionamentos: página nova 2716, `/relacionamentos/` (casal, família, amizades, limites; formato individual, casal, orientação a pais).
- 03 Ansiedade e emoções: página 2632, `/ansiedade-autoestima-e-relacoes/` (o endereço manteve-se; o casal passou para Relacionamentos).
As páginas de Adolescentes (2629) e de Carreira (2630) mantêm-se: a de adolescentes aparece "em todas as áreas"; a de carreira fica dentro de Mudanças. Todas as páginas das áreas têm o bloco "Na adolescência" e os novos cartões "Outras áreas". O mu-plugin de SEO ganhou a página 2716 e novos títulos para 2631 e 2632. A indexação de `/relacionamentos/` foi pedida no Search Console.

**Cabeçalho (17/12):** o menu completo só aparece a partir de 1381 px. Abaixo disso aparece o botão Menu (antes era a partir de 1100 px), porque com os botões SOS e Menu o cabeçalho partia em duas linhas nos portáteis (bloco `<!--em-sos-->`, em todas as 6 páginas).

**Assinatura e cabeçalho (17/12):** no rodapé das 6 páginas entrou a assinatura "Psicologia que acolhe, ciência que orienta." (em itálico, acima da linha "Psicologia · Comportamento · Vida…"). No cabeçalho, as etiquetas curtas ("SOS", "Marcar", Menu só com o ícone) passam a aparecer até 900 px, em vez de 480 px. Antes, entre 481 e cerca de 900 px (tablets), "Consulta SOS" partia em duas linhas e o botão Menu ficava cortado. Confirmado a 390, 544, 768 e 1000 px. A estratégia de Instagram está no Claude Doc "Estratégia de Instagram — EssencialMente e Hérica Melo".

**TCC e Mapa do Bem-Estar (18/12):** no cartão "TCC" da faixa de números da página inicial, o texto "Especialização avançada" passou a "Terapia Cognitivo-Comportamental". Nas 6 páginas, "especialização avançada em Terapia Cognitivo-Comportamental" passou a "especialização em Terapia Cognitivo-Comportamental". Página nova **/mapa-do-bem-estar/** (ID 2743, template elementor_canvas): 6 perguntas de reflexão (sono e energia, emoções, relações, mudanças, cuidado consigo, sentido), escala de 1 a 5 relativa às últimas duas semanas, resultado em gráfico de radar com uma frase por área (1–2 / 3 / 4–5), links para a página da área quando a resposta é 1–2, e aviso SOS com 112 / SNS 24 / 188 CVV / 192 SAMU quando Emoções = 1. Tudo corre no navegador, sem guardar nem enviar respostas. Na página inicial há um cartão `<section id="mapa">` antes de `#areas`. Em todas as páginas, a nav tem um link `.em-only-menu` (escondido na nav de ecrã largo e visível no menu). O bloco em-sos tem as regras `.em-nav .em-only-menu{display:none}` e `#em-mapa{scroll-margin-top:110px}`. Não é um instrumento validado: serve só para reflexão, não para diagnóstico.

**Formação (18/12):** na secção #sobre da página inicial entrou uma lista "Formação": Doutoramento em Psicologia (Portugal); Mestrado em Desenvolvimento e Meio Ambiente; Especialização em TCC; Especialização em Saúde Mental: Prevenção, Promoção e Recuperação; Especialização em Educação Profissional integrada à Educação Básica (EJA); Especialização em Neuropsicologia (em formação). O texto do #sobre passou a "especialização em TCC e em Saúde Mental". No bloco "Com quem vai falar" das páginas de área e de Adolescentes, o texto passou a "…com especialização em TCC e em Saúde Mental". Na página de Carreira acrescenta-se "e em Educação Profissional de Jovens e Adultos". Usa-se "especialização em", não "especialista em", porque no Brasil o título de especialista é conferido pelo CFP.

**Além da consulta (18/12):** na página inicial, as secções #grupos e #consumo deram lugar a uma só secção `<section id="alem">`, intitulada "Além da consulta". Tem três partes:
- Materiais gratuitos (`#materiais`), com 3 PDFs: Registo de pensamentos, Guia para pais de adolescentes e Mudar de país. São os media 2759–2761, em /wp-content/uploads/2026/12/, e as fontes estão em docs/materiais/build.py.
- Os cartões Mapa do Bem-Estar e Clube Livros e Conexões. O clube mantém `id="grupos"`.
- Os cartões Palestras (mantém `id="consumo"`) e Grupos "Leituras que cuidam", estes com a indicação "em breve".

Na nav de todas as páginas, "Grupos e leitura" e "Palestras" passaram a uma só entrada, "Além da consulta" (`#alem`).

**Perfis externos (18/12):**
- **Google Business:** nova descrição (fala em "especialização", não em "especialista"; diz que a SOS é por videochamada). Ficou pendente de revisão da Google. O telefone principal (Brasil) e o horário não foram alterados, para não arriscar uma nova verificação do perfil.
- **MundoPsicólogos:** nova descrição, sem "hipnoterapeuta" (guardada pela Hérica). Foi criado um logótipo horizontal para ela carregar; a "Sede em Teresina" ficou por rever.
- **AcheClínicas:** o perfil tinha sido criado pelo site; a Hérica pediu para o reivindicar e está à espera de aprovação.
- **Facebook:** nova bio ("Clínica 100% online para Portugal e Brasil · Psicologia que acolhe, ciência que orienta."), links para o site e para as marcações, email geral@ e Teresina retirada da localização. A capa nova (1640×624) foi feita, mas a Hérica ainda tem de a carregar; a atual diz "Hipnose Clínica".
- **Doctoralia:** novo "Sobre mim". Criado o consultório online "EssencialMente – Psicologia Online", com o site das marcações, os telefones BR e PT, fuso de Brasília e 7 serviços sem preço. O consultório de Teresina foi apagado pela Hérica.
- **Email:** geral@ (Titan) encaminha para essencialmente.p@gmail.com, com cópia guardada no Titan. A assinatura de email está num artefacto "Assinatura de email · EssencialMente" e usa o logótipo de marcacoes.essencialmentepsi.com/logo.png.

## 18/12/2026 — Grupo "Ler para cuidar"

- Nova página WordPress **/ler-para-cuidar/** (ID 2776, template `elementor_canvas`, mesma estrutura da página do Mapa): ciclo de leitura e reflexão para mulheres, 4 sábados às 13h00 de Lisboa / 10h00 de Brasília (23 e 30 de janeiro, 13 e 20 de fevereiro), livros em votação (*Aurora*, *Sintomas*, *Vertigem*), lista de espera por WhatsApp ou email, aviso de que não substitui psicoterapia e números de crise. Sem preço (CFP).
- Na página inicial, em "Além da consulta", o cartão tracejado "Grupos 'Leituras que cuidam' · Em breve" foi substituído pelo cartão "Ler para cuidar" (fundo branco, borda sálvia) com link para a página.
- A lista de espera não usa a coleção `listaEspera` da app (fixa em "Primeira consulta").
- Stories da sondagem em `docs/materiais/stories/`.
- Capas dos três livros na página Ler para cuidar (media 2781 Aurora, 2782 Sintomas, 2783 Vertigem), com a editora indicada (HarperCollins Brasil / Sextante). Retirado o "certificado de participação". Story 2 refeito com as capas.
- Check-up emocional: na página inicial, link no topo ("Não sabe por onde começar? Faça o check-up emocional (2 min) →") e cartão #mapa renomeado ("Check-up emocional · 2 minutos · gratuito", botão "Fazer o check-up emocional"). Na página do Mapa, eyebrow "Check-up emocional" e, no resultado, link para o grupo Ler para cuidar. O nome "Mapa do Bem-Estar" mantém-se no título da página e no menu.

## 18/12/2026 — Página "Conteúdos" (blog)

- Página WordPress **/conteudos/** (ID 2787, `elementor_canvas`). Lista os artigos (posts) do WordPress via REST (`/wp-json/wp/v2/posts?per_page=100&_embed=wp:term,wp:featuredmedia`) em cartões com imagem destacada, categoria, data e tempo de leitura; filtro por categoria; o artigo abre na própria página em `/conteudos/?artigo=<slug>` com o estilo do site, nota "Texto informativo. Não substitui o acompanhamento psicológico." e chamada para consulta/check-up.
- Categorias: Emoções (id 17, era "Ansiedade"), Relações (24), Adolescência e família (25), Mudar de país (26), Leituras (27). Os 3 artigos de 2023 sobre ansiedade estão em Emoções.
- ATENÇÃO: o WordPress converte `&&` e `&` dentro de `<script>` no conteúdo das páginas em `&#038;`, o que parte o JS. No script desta página não há `&` (usa `?.`, ternários e `String.fromCharCode(38)`).
- Link "Conteúdos" (`em-only-menu`, só no menu) adicionado a todas as páginas, a seguir ao "Mapa do Bem-Estar".
- Os URLs antigos dos posts (`/2023/12/..`) continuam a abrir com o tema Kava antigo.
- Conteúdos: textos novos em Relações (comparar-se-com-os-outros, baseado na tese), Adolescência e família, Mudar de país e Leituras (cinco-livros-cinco-perguntas, a partir das resenhas do Skoob https://skoob.com.br/profile/2815388-hericamelo). Os 3 textos de 2023 sobre ansiedade foram reescritos.
- Rodapé de todas as páginas: "Siga-nos" com ícones redondos (Instagram, Facebook, LinkedIn, ResearchGate, WhatsApp) em `.em-social`.
- Página inicial: nova secção `#investigacao` "Investigação e publicações" a seguir a `#sobre` (19 publicações, 5 em destaque, botão para https://www.researchgate.net/profile/Herica-Melo).
- Menu reorganizado em todas as páginas. Computador (>1380px): Sobre · Áreas · Serviços · Grupo de leitura · Conteúdos · Contacto. Só no menu (`em-only-menu`): Investigação, Consulta SOS, Check-up emocional, Materiais gratuitos, Palestras. Ordem no menu: Sobre, Investigação, Áreas, Serviços, Consulta SOS, Check-up emocional, Grupo de leitura, Conteúdos, Materiais gratuitos, Palestras, Contacto.
- **Yoast SEO instalado (v29.1)**. Títulos, descrições e Open Graph por página nos campos `_yoast_wpseo_*` (graváveis por REST em `meta`). Ler para cuidar usa a imagem `og-ler-para-cuidar.jpg` (media 2835); Conteúdos e Mapa usam `og-essencialmente.jpg` (2836); as 6 páginas do mu-plugin usam a foto HD (2697) e os mesmos títulos/descrições do mu-plugin.
- ATENÇÃO: o mu-plugin `em-seo.php` continua ativo e imprime as suas próprias etiquetas antes das do Yoast nas páginas 2615, 2629–2632 e 2716 (duplicadas, mas com o mesmo conteúdo). Para limpar, apagar `wp-content/mu-plugins/em-seo.php` no Gestor de Ficheiros do cPanel; o Yoast já tem os mesmos dados.
- Mapa do site do Yoast: https://essencialmentepsi.com/sitemap_index.xml (por submeter no Search Console).
- Ler para cuidar em parceria com a mediadora de leitura Lívia Teixeira (co-coordenadora, com a Hérica, do clube Livros e Conexões). Valor único: 40 € / R$ 240, sem descontos. Página atualizada com "Quem conduz" e o "Encontro aberto de apresentação" gratuito (sábado 09/01, 13h Lisboa · 10h Brasília, inscrição por WhatsApp). Stories 1 e 3 atualizados.

## 19/12/2026 — Identidade do Instagram pessoal (@hericamelopsi)

- Paleta própria "terracota e areia": terracota `#B5654A` (escuro `#9E5440`), areia `#F6EEE3` / `#F0E0D2`, texto `#3B2A23`, verde-oliva `#7A7D4F` como ponte com a clínica. Mesmas letras do site (Cormorant Garamond + DM Sans). Posts em colaboração continuam com as cores da EssencialMente.
- Destaques: clínica no estilo "só a palavra" (cores da marca); pessoal com formas orgânicas em terracota. Carrossel do artigo da Escala de Consumo Conspícuo (RPICS, DOI 10.31211/rpics.2027.13.1.438) em `mat/artigo`.

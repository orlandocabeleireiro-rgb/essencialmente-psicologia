# EssencialMente — contexto do projeto

Este repositório é a app de marcações **marcacoes.essencialmentepsi.com** (GitHub Pages + Firebase).
O site principal **essencialmentepsi.com** é um WordPress à parte (alojado na HostGator Brasil) e não está neste repositório.

Histórico detalhado das alterações de dezembro de 2026: [`docs/historico-site-e-marcacoes.md`](docs/historico-site-e-marcacoes.md). Lê-o antes de mexer no visual, nos textos ou no fluxo de marcação.

## Regras rápidas

- Idioma: português, com tratamento neutro/formal ("você", "a sua consulta"), adequado a Portugal e ao Brasil. Não usar "tu".
- Identidade visual (igual no site e na app):
  - Cores: verde-petróleo `#1E4D4E` (escuro `#163B3C`), sálvia `#5F806A`, sálvia clara `#E4EBE3`, creme `#F7F5F0`, texto `#1D2B2B`, texto secundário `#4E5C5A`, linhas `#D8D4C9` / `#E3E0D7`.
  - Letras: títulos em **Cormorant Garamond**, texto em **DM Sans** (Google Fonts).
  - Botões em forma de pílula (`border-radius:999px`), cartões com `border-radius:20px`.
  - Logótipo original (árvore em círculo + "EssencialMente · Psicologia Online"):
    `https://essencialmentepsi.com/wp-content/uploads/2023/11/Copia-de-Copia-de-Copy-of-Vermelho-Livro-Explosao-de-Cor-Divertida-Logotipo-Para-Educacao-2-e1790966569403.png`
- Os preços aparecem só na app de marcações (`PRECOS` em `index.html`), não no site WordPress.
- Respeitar `prefers-reduced-motion` em todas as animações.
- Não alterar a forma como `index.html` grava as consultas (ver "Modelo de dados"): as regras do Firestore não estão neste repositório e podem rejeitar campos novos.
- Sempre que houver alteração nas regras do Firestore, partilhar o conteúdo completo num bloco de código para copiar e colar.

## Modelo de dados (Firestore)

- `psicologos/{id}` — `nome`, `atendePrimeiraConsulta` (bool), opcionais `titulo`/`especialidade`, `permissoes`.
- `disponibilidade/{psicologoId}_{AAAA-MM-DD}_{HH:MM}` — `psicologoId`, `psicologoNome`, `data`, `hora`, `reservado` (bool), `consultaId`.
- `tiposConsulta/{id}` — só `nome` e `criadoEm`. "Primeira consulta" é fixa no código.
- `consultas/{id}` — `clienteNome`, `psicologoId`, `psicologoNome`, `tipo`, `data`, `hora`, `estado:"confirmada"`, `visualizada:false`, `notaInterna:""`, `criadoEm`.
  - Subdocumento `consultas/{id}/privado/dados` — `clienteEmail`, `clienteTelefone`.
  - Criação numa transação que também marca o horário como `reservado:true` (evita duas marcações na mesma hora).
- `listaEspera/{id}` — `clienteNome`, `clienteEmail`, `clienteTelefone`, `tipo:"Primeira consulta"`, `notas`, `visualizado:false`, `criadoEm`.
- App Check com reCAPTCHA Enterprise ativo.

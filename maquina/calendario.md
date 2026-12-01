# Calendário de dezembro/2026 — Descifre

Meta: **1 documentário a cada 2 dias** (série "E se fosse a sua cabeça?") + **2 Shorts por dia** (7h–11h30 e 17h–20h30).
Tudo sobe como rascunho privado; o Amiraldo aprova e agenda no painel.

## Documentários (série "E se fosse a sua cabeça?")

| Data | ID | Episódio | Status |
|---|---|---|---|
| 02/12 | 010 | E se uma barra de ferro atravessasse a sua cabeça? (Phineas Gage) | produzido |
| 04/12 | 011 | E se você fosse Nikola Tesla? | produzido |
| 06/12 | 012 | E se fizessem uma lobotomia em você? | produzido |
| 08/12 | 013 | E se você nunca mais guardasse uma lembrança nova? (H.M., Henry Molaison) | a fazer |
| 10/12 | 014 | E se roubassem o seu cérebro depois de morto? (o cérebro de Einstein) | a fazer |
| 12/12 | 015 | E se você fosse criado no escuro até os 16 anos? (Kaspar Hauser) | a fazer |
| 14/12 | 016 | E se você nunca mais conseguisse dormir? (insônia familiar fatal) | a fazer |
| 16/12 | 017 | E se tirassem metade do seu cérebro? (hemisferectomia) | a fazer |
| 18/12 | 018 | E se a sua memória durasse 7 segundos? (Clive Wearing) | a fazer |
| 20/12 | 019 | E se você não sentisse dor nenhuma? (insensibilidade congênita à dor) | a fazer |
| 22/12 | 020 | E se você não reconhecesse nenhum rosto, nem o da sua mãe? (prosopagnosia) | a fazer |
| 24/12 | 021 | E se você achasse que a sua família foi trocada por impostores? (síndrome de Capgras) | a fazer |
| 26/12 | 022 | E se você dançasse sem conseguir parar? (Estrasburgo, 1518) | a fazer |
| 28/12 | 023 | E se a sua mão tivesse vontade própria? (síndrome da mão alheia) | a fazer |
| 30/12 | 024 | E se você sentisse no seu corpo a dor dos outros? (sinestesia de toque espelhado) | a fazer |

Cada documentário gera **1 Short de chamada** (Cifrinho + `cabeca/regiao` ou formato tweet) com `video_relacionado` apontando para ele.

## Shorts (2 por dia)

| Semana | IDs | Status |
|---|---|---|
| 01–07/12 | s45–s51 (já no painel) + s52–s58 | produzidos |
| 08–14/12 | 14 novos (4 de chamada dos docs 013–016 + 10 do banco de temas) | a fazer |
| 15–21/12 | 14 novos (3 de chamada + 11 do banco) | a fazer |
| 22–28/12 | 14 novos (4 de chamada + 10 do banco) | a fazer |
| 29–31/12 | 6 novos (1 de chamada + 5 do banco) | a fazer |

## Molde do documentário CINEMATOGRÁFICO (decisão de 01/12, seguir `maquina/ep010.py`)

Formato: **12 a 18 minutos** (1.800 a 2.700 palavras), narrado em segunda pessoa, ritmo de filme (`"ritmo": "cinema"` quase sem pausa),
trilha de drama/suspense (`drama1`, `drama2`, `suspense2`...), voz pt-BR-AntonioNeural `+4%`.

1. **Abertura fria** (4 a 5 cenas em "você", já em planos de cinema: close + lugar + 3D) → cartela `texto("E SE VOCÊ FOSSE", "X?")` → vinheta.
2. **7 capítulos**: quem você era → o dia em que tudo muda (o macabro, devagar) → a luta → o que mudou na sua cabeça
   (Cifrinho + `cabeca/regiao`) → o que inventaram / o que se sabe → o fim real → "E a sua cabeça?" (teste ou pergunta).
3. **Toda cena narrativa é `CINE(...)`** com 2 a 4 planos e corte seco: `lugar` (parallax, figuras) → `close` (rosto detalhado com
   reação `para`/`quando`) → `detalhe` (objeto) → `medio` (figura no cenário) → `sm("cabeca/regiao")` / `c3(...)` / `texto` / `preto`.
   Câmeras: push, pull, pan-esq/dir, tilt, grua, mao. `flash=True` em impactos. `grade`: dourado (dia/memória), noite, frio (ciência), sangue (horror).
4. **Elenco do episódio** no topo do arquivo: um dicionário de `Rosto` por personagem (cabelo, barba, chapéu, idade, pele, seed) e
   versões (ferido, depois, velho). Marcas Born in Lore: `marca("nome", ...)`, `marca("idade", ...)`, `marca("data", ...)`.
5. **Ainda permitidos** (poucos): `documento` (sempre com `destaque`), `capitulo`, `pergunta`+`contagem`, `encerramento`. Evitar
   `lista`, `conceito`, `citacao`, `carimbo`, `ilustracao` (viram `texto`, `detalhe` ou close).
6. Até 2 lugares novos (`cenario/lugar.tsx`) e 2 objetos novos (`cinema/Objetos.tsx`) por episódio. Fatos só com fonte na descrição.
7. Testar 12 a 15 quadros espalhados antes do push (closes, lugares novos, 3D).

Pendentes de conversão para este molde: 011 (Tesla) e 012 (lobotomia), já escritos em formato antigo.


## Status 01/12 — tudo produzido e agendado

Documentários 010–024: disparados com `publicar=privado` + `agendar` 21:00Z (18h BRT) nas datas do calendário (010 via painel). Formato cinema, 8–12 min.

### Shorts s59–s134 (76), 06/12 19:30 → 31/12 19:30 (BRT)
| Quando | ID | Tema | Tipo | Status |
|---|---|---|---|---|
| 06/12 19:30 | s59 | Treme antes de dormir | tema | agendado (privado→público no horário) |
| 07/12 08:00 | s60 | Lobotomia: quem sobrava | chamada → 012 | agendado (privado→público no horário) |
| 07/12 13:00 | s61 | Sonho esquecido | tema | agendado (privado→público no horário) |
| 07/12 19:30 | s62 | TV ligada | tema | agendado (privado→público no horário) |
| 08/12 08:00 | s63 | Cama de hotel | tema | agendado (privado→público no horário) |
| 08/12 13:00 | s64 | H.M.: 1953 | chamada → 013 | agendado (privado→público no horário) |
| 08/12 19:30 | s65 | Cochilo | tema | agendado (privado→público no horário) |
| 09/12 08:00 | s66 | H.M.: a estrela | chamada → 013 | agendado (privado→público no horário) |
| 09/12 13:00 | s67 | Bocejo | tema | agendado (privado→público no horário) |
| 09/12 19:30 | s68 | Estômago ronca | tema | agendado (privado→público no horário) |
| 10/12 08:00 | s69 | Cócegas | tema | agendado (privado→público no horário) |
| 10/12 13:00 | s70 | Einstein: o roubo | chamada → 014 | agendado (privado→público no horário) |
| 10/12 19:30 | s71 | Voz gravada | tema | agendado (privado→público no horário) |
| 11/12 08:00 | s72 | Einstein: a genialidade pesa? | chamada → 014 | agendado (privado→público no horário) |
| 11/12 13:00 | s73 | Earworm | tema | agendado (privado→público no horário) |
| 11/12 19:30 | s74 | Stroop | tema | agendado (privado→público no horário) |
| 12/12 08:00 | s75 | Tempo passa rápido | tema | agendado (privado→público no horário) |
| 12/12 13:00 | s76 | Kaspar: o escuro | chamada → 015 | agendado (privado→público no horário) |
| 12/12 19:30 | s77 | Rolar o feed | tema | agendado (privado→público no horário) |
| 13/12 08:00 | s78 | Kaspar: janela fechada | chamada → 015 | agendado (privado→público no horário) |
| 13/12 13:00 | s79 | Demora pra responder | tema | agendado (privado→público no horário) |
| 13/12 19:30 | s80 | Chora em filme | tema | agendado (privado→público no horário) |
| 14/12 08:00 | s81 | Conta os F | tema | agendado (privado→público no horário) |
| 14/12 13:00 | s82 | Insônia fatal: a família | chamada → 016 | agendado (privado→público no horário) |
| 14/12 19:30 | s83 | Número de 1 a 10 | tema | agendado (privado→público no horário) |
| 15/12 08:00 | s84 | Insônia: o que o sono faz | chamada → 016 | agendado (privado→público no horário) |
| 15/12 13:00 | s85 | Arrepio ao lembrar | tema | agendado (privado→público no horário) |
| 15/12 19:30 | s86 | Esquece o nome | tema | agendado (privado→público no horário) |
| 16/12 08:00 | s87 | Déjà vu | tema | agendado (privado→público no horário) |
| 16/12 13:00 | s88 | Metade do cérebro: a menina | chamada → 017 | agendado (privado→público no horário) |
| 16/12 19:30 | s89 | Rir sozinho | tema | agendado (privado→público no horário) |
| 17/12 08:00 | s90 | Metade: lado esquerdo e direito | chamada → 017 | agendado (privado→público no horário) |
| 17/12 13:00 | s91 | Mão dormente | tema | agendado (privado→público no horário) |
| 17/12 19:30 | s92 | Esquece na porta | tema | agendado (privado→público no horário) |
| 18/12 08:00 | s93 | Olhar o relógio às 3h | tema | agendado (privado→público no horário) |
| 18/12 13:00 | s94 | Clive: 7 segundos | chamada → 018 | agendado (privado→público no horário) |
| 18/12 19:30 | s95 | Lembrança falsa | tema | agendado (privado→público no horário) |
| 19/12 08:00 | s96 | Clive: o diário | chamada → 018 | agendado (privado→público no horário) |
| 19/12 13:00 | s97 | Perfume de alguém | tema | agendado (privado→público no horário) |
| 19/12 19:30 | s98 | Mão no fogo | tema | agendado (privado→público no horário) |
| 20/12 08:00 | s99 | Multidão olha pra cima | tema | agendado (privado→público no horário) |
| 20/12 13:00 | s100 | Dor: a menina que não sente | chamada → 019 | agendado (privado→público no horário) |
| 20/12 19:30 | s101 | Ansiedade de domingo | tema | agendado (privado→público no horário) |
| 21/12 08:00 | s102 | Dor: por que dói | chamada → 019 | agendado (privado→público no horário) |
| 21/12 13:00 | s103 | Fala interna | tema | agendado (privado→público no horário) |
| 21/12 19:30 | s104 | Piscar | tema | agendado (privado→público no horário) |
| 22/12 08:00 | s105 | Nariz na visão | tema | agendado (privado→público no horário) |
| 22/12 13:00 | s106 | Rostos: o neurologista | chamada → 020 | agendado (privado→público no horário) |
| 22/12 19:30 | s107 | Vergonha alheia | tema | agendado (privado→público no horário) |
| 23/12 08:00 | s108 | Rostos: teste | chamada → 020 | agendado (privado→público no horário) |
| 23/12 13:00 | s109 | Celular no bolso | tema | agendado (privado→público no horário) |
| 23/12 19:30 | s110 | Holofote em cena | tema | agendado (privado→público no horário) |
| 24/12 08:00 | s111 | Música triste | tema | agendado (privado→público no horário) |
| 24/12 13:00 | s112 | Capgras: impostores | chamada → 021 | agendado (privado→público no horário) |
| 24/12 19:30 | s113 | Nostalgia de Natal | tema | agendado (privado→público no horário) |
| 25/12 08:00 | s114 | Capgras: o fio da emoção | chamada → 021 | agendado (privado→público no horário) |
| 25/12 13:00 | s115 | Dedos enrugados | tema | agendado (privado→público no horário) |
| 25/12 19:30 | s116 | Dizer o próprio nome | tema | agendado (privado→público no horário) |
| 26/12 08:00 | s117 | Mentir pra si mesmo | tema | agendado (privado→público no horário) |
| 26/12 13:00 | s118 | Dança: 1518 | chamada → 022 | agendado (privado→público no horário) |
| 26/12 19:30 | s119 | Esquece o que ia dizer | tema | agendado (privado→público no horário) |
| 27/12 08:00 | s120 | Dança: contágio hoje | chamada → 022 | agendado (privado→público no horário) |
| 27/12 13:00 | s121 | Procrastinar | tema | agendado (privado→público no horário) |
| 27/12 19:30 | s122 | Beliscar antes de dormir | tema | agendado (privado→público no horário) |
| 28/12 08:00 | s123 | Comer sem fome | tema | agendado (privado→público no horário) |
| 28/12 13:00 | s124 | Mão alheia | chamada → 023 | agendado (privado→público no horário) |
| 28/12 19:30 | s125 | Pé balança | tema | agendado (privado→público no horário) |
| 29/12 08:00 | s126 | Cérebro dividido | chamada → 023 | agendado (privado→público no horário) |
| 29/12 13:00 | s127 | Choro do bebê | tema | agendado (privado→público no horário) |
| 29/12 19:30 | s128 | Lembra onde estava | tema | agendado (privado→público no horário) |
| 30/12 08:00 | s129 | Frio dá gripe? | tema | agendado (privado→público no horário) |
| 30/12 13:00 | s130 | Dor dos outros | chamada → 024 | agendado (privado→público no horário) |
| 30/12 19:30 | s131 | Sorriso falso | tema | agendado (privado→público no horário) |
| 31/12 08:00 | s132 | Espelho: teste da topada | chamada → 024 | agendado (privado→público no horário) |
| 31/12 13:00 | s133 | Cair em golpe | tema | agendado (privado→público no horário) |
| 31/12 19:30 | s134 | Ano novo | tema | agendado (privado→público no horário) |

Gerador: `maquina/shorts_dez.py` (roteiros + meta + `maquina/shorts_dez.json` com os slots).

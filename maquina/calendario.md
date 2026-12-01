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

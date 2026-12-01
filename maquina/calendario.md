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

## Molde do documentário (seguir 010–012)

1. Gancho frio (4 frases em "você", usando `previa` para mostrar cenas de dentro do episódio) → título "E se...?" → vinheta.
2. Seis capítulos: quem você era → o dia em que tudo muda (o macabro, contado devagar) → depois → o que mudou na sua cabeça
   (Cifrinho explica + `cabeca/regiao`) → o fim real → "E a sua cabeça?" (o que isso diz sobre quem assiste, teste ou pergunta).
3. Encerramento sempre chama o próximo episódio.
4. 900 a 1.300 palavras, 35 a 50 cenas, voz pt-BR-AntonioNeural, trilha `tenso` ou `misterio`.
5. Visual em código (decisão de 01/12): `cenario/lugar` (com `figuras` e `local`), `cabeca/regiao`, `documento`, `citacao`,
   `carimbo`, `conceito`, `lista`, cenas 3D padrão. Até 2 lugares novos ou cenas sob medida por episódio.
6. Fatos só com fonte na descrição. Nada de diagnóstico de pessoa real; quando não se sabe, dizer que não se sabe.
7. Escrever o roteiro com `maquina/doc.py` (veja `maquina/ep010.py`).

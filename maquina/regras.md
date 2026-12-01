# A máquina do Descifre — regras do que dá resultado

Fonte: números do próprio canal (painel, nov/2026). Toda semana a fábrica lê isto, `banco-temas.json`
e `docs/dados/canal.json`, e só produz dentro da faixa que funciona. Atualizar quando os dados mudarem.

## O que funcionou (nov/2026)

| Short | Views | Curtidas | Tema |
|---|---|---|---|
| Por Que Você Leva um Tranco Antes de Dormir | 1.278 | 52 | sono / corpo |
| Ele Ficou 11 Dias Sem Dormir | 1.115 + 947 (repost) | — | sono |
| Isso nunca aconteceu? (teste de manipulação) | 1.104 | — | teste com o espectador |
| 15 Minutos no Escuro Total | 1.035 | — | corpo / cérebro |
| Quem Fala Sozinho Não É Doido | 1.032 | — | comportamento do dia a dia |
| Por Que Você Acorda Antes do Despertador | 1.027 + 902 (repost) | — | sono |
| Sua Posição de Dormir Revela Isso (s44, Cifrinho + 3D) | 1.006 | 16 | sono / mito |
| Seu Celular Vibrou? Não Vibrou (Vibração Fantasma) | 973 | 22 | cérebro no dia a dia |
| Eles Fingiram Ser Loucos e Ninguém Percebeu | 964 | 10 | experimento famoso contado como história |
| Dormir 6 Horas Por Noite | 951 | — | sono |

## O que não funcionou (0 a 60 views)

Salém, Marcianos, Dança de 1518, Kitty Genovese, Epidemia de Riso, Gandhi (140 anos), Zíper, Stanford.
Padrão: **abre com data ou com nome histórico**, não fala com quem está assistindo.

## As 7 regras

1. **Tema na faixa campeã:** sono, corpo, cérebro no dia a dia, comportamento que a pessoa reconhece em si,
   teste rápido com o espectador. História só quando dá para começar com "você" (ex.: "Eles fingiram ser loucos").
2. **A primeira frase fala com "você"** ("Você já…", "E se você…", "Em que posição você…"). Nunca data, nunca nome próprio.
3. **Repetir tema campeão é permitido** (Vibração Fantasma, 11 Dias e Despertador repostados fizeram ~950 views cada),
   mas com gancho e cena novos, e no mínimo 10 dias depois do original.
4. **Formatos:** Cifrinho + cenas 3D sob medida (s44) e formato "tweet" (s49–s51). Todo Short tem o Cifrinho.
   Cenas prontas para reaproveitar: `anima/quarto` (com `chuva`), `sono/posicoes`, `criacao/estilos`, `social/bateria`,
   `d02/elevador`, `d02/linhas-asch`, e as cenas 3D padrão (`cerebro`, `neuronios`, `tunel`, `cabeca`, `multidao`).
5. **Cadência: 3 Shorts por dia** (7h–9h, 12h–14h, 19h–21h, Brasília) + 1 documentário cinematográfico de 12 a 18 min a cada 2 dias (18h). Nunca mais de 3 Shorts no mesmo dia.
6. **Cada Short aponta para um longo** no campo "Vídeo relacionado" (`video_relacionado` no meta). Os longos do canal:
   001 manipulação, 002 cérebro mente, 003 cadeira, 004 teste de burrice, 005 grossos com quem amamos, 006 escada, 007 QI.
7. **Duração:** Shorts de 35 a 48 s; tweets de 18 a 24 s. Fechar sempre com pergunta para comentar + "tá no vídeo do canal".

## Fluxo semanal (segunda de manhã)

1. Ler `docs/dados/canal.json`: top 10 Shorts dos últimos 14 dias, piores 5, inscritos ganhos por dia.
2. Atualizar a tabela acima se algo novo passou de 900 views ou se algum tema campeão morreu.
3. Escolher 14 temas do `banco-temas.json` (status `livre`): 10 Shorts com Cifrinho + 3D, 4 tweets. Dar prioridade ao
   eixo que mais rendeu nos últimos 14 dias. Marcar como `em-producao` com o ID.
4. Escrever os roteiros (sNN.json + meta), testar quadros aqui, `git push`, disparar `video.yml` com `publicar=rascunho`
   (sobe privado para aprovação no painel). Se o upload não for permitido, `publicar=nao` e avisar.
5. Avisar o usuário: o que foi produzido, o que subiu para aprovar no painel e a ordem de postagem sugerida.
6. Nunca publicar nem agendar: isso é do usuário, pelo painel.

## Fora da máquina (decisão do usuário)

O novo estilo "2,5D cinematográfico / documentário" (Phineas Gage, Kaspar Hauser, H.M., Estrasburgo) continua em
desenvolvimento separado (`c01`, `c02`). A máquina semanal só usa o que já provou resultado.

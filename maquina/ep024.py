import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

JOEL = {"cabelo": "curto", "barba": "cavanhaque", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.4, "seed": 1301, "oculos": True}
CAROLYN = {"cabelo": "longo", "mulher": True, "cabeloCor": "#C79A55", "pele": "#F7DCC8", "idade": 0.3, "seed": 1302}
BLAKEMORE = {"cabelo": "longo", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.4, "seed": 1303}
WARD = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 1304}
RIZZ = {"cabelo": "careca", "barba": "cheia", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.7, "seed": 1305}
PACIENTE = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#9A6440", "idade": 0.35, "seed": 1306}
MAE = {"cabelo": "coque", "mulher": True, "cabeloCor": "#7A5233", "pele": "#F7DCC8", "idade": 0.5, "seed": 1307}
fj = lambda x, pose="parado", rosto="neutro", **k: fig("comum", x, pose, rosto, seed=1301, **k)

cenas = [
 {"texto": "Você está num ponto de ônibus. Um homem do outro lado da rua leva um tapa no rosto.", "capitulo": "Abertura",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "push", figuras=[fj(600, "parado", "neutro"), fig("comum", 1200, "assustado", "grito", seed=1310, fundo=0.3), fig("comum", 1380, "apontando", "fechado", seed=1311, fundo=0.3)]), close(JOEL, "neutro", "dor", 0.5, camera="mao", luz="esquerda", flash=True), grade="dourado")},
 {"texto": "E a sua bochecha arde. Você leva a mão ao rosto. Não tem nada. Mas arde.",
  "animacao": CINE(close(JOEL, "dor", 0.5, camera="push", luz="esquerda", enquadra="extremo"), sm("cabeca/regiao", regiao="visual", objeto="raios", quando=0.2, cor="vermelho"), grade="sangue")},
 {"texto": "Toda vez que alguém é tocado na sua frente, você sente no seu corpo. Um abraço. Um tapa. Uma agulha entrando num braço que não é o seu. Você sente tudo. De todo mundo. O tempo todo.", "lofi": "forte",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "grua", multidao={"n": 12, "traje": "comum", "pose": "andando", "rosto": "neutro"}), close(JOEL, "medo", "cansado", 0.5, camera="mao", luz="direita"), grade="frio")},
 {"texto": "Esta é a história real das pessoas que sentem a dor dos outros no próprio corpo. E do que elas revelam sobre uma coisa que você faz todo dia sem perceber: colocar-se no lugar de alguém.",
  "animacao": CINE(c3("neuronios", ate=0.45), texto("E SE VOCÊ SENTISSE", "A DOR DOS OUTROS?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O médico que sente os pacientes"),
 {"texto": "Você se chama Joel Salinas. É neurologista em Boston. Formado em Harvard. E tem um segredo que levou anos para contar aos colegas: quando examina um paciente, você sente o que ele sente.", "local": {"texto": "Boston", "ano": 2017},
  "animacao": CINE(lugar("hospital", "dia", 0.4, "grua", figuras=[fig("medico", 900, "falando", "neutro", seed=1301), fig("comum", 1200, "sentado", "preocupado", seed=1306)]), close(JOEL, "neutro", "determinado", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "DR. JOEL SALINAS", 8, 36), marca("livre", "NEUROLOGISTA · HARVARD", 8, 46)]), grade="dourado")},
 {"texto": "Quando um paciente tem uma convulsão, o seu corpo treme por dentro. Quando alguém leva uma agulha no braço, você sente a picada no seu. Quando um homem morreu na sua frente, no pronto-socorro, você sentiu a vida indo embora do seu próprio corpo. E precisou sair da sala para lembrar que estava vivo.",
  "animacao": CINE(close(PACIENTE, "dor", 0.3, camera="push", luz="direita"), close(JOEL, "neutro", "dor", 0.3, 0.6, "mao", "extremo", "esquerda"), lugar("hospital", "noite", 0.8, "pull", figuras=[fig("medico", 960, "andando", "assustado", seed=1301)]), preto(), grade="sangue")},
 {"texto": "Desde criança você é assim. Achava que todo mundo fosse. Quando o seu irmão caía, você chorava de dor. Quando um colega era abraçado, você sentia o abraço. Só aos vinte e tantos anos, na faculdade de medicina, descobriu que isso tinha nome.",
  "animacao": CINE(lugar("escola", "dia", 0.45, "pan-dir", figuras=[fig("estudante", 800, "assustado", "assustado", seed=1312, escala=0.7), fig("estudante", 1050, "sentado", "grito", seed=1313, escala=0.7)]), close(dict(JOEL, idade=0.1, barba="nenhuma", oculos=False), "dor", "surpresa", 0.5, camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "Sinestesia de toque espelhado. Sinestesia é quando um sentido dispara outro: gente que vê cores ao ouvir música, ou sente gosto ao ler palavras. No seu caso, ver um toque dispara o toque. O espelho do seu cérebro está com o volume no máximo.",
  "animacao": CINE(texto("SINESTESIA DE TOQUE ESPELHADO", "ver um toque = sentir o toque", 0.5), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="O ESPELHO NO MÁXIMO"), grade="frio")},

 CAP(2, "Os neurônios-espelho"),
 {"texto": "Para entender você, precisamos voltar a mil novecentos e noventa e dois, numa universidade na Itália. Pesquisadores liderados por Giacomo Rizzolatti estudam o cérebro de macacos, com eletrodos que captam um neurônio de cada vez.", "local": {"texto": "Parma, Itália", "ano": 1992},
  "animacao": CINE(lugar("universidade", "dourado", 0.4, "grua"), close(RIZZ, "determinado", camera="push", luz="esquerda", marcas=[marca("nome", "GIACOMO RIZZOLATTI", 8, 36), marca("livre", "NEUROCIENTISTA · PARMA", 8, 46)]), grade="dourado")},
 {"texto": "Eles registram um neurônio que dispara quando o macaco pega um amendoim. Rotina. Então, num intervalo, um pesquisador pega um amendoim na frente do macaco. E o neurônio do macaco dispara. O macaco não se mexeu. Só viu. E o cérebro dele agiu como se tivesse feito.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.45, "push", figuras=[fig("jaleco", 900, "apontando", "neutro", seed=1305), fig("jaleco", 1200, "ouvindo", "neutro", seed=1314)]), close(RIZZ, "neutro", "surpresa", 0.5, camera="mao", luz="esquerda", flash=True), c3("neuronios", "O NEURÔNIO DISPAROU"), grade="frio")},
 {"texto": "Eles chamaram de neurônios-espelho. Células que tratam o que você vê o outro fazer como se fosse você fazendo. A descoberta explodiu: seria essa a base da imitação, do aprendizado, da linguagem, da empatia? Alguns exageraram. Mas uma coisa ficou: o seu cérebro simula os outros o tempo todo.",
  "animacao": CINE(texto("NEURÔNIOS-ESPELHO", "ver = fazer, por dentro", 0.5), close(RIZZ, "sorriso", camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Deixa eu explicar. Quando você vê alguém ser tocado no braço, a região do seu cérebro que cuida do tato no braço acende um pouco. Em você, pouco: o suficiente para entender, não para sentir. Existe um freio que diz: isso é no outro, não em mim. Nos sinestetas de toque espelhado, esse freio é fraco. A simulação vira sensação.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "visual", "quando": 0.2, "rotulo": "O FREIO ENTRE EU E O OUTRO", "cor": "amarelo"}}},

 {"texto": "Os cientistas testaram isso de um jeito simples. Botaram sinestetas numa cadeira e tocaram de leve o rosto deles, enquanto um vídeo mostrava outra pessoa sendo tocada na bochecha oposta. Pergunta: de que lado você foi tocado? Os sinestetas erravam. Confundiam o toque real com o toque que só viram. O cérebro deles não sabia dizer qual dos dois era o seu.",
  "animacao": CINE(lugar("laboratorio", "dia", 0.45, "push", figuras=[fig("comum", 850, "sentado", "neutro", seed=1302), fig("jaleco", 1200, "apontando", "neutro", seed=1304)]), close(CAROLYN, "neutro", "surpresa", 0.5, 0.7, "push", "extremo", "direita"), texto("DE QUE LADO VOCÊ FOI TOCADO?", "o toque visto confunde o toque real"), grade="frio")},
 {"texto": "Eu sei o que você está pensando: isso não é só impressão? Não. Nas imagens do cérebro, a área de tato acende no lugar certo, do lado certo, com a força de um toque de verdade. Para o cérebro, foi tocado. A pele que não.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "visual", "quando": 0.3, "rotulo": "ACENDE COMO UM TOQUE REAL", "cor": "vermelho"}}},

 CAP(3, "Um em cada cinquenta"),
 {"texto": "Em dois mil e cinco, em Londres, a neurocientista Sarah-Jayne Blakemore descreve o primeiro caso numa revista científica: uma mulher que sentia no próprio corpo qualquer toque que via em outra pessoa. Na ressonância, as áreas de tato dela acendiam ao ver um toque, bem mais do que nas outras pessoas.", "local": {"texto": "Londres", "ano": 2005},
  "animacao": CINE(close(BLAKEMORE, "determinado", 0.45, camera="push", luz="direita", marcas=[marca("nome", "SARAH-JAYNE BLAKEMORE", 8, 36), marca("livre", "NEUROCIENTISTA · UCL", 8, 46)]), lugar("laboratorio", "dia", camera="push", figuras=[fig("comum", 900, "sentado", "neutro", seed=1302), fig("jaleco", 1200, "apontando", "neutro", seed=1303)]), grade="frio")},
 {"texto": "Dois anos depois, outro grupo testa centenas de voluntários e descobre que não é tão raro: cerca de uma pessoa em cada sessenta tem algum grau disso. A maioria nunca contou a ninguém. Porque, como você, achava que era normal.",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "grua", multidao={"n": 12, "traje": "comum", "pose": "andando", "rosto": "neutro"}), close(WARD, "surpresa", "determinado", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "JAMIE WARD", 8, 36), marca("livre", "PSICÓLOGO · SUSSEX", 8, 46)]), texto("1 EM CADA 60", "e a maioria nunca contou"), grade="frio")},
 {"texto": "Nos testes, os sinestetas também são melhores em reconhecer emoções nos rostos. E pontuam mais alto em escalas de empatia emocional. Sentem mais. O que não quer dizer que entendam mais, ou que ajudem mais. Sentir e agir são coisas diferentes.",
  "animacao": CINE(close(CAROLYN, "sorriso", "triste", 0.5, 0.5, "push", "close", "direita"), texto("SENTIR NÃO É AGIR"), grade="noite")},

 CAP(4, "Viver com o espelho ligado"),
 {"texto": "Como é a sua vida, Joel? Você evita filmes de violência. Sai da sala quando alguém faz uma tatuagem na televisão. Em restaurantes, senta de costas para a porta, para não ver gente se cumprimentando, porque cada abraço te toca.",
  "animacao": CINE(lugar("cidade", "noite", 0.45, "push", luz=True, figuras=[fj(600, "sentado", "neutro"), fig("comum", 1100, "dancando", "feliz", seed=1315), fig("anos30mulher", 1300, "dancando", "feliz", seed=1316)]), close(JOEL, "cansado", camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "Mas você não chama de maldição. Você escreveu um livro dizendo o contrário: que isso te fez médico. Que você sabe onde dói antes de o paciente apontar. Que nunca consegue tratar alguém como um caso, porque o caso está no seu corpo.",
  "animacao": CINE(detalhe("carta", 0.4, "push"), close(JOEL, "serio", "sorriso", 0.5, 0.75, "push", "close", "esquerda"), texto("“ISSO ME FEZ MÉDICO”", "Joel Salinas, Mirror Touch"), grade="dourado")},
 {"texto": "Outros sinestetas contam o custo. Uma mulher que não consegue ir a hospitais visitar parentes. Um homem que desmaiou vendo um acidente de bicicleta. Uma professora que sente cada empurrão do recreio. Para eles, uma sala cheia de gente é uma sala cheia de sensações que não pediram.",
  "animacao": CINE(lugar("escola", "dia", 0.4, "pan-esq", multidao={"n": 10, "traje": "estudante", "pose": "dancando", "rosto": "riso"}), close(MAE, "dor", "cansado", 0.5, camera="mao", luz="direita"), grade="dourado")},
 {"texto": "E existe uma versão da condição que aparece depois de uma amputação. Pessoas que perderam um braço e, ao ver alguém ser tocado no braço, sentem o toque no braço fantasma. O cérebro, sem receber nada do membro que não existe mais, passa a aceitar o que vem pelos olhos.",
  "animacao": CINE(close(PACIENTE, "neutro", "surpresa", 0.5, 0.5, "push", "close", "esquerda"), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="O TOQUE NO BRAÇO FANTASMA"), grade="frio")},

 {"texto": "Tem uma história que Joel conta e que resume tudo. Um dia, no hospital, uma paciente idosa chorava de dor num canto da enfermaria. Ninguém sabia por quê: os exames estavam limpos. Joel entrou, olhou para ela e sentiu uma pontada na própria lateral do corpo. Ele apontou para o lugar e perguntou: é aqui? Ela parou de chorar. Era ali.",
  "animacao": CINE(lugar("hospital", "noite", 0.35, "grua", figuras=[fig("comum", 760, "sentado", "dor", seed=1307), fig("medico", 1150, "andando", "neutro", seed=1301)]), close(MAE, "dor", "surpresa", 0.5, 0.65, "push", "close", "direita"), close(JOEL, "serio", "sorriso", 0.5, camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Não é mágica. Era uma fratura pequena que o raio X não tinha pegado. O corpo dela mostrava a dor de um jeito que os olhos de um médico comum não liam, mas que o espelho de Joel leu antes da cabeça dele. Sentir, no caso dele, é uma forma de enxergar.",
  "animacao": CINE(detalhe("carta", 0.3, "push"), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="SENTIR É ENXERGAR"), grade="frio")},
 {"texto": "Mas o preço vem junto. Depois de um plantão, Joel chega em casa com o corpo cheio de dores que não são dele. Precisa de silêncio. De uma sala vazia. De ninguém tocando ninguém. Ele chama isso de descarregar. Como quem tira um casaco molhado feito de outras pessoas.",
  "animacao": CINE(lugar("casa", "noite", 0.5, "push", luz=True, figuras=[fj(960, "sentado", "cansado")]), close(JOEL, "cansado", "neutro", 0.5, 0.7, "pull", "close", "esquerda"), preto(), grade="noite")},

 CAP(5, "O espelho que todo mundo tem"),
 {"texto": "Agora o seu. Você não sente o tapa do outro na sua bochecha. Mas pensa no que acontece quando você vê alguém bater o dedinho do pé na quina da mesa. Você faz careta. Encolhe o pé. Diz ai. Ninguém te tocou. O espelho disparou. Só não passou do freio.",
  "animacao": CINE(close(CAROLYN, "neutro", "dor", 0.5, 0.5, "push", "close", "direita", flash=True), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="amarelo", rotulo="O SEU ESPELHO"), grade="frio")},
 {"texto": "É por isso que você boceja quando alguém boceja. Que ri quando ouve risada. Que sente nojo vendo alguém comer algo nojento. Que fica tenso num filme de terror, mesmo sabendo que é filme. Você passa o dia inteiro, em miniatura, vivendo o corpo dos outros.",
  "animacao": CINE(lugar("cidade", "dourado", 0.5, "grua", multidao={"n": 12, "traje": "comum", "pose": "rindo", "rosto": "riso", "contagio": True, "entra": 0.1}), c3("multidao"), grade="dourado")},
 {"texto": "E essa é a base da empatia: não entender a dor do outro, mas simulá-la, um pouquinho, em você. Quem tem o espelho muito fraco acha difícil se importar. Quem tem o espelho muito forte, como Joel, não consegue parar. O resto de nós vive no meio, ajustando o volume sem saber que existe um botão.",
  "animacao": CINE(close(JOEL, "sorriso", 0.5, camera="push", luz="esquerda"), close(CAROLYN, "sorriso", camera="push", luz="direita"), grade="dourado")},

 {"texto": "E dá para mexer nesse botão. Em dois mil e quinze, pesquisadores mostraram que, com uma ilusão simples, qualquer pessoa pode ter um gosto de como é ser sinesteta. Você olha o rosto de um estranho num espelho enquanto os dois são tocados ao mesmo tempo, no mesmo ritmo. Em poucos minutos, o seu cérebro começa a tratar aquele rosto como seu. E o toque nele, como toque em você.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.45, "push", figuras=[fig("comum", 820, "sentado", "neutro", seed=1316), fig("comum", 1100, "sentado", "neutro", seed=1317)]), close(CAROLYN, "neutro", "surpresa", 0.5, camera="push", luz="direita", enquadra="extremo"), texto("A ILUSÃO DO ROSTO", "o eu e o outro se misturam em minutos"), grade="frio")},
 {"texto": "Depois dessa ilusão, as pessoas julgam o estranho mais parecido com elas. Confiam mais. Dividem mais. O freio entre eu e o outro afrouxou, e a empatia subiu junto. Isso diz uma coisa poderosa sobre você: a fronteira do seu corpo não é fixa. Ela é negociada pelo cérebro o tempo todo. E quem você considera dos seus começa aí, na pele.",
  "animacao": CINE(c3("multidao", ate=0.5), close(WARD, "sorriso", camera="push", luz="esquerda"), grade="dourado")},

 CAP(6, "E a sua cabeça?"),
 {"texto": "Neste mês, você viveu quinze cabeças. Uma barra de ferro. Um pote com um cérebro roubado. Um homem sem memória. Uma família que não dorme. Uma mão com vontade própria. E agora, um médico que sente os pacientes.",
  "animacao": CINE(detalhe("barra", 0.2, "push"), detalhe("cranio", 0.4, "push"), detalhe("relogio", 0.6, "push"), detalhe("picador", 0.8, "push"), close(JOEL, "sorriso", camera="pull", luz="esquerda"), grade="noite")},
 {"texto": "Todas essas histórias dizem a mesma coisa, de jeitos diferentes: você não é uma coisa só. Você é um acordo entre dezenas de partes, cada uma com a sua função, o seu freio, o seu jeito de falhar. E quando uma delas quebra, o que sobra ainda é alguém. Diferente. Mas alguém.",
  "animacao": CINE(c3("cabeca", ate=0.5), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="ciano", rotulo="UM ACORDO ENTRE PARTES"), grade="frio")},
 {"texto": "Faz um último teste. Pensa em alguém que você ama levando uma topada. Sentiu? Esse é o seu espelho. Cuida dele.",
  "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "TESTE", "texto": "Sentiu a topada?", "a": "Senti, encolhi o pé", "b": "Nada"}},
 {"texto": "Pensa.", "animacao": {"tipo": "contagem"}},
 {"texto": "Me conta nos comentários qual história desse mês mais mexeu com você. E, se você chegou até aqui, obrigado por viver essas cabeças comigo. A série continua. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Até a próxima"},
]
meta = {
 "titulo": "E Se Você Sentisse a Dor dos Outros no Seu Corpo? (Sinestesia de Toque Espelhado)",
 "descricao": "O neurologista Joel Salinas sente no próprio corpo cada toque que vê: a agulha no braço do paciente, o tapa do outro lado da rua, a convulsão na maca. Cerca de 1 em cada 60 pessoas tem algum grau disso e nunca contou a ninguém. Neste episódio da série E se fosse a sua cabeça?, você vive a sinestesia de toque espelhado, conhece os neurônios-espelho e descobre o botão de volume da sua empatia.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Salinas, J. (2017). Mirror Touch: Notes from a Doctor Who Can Feel Your Pain.\n- Blakemore, S.-J. e colegas (2005). Somatosensory activations during the observation of touch and a case of vision-touch synaesthesia. Brain.\n- Banissy, M. J. e Ward, J. (2007). Mirror-touch synesthesia is linked with empathy. Nature Neuroscience.\n- Di Pellegrino, G., Fadiga, L., Fogassi, L., Gallese, V. e Rizzolatti, G. (1992). Understanding motor events: a neurophysiological study. Experimental Brain Research.\n- Goller, A. I. e colegas (2013). Mirror-touch synaesthesia in the phantom limbs of amputees. Cortex.\n- Ward, J. e Banissy, M. J. (2015). Explaining mirror-touch synesthesia. Cognitive Neuroscience." + FIM_DESC,
 "tags": ["sinestesia de toque espelhado", "sentir a dor dos outros", "neurônios-espelho", "empatia", "Joel Salinas", "Rizzolatti", "neurociência", "casos reais", "e se você", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "Ele sente a dor", "destaque": "dos outros", "selo": "CASO REAL"},
}
salvar("024", "E se você sentisse a dor dos outros?", cenas, "drama1", meta)

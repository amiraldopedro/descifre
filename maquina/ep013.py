import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

HM = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.25, "seed": 201, "oculos": True}
HM_VELHO = dict(HM, cabeloCor="#8A8A92", idade=0.85)
SCOVILLE = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 202}
MILNER = {"cabelo": "coque", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.35, "seed": 203}
MILNER_VELHA = dict(MILNER, cabeloCor="#8A8A92", idade=0.9)
CORKIN = {"cabelo": "longo", "mulher": True, "cabeloCor": "#7A5233", "pele": "#F2D2B6", "idade": 0.45, "seed": 204}
MAE = {"cabelo": "coque", "mulher": True, "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.7, "seed": 205}
ENF = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.35, "seed": 206, "chapeu": "touca"}
fh = lambda x, pose="parado", rosto="neutro", **k: fig("comum", x, pose, rosto, seed=201, **k)

cenas = [
 {"texto": "Você acorda. Não sabe que ano é.", "capitulo": "Abertura",
  "animacao": CINE(close(HM, "fechado", "surpresa", 0.3, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Uma mulher de jaleco entra, sorri e se apresenta. Você aperta a mão dela como se fosse a primeira vez. É a trecentésima.",
  "animacao": CINE(close(CORKIN, "sorriso", 0.5, camera="push", luz="direita"), close(HM, "neutro", "sorriso", 0.4, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Você tem vinte e sete anos. Vai ter vinte e sete anos pelo resto da vida.",
  "animacao": CINE(close(HM, "sorriso", 0.5, camera="push", luz="esquerda", enquadra="extremo"), close(HM_VELHO, "sorriso", camera="fixa", luz="esquerda", enquadra="extremo"), grade="frio")},
 {"texto": "Esta é a história real do homem que perdeu a capacidade de criar lembranças novas. E que, sem saber, ensinou ao mundo como a memória funciona.",
  "animacao": CINE(detalhe("relogio", 0.4, "pull"), sm("cabeca/regiao", 0.7, regiao="hipocampo", quando=0.2, cor="ciano"), texto("E SE VOCÊ NUNCA MAIS", "GUARDASSE UMA LEMBRANÇA?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O menino da bicicleta"),
 {"texto": "Você se chama Henry Molaison. Nasce em mil novecentos e vinte e seis, em Hartford, no estado de Connecticut. Filho único. O pai é eletricista, a mãe cuida da casa.", "local": {"texto": "Hartford, Connecticut", "ano": 1926},
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.5, "grua", figuras=[fig("anos30", 800, "parado", "neutro", seed=207), fig("anos30mulher", 1050, "parado", "feliz", seed=205), fig("estudante", 1250, "parado", "feliz", seed=201, escala=0.6)]), close(dict(HM, idade=0.05, oculos=False), "sorriso", camera="push", luz="esquerda", marcas=[marca("nome", "HENRY MOLAISON", 8, 36)]), grade="dourado")},
 {"texto": "Aos sete anos, você é atropelado por um ciclista. Bate a cabeça, fica desacordado por alguns minutos. Todo mundo acha que não foi nada.",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "pan-dir", figuras=[fig("estudante", 900, "assustado", "grito", seed=201, escala=0.6), fig("comum", 1200, "andando", "assustado", seed=208)]), close(dict(HM, idade=0.05, oculos=False, sangue=True), "dor", "fechado", 0.5, camera="mao", luz="direita", flash=True), grade="sangue")},
 {"texto": "Três anos depois, começam as crises. Pequenas, no começo: você para, fica com o olhar perdido por alguns segundos, e volta. Depois, as crises grandes: você cai, o corpo inteiro treme.",
  "animacao": CINE(close(dict(HM, idade=0.1), "neutro", "fechado", 0.4, 0.5, "push", "close", "esquerda"), sm("cabeca/regiao", regiao="tudo", objeto="raios", quando=0.2, cor="vermelho", rotulo="EPILEPSIA"), grade="sangue")},
 {"texto": "Aos dezesseis anos, no dia do seu aniversário, você tem a primeira convulsão grave na frente de todo mundo. A partir daí, são até dez pequenas crises por dia e uma grande por semana.",
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.4, "push", figuras=[fig("estudante", 960, "assustado", "grito", seed=201), fig("anos30mulher", 700, "assustado", "assustado", seed=205), fig("anos30", 1250, "andando", "assustado", seed=207)]), close(MAE, "medo", "triste", 0.5, camera="mao", luz="direita"), texto("10 CRISES POR DIA", "1 grande por semana"), grade="dourado")},
 {"texto": "Você tenta terminar a escola, tenta trabalhar numa fábrica de motores. Os remédios, em doses altíssimas, não resolvem. Aos vinte e sete anos, você não consegue mais trabalhar.",
  "animacao": CINE(lugar("laboratorio", "dia", 0.45, "pan-esq", figuras=[fh(900, "parado", "preocupado")]), close(HM, "cansado", camera="push", luz="esquerda", marcas=[marca("idade", "27 ANOS", 8, 36)]), grade="frio")},

 CAP(2, "O cirurgião ousado"),
 {"texto": "O seu médico se chama William Scoville. É um neurocirurgião famoso em Hartford, conhecido por ser ousado e por gostar de carros velozes.",
  "animacao": CINE(lugar("hospital", "dia", 0.4, "grua"), close(SCOVILLE, "determinado", camera="push", luz="direita", marcas=[marca("nome", "WILLIAM SCOVILLE", 8, 36), marca("livre", "NEUROCIRURGIÃO", 8, 46)]), grade="frio")},
 {"texto": "Scoville também faz lobotomias. Centenas delas. Mas ele acha o método de Freeman grosseiro, e procura algo mais preciso: tirar só o pedaço que causa o problema. Você vai ser o teste dessa precisão.",
  "animacao": CINE(lugar("sala-cirurgia", "noite", 0.45, "pan-dir"), detalhe("picador", 0.7, "push"), close(SCOVILLE, "serio", "determinado", 0.5, camera="mao", luz="direita"), grade="noite")},
 {"texto": "Scoville tem uma teoria. As crises partem de uma região funda do cérebro, dos dois lados, atrás das têmporas. Se ele tirar essa região, as crises param. Ele já fez isso em pacientes psiquiátricos. Nunca em alguém como você.",
  "animacao": CINE(close(SCOVILLE, "serio", 0.35, camera="push", luz="direita"), sm("cabeca/regiao", 0.75, regiao="hipocampo", quando=0.2, cor="vermelho", rotulo="LOBO TEMPORAL MEDIAL"), close(HM, "neutro", "medo", 0.5, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Ele mesmo chama a operação de experimento francamente experimental. Mas você e a sua família estão desesperados. Você aceita.",
  "animacao": CINE(texto("“FRANCAMENTE EXPERIMENTAL”", "nas palavras do próprio cirurgião", 0.5), close(HM, "medo", "determinado", 0.5, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Vinte e cinco de agosto de mil novecentos e cinquenta e três. Você está acordado durante a cirurgia, com anestesia local. Scoville faz dois furos acima dos seus olhos, levanta o lobo frontal e, com um instrumento de sucção, retira um pedaço de cada lado do seu cérebro, do tamanho de um dedo.", "local": {"texto": "Hospital de Hartford", "ano": 1953},
  "animacao": CINE(lugar("sala-cirurgia", "noite", 0.3, "push"), close(HM, "medo", 0.45, camera="mao", luz="esquerda", enquadra="extremo"), sm("cabeca/regiao", 0.85, regiao="hipocampo", acao="apagar", quando=0.3, rotulo="HIPOCAMPO REMOVIDO", flash=True), close(SCOVILLE, "determinado", camera="push", luz="direita"), grade="sangue")},
 {"texto": "As crises diminuem. Nesse ponto, a cirurgia funcionou. Mas, nos dias seguintes, a enfermeira percebe uma coisa estranha.",
  "animacao": CINE(close(SCOVILLE, "determinado", "sorriso", 0.4, 0.5, "push", "close", "direita"), close(ENF, "sorriso", "surpresa", 0.5, camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "Você não reconhece ninguém da equipe. Não sabe onde fica o banheiro, mesmo depois de ir dez vezes. Esquece o que comeu no almoço, e se almoçou. Cada dia é o primeiro dia.",
  "animacao": CINE(lugar("hospital", "noite", 0.4, "pan-dir", figuras=[fh(900, "parado", "preocupado"), fig("medico", 1200, "falando", "neutro", seed=206)]), close(HM, "neutro", "surpresa", 0.3, 0.7, "push", "close", "esquerda"), close(ENF, "preocupado" if False else "triste", camera="push", luz="direita"), grade="noite")},
 {"texto": "Scoville percebe o que fez. E faz algo raro para um cirurgião famoso: conta ao mundo. Ele publica o caso, avisa os colegas para nunca mais repetirem a operação, e abre as portas para que cientistas estudem você.",
  "animacao": CINE(close(SCOVILLE, "surpresa", "triste", 0.4, 0.5, "mao", "close", "direita"), detalhe("carta", camera="push"), grade="noite")},

 CAP(3, "A mulher que te conheceu mil vezes"),
 {"texto": "Em mil novecentos e cinquenta e cinco, uma psicóloga canadense chamada Brenda Milner pega um trem de Montreal até Hartford para te conhecer. Ela vai te estudar por décadas. Você nunca vai lembrar do rosto dela.",
  "animacao": CINE(lugar("cidade", "dourado", 0.4, "grua", pessoa="andando"), close(MILNER, "determinado", "sorriso", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "BRENDA MILNER", 8, 36), marca("livre", "NEUROPSICÓLOGA · MONTREAL", 8, 46)]), close(HM, "neutro", "sorriso", 0.5, camera="mao", luz="direita"), grade="dourado")},
 {"texto": "Primeiro, ela descobre o que você ainda tem. Você lembra da infância. Sabe quem é, quem são os seus pais, as músicas antigas. A sua inteligência está acima da média. Você conversa, faz piadas, resolve palavras cruzadas.",
  "animacao": CINE(close(HM, "sorriso", 0.4, camera="push", luz="esquerda"), lugar("vila-puritana", "dourado", 0.75, "pull", figuras=[fig("estudante", 900, "dancando", "riso", seed=201, escala=0.6), fig("anos30mulher", 1150, "rindo", "riso", seed=205)]), texto("A INFÂNCIA ESTÁ LÁ", "o que você ainda tem"), grade="dourado")},
 {"texto": "O que você perdeu é só uma coisa, e é tudo: a capacidade de guardar algo novo por mais de alguns segundos. Se a Brenda sai da sala e volta, você a cumprimenta de novo. Se ela te dá um número para decorar, basta uma distração e ele some.",
  "animacao": CINE(close(MILNER, "neutro", 0.3, camera="push", luz="esquerda"), preto(ate=0.4), close(HM, "neutro", "sorriso", 0.3, 0.75, "push", "close", "direita"), texto("ALGUNS SEGUNDOS", "o tamanho da sua memória nova"), grade="frio")},
 {"texto": "Num dos testes, ela pede para você guardar o número quinhentos e oitenta e quatro. Você inventa um truque: cinco mais oito mais quatro é dezessete, dezessete menos nove, oito... Repete o truque sem parar e segura o número por quinze minutos. Aí ela puxa outro assunto. Um minuto depois, você não sabe nem que havia um número.",
  "animacao": CINE(texto("584", "guarde este número", 0.3), close(HM, "determinado", 0.65, camera="push", luz="esquerda", enquadra="extremo"), close(HM, "neutro", "surpresa", 0.5, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Então ela faz o teste que muda a ciência. Pede para você desenhar uma estrela olhando só pelo espelho, com a mão invertida. É difícil para qualquer um. No primeiro dia, você erra tudo.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.45, "push", figuras=[fh(800, "sentado", "preocupado"), fig("anos30mulher", 1150, "apontando", "neutro", seed=203)]), close(HM, "serio", "raiva", 0.5, camera="mao", luz="esquerda", enquadra="extremo"), grade="noite")},
 {"texto": "No segundo dia, você não lembra de ter feito o teste. Diz que nunca viu aquilo. E desenha melhor. No terceiro dia, melhor ainda. Ao final, você traça a estrela quase perfeita, e diz, surpreso: nossa, isso foi mais fácil do que eu pensava.",
  "animacao": CINE(close(HM, "surpresa", 0.3, camera="push", luz="esquerda"), detalhe("carta", 0.6, "push"), close(HM, "neutro", "sorriso", 0.5, camera="mao", luz="direita"), texto("“FOI MAIS FÁCIL DO QUE EU PENSAVA”", "H.M., sem lembrar dos treinos"), grade="frio")},
 {"texto": "Brenda entende na hora. A sua mão aprendeu. A sua memória de fatos, não. Então existem pelo menos dois tipos de memória, guardados em lugares diferentes do cérebro. Até aquele dia, ninguém tinha provado isso.",
  "animacao": CINE(close(MILNER, "surpresa", "determinado", 0.4, 0.5, "push", "close", "esquerda"), sm("cabeca/regiao", regiao="hipocampo", quando=0.2, cor="ciano", rotulo="DOIS TIPOS DE MEMÓRIA"), grade="frio")},
 {"texto": "Deixa eu explicar. O hipocampo, a região que Scoville retirou, é como a mesa de entrada de um escritório. Tudo o que chega passa por ela antes de ser arquivado. Sem a mesa, os arquivos antigos continuam lá. Mas nada novo entra.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "hipocampo", "quando": 0.2, "rotulo": "A MESA DE ENTRADA", "cor": "amarelo"}}},
 {"texto": "Já andar de bicicleta, tocar um instrumento, desenhar pelo espelho: isso é guardado em outro lugar, mais fundo, que a cirurgia não tocou. Por isso você aprendia com as mãos sem saber que estava aprendendo.", "quem": "cifrinho",
  "animacao": {"tipo": "cena3d", "nome": "neuronios", "texto": "MEMÓRIA DO CORPO"}},

 CAP(4, "Trinta segundos de cada vez"),
 {"texto": "Como é viver assim? Você mesmo descreveu, num dia bom: é como acordar de um sonho. Todo dia é sozinho em si mesmo. Qualquer alegria que eu tive, qualquer tristeza que eu tive.",
  "animacao": CINE(close(HM, "neutro", "triste", 0.5, 0.6, "push", "close", "esquerda"), texto("“TODO DIA É SOZINHO EM SI MESMO”", "Henry Molaison"), grade="noite")},
 {"texto": "Você mora com os seus pais. Faz palavras cruzadas o dia inteiro, as mesmas, porque nunca lembra de tê-las feito. Assiste ao mesmo programa de TV como se fosse inédito. Ri das mesmas piadas.",
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.5, "push", figuras=[fh(960, "sentado", "feliz")]), detalhe("carta", 0.75, "push"), close(HM, "sorriso", camera="mao", luz="direita"), grade="dourado")},
 {"texto": "Quando o seu pai morre, em mil novecentos e sessenta e seis, você fica sabendo de novo, e de novo, e de novo. Cada vez é a primeira vez. Até que, de algum jeito que ninguém entende bem, uma sensação de que ele não está mais aqui se instala, mesmo sem a lembrança.",
  "animacao": CINE(close(MAE, "triste", 0.3, camera="push", luz="direita"), close(HM, "neutro", "triste", 0.3, 0.55, "mao", "close", "esquerda"), close(HM, "neutro", "triste", 0.3, 0.8, "mao", "close", "esquerda"), preto(), grade="noite")},
 {"texto": "Você carrega um bilhete no bolso com a notícia, para não ter que perguntar. Mais tarde, quando a sua mãe vai para um asilo, você passa a guardar outro bilhete.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(HM_VELHO, "cansado", camera="pull", luz="esquerda"), grade="noite")},
 {"texto": "Nos anos setenta, uma nova pesquisadora assume os estudos: Suzanne Corkin, do MIT. Ela vai te acompanhar por quase cinquenta anos. Você sempre diz que acha que a conhece de algum lugar. Talvez da escola.",
  "animacao": CINE(close(CORKIN, "sorriso", 0.4, camera="push", luz="direita", marcas=[marca("nome", "SUZANNE CORKIN", 8, 36), marca("livre", "MIT", 8, 46)]), close(HM_VELHO, "neutro", "sorriso", 0.5, camera="mao", luz="esquerda"), texto("“ACHO QUE A CONHEÇO DA ESCOLA”", "H.M., para quem o estudou por 46 anos"), grade="noite")},
 {"texto": "Você tem humor. Quando um pesquisador pergunta o que você vai fazer amanhã, você responde: o que for útil. Quando perguntam se você é feliz, diz que sim, porque não lembra de nenhum motivo para não ser. Ninguém sabe se isso é consolo ou a coisa mais triste do mundo.",
  "animacao": CINE(close(HM_VELHO, "sorriso", 0.45, camera="push", luz="esquerda"), texto("“O QUE FOR ÚTIL”", "o seu plano para amanhã", 0.7), close(CORKIN, "sorriso", "triste", 0.5, camera="mao", luz="direita"), grade="noite")},
 {"texto": "Você é generoso com os cientistas. Nunca reclama dos testes. Quando perguntam por quê, você diz: o que eles aprendem comigo pode ajudar outras pessoas. E esquece que disse isso.",
  "animacao": CINE(lugar("laboratorio", "dia", 0.4, "pan-dir", figuras=[fh(800, "sentado", "feliz"), fig("jaleco", 1150, "falando", "feliz", seed=204)]), close(HM_VELHO, "sorriso", camera="push", luz="esquerda"), grade="frio")},

 CAP(5, "O paciente mais estudado do mundo"),
 {"texto": "Durante cinquenta e cinco anos, mais de cem cientistas te estudam. Nos artigos, você é só duas letras: H. M. O seu nome verdadeiro só é revelado depois da sua morte.",
  "animacao": CINE(texto("H. M.", "o paciente mais estudado da história", 0.5), lugar("universidade", "dia", camera="grua", multidao={"n": 10, "traje": "jaleco", "pose": "parado", "rosto": "neutro"}), grade="frio")},
 {"texto": "Com você, a ciência aprende que a memória de curto prazo e a de longo prazo são coisas separadas. Que lembrar de um fato e aprender um movimento usam partes diferentes do cérebro. Que o hipocampo é a porta de entrada das lembranças.",
  "animacao": CINE(c3("neuronios", ate=0.5), sm("cabeca/regiao", regiao="hipocampo", quando=0.2, cor="ciano", rotulo="A PORTA DE ENTRADA"), grade="frio")},
 {"texto": "E aprende que você também tinha perdido parte do passado: uns onze anos antes da cirurgia ficaram apagados ou embaçados. A memória recente ainda estava sendo gravada quando o gravador foi retirado.",
  "animacao": CINE(close(HM, "neutro", "triste", 0.5, 0.5, "push", "close", "esquerda"), texto("11 ANOS APAGADOS", "antes da cirurgia"), grade="frio")},
 {"texto": "Em dois de dezembro de dois mil e oito, você morre de insuficiência respiratória, num asilo em Connecticut. Tem oitenta e dois anos. Para você, continuava tendo uns vinte e sete.",
  "animacao": CINE(lugar("hospital", "noite", 0.45, "push"), close(HM_VELHO, "cansado", "fechado", 0.6, 0.8, "push", "close", "esquerda"), preto("2 DE DEZEMBRO DE 2008"), grade="noite")},
 {"texto": "Naquela mesma noite, o seu cérebro é retirado e levado de avião para a Califórnia. Um ano depois, ele é fatiado em dois mil quatrocentos e um cortes finos, numa transmissão ao vivo pela internet que quatrocentas mil pessoas assistem.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.45, "push", figuras=[fig("jaleco", 900, "apontando", "neutro", seed=210), fig("jaleco", 1200, "ouvindo", "neutro", seed=211)]), c3("cerebro", ate=0.75), texto("2.401 FATIAS", "ao vivo, para 400 mil pessoas"), grade="sangue")},
 {"texto": "Depois, vem a briga. O cientista que fatiou o seu cérebro e a pesquisadora que te acompanhou por décadas disputam quem manda nele. Um jornalista, neto do próprio Scoville, escreve um livro acusando o laboratório de ter escondido dados. Até morto, você continua no meio de uma disputa que não entende.",
  "animacao": CINE(close(CORKIN, "serio", "raiva", 0.5, 0.45, "push", "close", "direita"), detalhe("carta", 0.75, "push"), lugar("universidade", "noite", camera="pull"), grade="noite")},
 {"texto": "Você, que nunca conseguiu guardar nada, foi guardado para sempre, fatia por fatia.",
  "animacao": CINE(detalhe("cranio", 0.5, "push"), close(HM_VELHO, "sorriso", camera="pull", luz="esquerda"), grade="noite")},

 CAP(6, "E a sua cabeça?"),
 {"texto": "Agora pensa na sua. Tudo o que você viveu hoje, a conversa, o caminho, o gosto do café, está passando neste momento pelo seu hipocampo. À noite, enquanto você dorme, ele repassa o dia e decide o que vira arquivo.",
  "animacao": CINE(sm("cabeca/regiao", 0.6, regiao="hipocampo", quando=0.1, cor="amarelo", rotulo="AGORA, NA SUA CABEÇA"), lugar("cidade", "noite", camera="pull", luz=True), grade="frio")},
 {"texto": "Por isso dormir mal apaga parte do que você aprendeu. Por isso o álcool em excesso dá branco. E por isso a mesma região é uma das primeiras a sofrer no Alzheimer: as lembranças antigas ficam, as novas não entram. Exatamente como aconteceu com Henry.",
  "animacao": CINE(close(HM_VELHO, "neutro", 0.4, camera="push", luz="esquerda"), c3("neuronios", "SONO · ÁLCOOL · ALZHEIMER"), grade="frio")},
 {"texto": "E tem uma coisa curiosa. Mesmo sem lembrar dos fatos, Henry ficava mais à vontade com as pessoas que via sempre, e gostava mais de quem era gentil com ele. O corpo lembrava do que a mente esquecia. Com você acontece o mesmo: você não lembra de cada conversa com um amigo, mas sabe que gosta dele.",
  "animacao": CINE(close(HM_VELHO, "neutro", "sorriso", 0.5, 0.5, "push", "close", "esquerda"), close(CORKIN, "sorriso", camera="push", luz="direita"), grade="dourado")},
 {"texto": "Faz o teste: tenta lembrar o que você almoçou anteontem. Difícil? Agora imagina não lembrar do que almoçou hoje. Nem se almoçou.",
  "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "TESTE", "texto": "O que você almoçou anteontem?", "a": "Lembro", "b": "Não faço ideia"}},
 {"texto": "Pensa.", "animacao": {"tipo": "contagem"}},
 {"texto": "Henry Molaison viveu cinquenta e cinco anos no presente, sem ontem e sem amanhã. E ajudou a explicar como você guarda cada dia da sua vida. Me conta nos comentários: qual é a sua lembrança mais antiga?",
  "animacao": CINE(close(HM, "sorriso", 0.6, camera="push", luz="esquerda", marcas=[marca("livre", "QUAL É A SUA LEMBRANÇA MAIS ANTIGA?", 50, 30)]), close(HM_VELHO, "sorriso", camera="fixa", luz="esquerda"), grade="dourado")},
 {"texto": "No próximo episódio: e se roubassem o seu cérebro depois de morto, e ele passasse quarenta anos num pote de vidro? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Nunca Mais Guardasse Uma Lembrança? (O Caso H.M.)",
 "descricao": "Em 1953, uma cirurgia para tratar epilepsia retirou o hipocampo de Henry Molaison. As crises diminuíram. Mas ele nunca mais conseguiu criar uma lembrança nova: viveu 55 anos achando que tinha 27, cumprimentando as mesmas pessoas como se fosse a primeira vez. Neste episódio da série E se fosse a sua cabeça?, você vive o caso H.M. por dentro e descobre o que ele ensinou sobre a sua própria memória.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Scoville, W. B. e Milner, B. (1957). Loss of recent memory after bilateral hippocampal lesions. Journal of Neurology, Neurosurgery and Psychiatry.\n- Milner, B. (1962). Les troubles de la mémoire accompagnant des lésions hippocampiques bilatérales (o teste do espelho).\n- Corkin, S. (2013). Permanent Present Tense: The Unforgettable Life of the Amnesic Patient, H.M.\n- Annese, J. e colegas (2014). Postmortem examination of patient H.M.'s brain. Nature Communications.\n- Squire, L. R. (2009). The legacy of patient H.M. for neuroscience. Neuron.\n- Dittrich, L. (2016). Patient H.M.: A Story of Memory, Madness, and Family Secrets." + FIM_DESC,
 "tags": ["H.M.", "Henry Molaison", "memória", "hipocampo", "amnésia", "Brenda Milner", "neurociência", "casos reais", "e se você", "psicologia", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "E se você não", "destaque": "lembrasse de nada?", "selo": "CASO REAL"},
}
salvar("013", "E se você nunca mais guardasse uma lembrança?", cenas, "drama2", meta)

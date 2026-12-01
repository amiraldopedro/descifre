import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

# elenco do episódio
GAGE = {"cabelo": "lateral", "barba": "costeleta", "cabeloCor": "#4A3324", "pele": "#E3B48E", "idade": 0.25, "seed": 7}
GAGE_FERIDO = dict(GAGE, sangue=True, suor=True)
GAGE_DEPOIS = dict(GAGE, tapaOlho=True, sangue=False, idade=0.45)
GAGE_VELHO = dict(GAGE, tapaOlho=True, idade=0.7)
HARLOW = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.3, "seed": 40}
WILLIAMS = {"cabelo": "curto", "barba": "bigode", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.65, "seed": 41}
BIGELOW = {"cabelo": "careca", "barba": "costeleta", "cabeloCor": "#8A8A92", "pele": "#F7DCC8", "idade": 0.8, "seed": 42, "oculos": True}
AMIGO = {"cabelo": "baguncado", "barba": "cheia", "cabeloCor": "#7A5233", "pele": "#E3B48E", "idade": 0.4, "seed": 21, "chapeu": "boina"}
MAE = {"cabelo": "coque", "mulher": True, "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.85, "seed": 50}
MACMILLAN = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F7DCC8", "idade": 0.7, "seed": 60, "oculos": True}
DAMASIO = {"cabelo": "longo", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.5, "seed": 61}
ELLIOT = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 62}
f_gage = lambda x, pose="parado", rosto="neutro", **k: fig("campones", x, pose, rosto, seed=7, **k)
f_op = lambda x, pose="parado", rosto="neutro", seed=12, **k: fig("campones", x, pose, rosto, seed=seed, **k)
FERRO = "ferrovia"

cenas = [
 # ---------- abertura fria
 {"texto": "Você está de pé numa pedreira, com uma barra de ferro na mão.", "capitulo": "Abertura",
  "animacao": CINE(lugar(FERRO, "dourado", 0.5, "grua", figuras=[f_gage(1000)]), close(GAGE, "determinado", enquadra="medio", luz="direita", camera="mao"), grade="dourado")},
 {"texto": "Um segundo depois, essa barra atravessa a sua cabeça.", "lofi": "forte",
  "animacao": CINE(close(GAGE, "determinado", "surpresa", 0.3, 0.45, "push", "extremo", "direita", forca=1.6), sm("cabeca/regiao", regiao="frontal-esq", objeto="barra", quando=0.15, flash=True), grade="sangue")},
 {"texto": "E você continua acordado. Conversando.",
  "animacao": CINE(close(GAGE_FERIDO, "cansado", "sorriso", 0.5, camera="mao", enquadra="close", luz="esquerda", fundo="lugar", lugar=FERRO, hora="noite"), grade="noite")},
 {"texto": "Mas a pessoa que levantou daquele chão... já não era você.",
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.55, "pull", figuras=[fig("campones", 640, "falando", "preocupado", seed=21), fig("puritana", 900, "ouvindo", "preocupado", seed=33), f_gage(1360, "apontando", "fechado")]), close(GAGE_DEPOIS, "raiva", enquadra="close", luz="direita", camera="push"), grade="dourado")},
 {"texto": "Esta é a história real do homem que sobreviveu a uma barra de ferro no cérebro. A história que mudou o que a ciência sabe sobre quem você é. E que, durante cento e cinquenta anos, foi contada errado.",
  "animacao": CINE(detalhe("barra", 0.4, "pull"), detalhe("cranio", 0.7, "push"), texto("E SE VOCÊ FOSSE", "PHINEAS GAGE?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 # ---------- cap 1
 CAP(1, "O melhor capataz da ferrovia"),
 {"texto": "Volta um pouco. Você tem vinte e cinco anos. É o ano de mil oitocentos e quarenta e oito, em Cavendish, uma cidadezinha no estado de Vermont, nos Estados Unidos.",
  "local": {"texto": "Cavendish, Vermont", "ano": 1848},
  "animacao": CINE(lugar("vila-puritana", "dia", 0.45, "grua", pessoa="andando"), close(GAGE, "neutro", "sorriso", 0.6, camera="push", luz="esquerda", marcas=[marca("nome", "PHINEAS GAGE", 8, 34), marca("idade", "25 ANOS", 8, 44)]), grade="dourado")},
 {"texto": "Você chefia uma turma que abre caminho na rocha para uma estrada de ferro. Os Estados Unidos estão enlouquecidos por trens. Cada cidade quer a sua estação, e cada estrada precisa atravessar morros, rios e pedreiras.",
  "animacao": CINE(lugar(FERRO, "dourado", 0.5, "pan-dir", figuras=[f_gage(1000, "apontando"), f_op(500, "andando", seed=12, fundo=0.3), f_op(760, "parado", seed=13, fundo=0.5)]), lugar("cidade", "dia", camera="push", luz=True), grade="dourado")},
 {"texto": "Quem sabe explodir rocha com segurança vale ouro. E você sabe. Os seus chefes dizem que você é o capataz mais eficiente e capaz da empresa.",
  "animacao": CINE(medio({"traje": "campones", "pose": "apontando", "rosto": "neutro", "seed": 7}, FERRO, "dourado", 0.5, "push", "esquerda"), texto("“O MAIS EFICIENTE E CAPAZ”", "seus chefes, segundo o médico John Harlow"), grade="dourado")},
 {"texto": "O médico que vai cuidar de você descreveu como você era: equilibrado, esperto, enérgico, persistente. Um homem de negócios astuto.",
  "animacao": CINE(close(HARLOW, "neutro", "determinado", 0.4, 0.5, "push", "close", "direita", marcas=[marca("nome", "DR. JOHN HARLOW", 8, 36)]), close(GAGE, "sorriso", enquadra="medio", luz="esquerda", camera="pull"), grade="noite")},
 {"texto": "Os homens da sua turma, a maioria imigrantes irlandeses, te respeitam. Você é firme, mas justo. Ninguém lembra de ter ouvido você levantar a voz à toa.",
  "animacao": CINE(lugar(FERRO, "dourado", 0.5, "pan-esq", figuras=[f_gage(700, "falando"), f_op(1000, "ouvindo", seed=21), f_op(1260, "ouvindo", seed=12)]), close(AMIGO, "neutro", "sorriso", 0.5, camera="mao", luz="direita"), grade="dourado")},
 {"texto": "O trabalho é perigoso. Você faz um furo fundo na rocha, enche de pólvora, coloca um pavio, cobre com areia e soca tudo com uma barra de ferro. Depois acende o pavio e corre.",
  "animacao": CINE(lugar(FERRO, "dia", 0.3, "push", figuras=[f_gage(1180, "parado")]), detalhe("barra", 0.6, "pan-dir"), lugar(FERRO, "dia", camera="pull", figuras=[f_gage(500, "andando", "assustado"), f_op(300, "andando", "assustado", seed=12, fundo=0.3)]), grade="dourado")},
 {"texto": "A areia é a parte mais importante. Ela fica entre o ferro e a pólvora. Sem ela, uma faísca do ferro batendo na pedra pode explodir tudo na sua cara.",
  "animacao": CINE(detalhe("barra", 0.5, "push", forca=1.4), close(GAGE, "serio", "determinado", 0.5, camera="mao", luz="esquerda", enquadra="extremo"), grade="noite")},
 {"texto": "A sua barra foi feita sob medida por um ferreiro: um metro e dez de comprimento, três centímetros de grossura e seis quilos. Numa das pontas, ela afina como uma lança. Ela é lisa e brilhante de tanto uso.",
  "animacao": CINE(detalhe("barra", 0.6, "pan-esq", marcas=[marca("livre", "1,10 M · 6 KG", 62, 70)]), close(GAGE, "sorriso", enquadra="medio", luz="direita", camera="push"), grade="noite")},

 # ---------- cap 2
 CAP(2, "Quatro e meia da tarde"),
 {"texto": "Treze de setembro de mil oitocentos e quarenta e oito, quatro e meia da tarde. Você está socando a pólvora de mais um furo. Alguém da turma te chama. Você vira a cabeça por um segundo.",
  "animacao": CINE(lugar(FERRO, "dourado", 0.28, "grua", figuras=[f_gage(1180)], marcas=[marca("data", "13 DE SETEMBRO DE 1848 · 16H30", 6, 22)]), detalhe("barra", 0.45, "push"), medio({"traje": "campones", "pose": "apontando", "rosto": "neutro", "seed": 12}, FERRO, "dourado", 0.68, "pan-dir", "esquerda"), close(GAGE, "determinado", "surpresa", 0.45, camera="mao", luz="direita"), grade="dourado")},
 {"texto": "Ninguém sabe ao certo o que aconteceu naquele segundo. A versão mais aceita: a areia ainda não tinha sido colocada. O ferro raspa na pedra, solta uma faísca... e a pólvora explode.", "sons": [{"som": "boom_forte", "t": 7.2}],
  "animacao": CINE(close(GAGE, "surpresa", 0.35, camera="push", enquadra="extremo", luz="direita", forca=1.6), detalhe("barra", 0.7, "push", forca=1.8), preto(), grade="sangue")},
 {"texto": "A barra entra embaixo do seu olho esquerdo, atravessa a parte da frente do seu cérebro e sai pelo topo da cabeça. Ela voa longe e cai a mais de vinte metros dali, suja de sangue e de cérebro.",
  "animacao": CINE(sm("cabeca/regiao", 0.6, regiao="frontal-esq", objeto="barra", quando=0.3, rotulo="LOBO FRONTAL", flash=True), lugar(FERRO, "dourado", camera="pull", forca=1.5), grade="sangue")},
 {"texto": "Você cai de costas. O corpo treme. Os homens correm até você, certos de que você morreu. E, em poucos minutos... você fala.",
  "animacao": CINE(close(GAGE_FERIDO, "dor", "cansado", 0.6, 0.45, "tilt", "close", "esquerda"), lugar(FERRO, "noite", 0.75, "pull", figuras=[f_op(700, "andando", "assustado", seed=21), f_op(1000, "assustado", "grito", seed=12, fundo=0.2)]), close(GAGE_FERIDO, "cansado", "sorriso", 0.55, camera="mao", enquadra="medio", luz="esquerda", fundo="lugar", lugar=FERRO, hora="noite"), grade="noite")},
 {"texto": "Seus homens te colocam numa carroça de bois. Você vai sentado, conversando, até a pensão onde mora, mais de um quilômetro dali. E sobe os degraus da varanda quase sozinho.",
  "animacao": CINE(lugar(FERRO, "noite", 0.5, "pan-esq", figuras=[f_gage(400, "sentado", "preocupado", fundo=0.25), f_op(820, "andando", "preocupado", seed=21, fundo=0.1)]), lugar("vila-puritana", "noite", camera="push", figuras=[f_gage(960, "andando", "preocupado")]), grade="noite")},
 {"texto": "Você se senta numa cadeira na varanda e espera o médico. Uns trinta minutos depois, chega o doutor Edward Williams. Você mostra a cabeça e diz, com calma: doutor, aqui tem trabalho suficiente para o senhor.",
  "animacao": CINE(detalhe("relogio", 0.3, "push"), close(WILLIAMS, "neutro", "surpresa", 0.55, 0.6, "push", "close", "direita", marcas=[marca("nome", "DR. EDWARD WILLIAMS", 8, 36)]), close(GAGE_FERIDO, "cansado", "sorriso", 0.4, camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "O médico não acredita na história da barra. Acha que você está confuso. Até que você se levanta e vomita, e o esforço empurra pedaços de cérebro para fora. Ele escreveu depois que dava para ver o seu cérebro pulsando pelo buraco no alto da cabeça.",
  "animacao": CINE(close(WILLIAMS, "serio", "medo", 0.45, 0.5, "push", "close", "direita"), sm("cabeca/regiao", regiao="frontal-esq", quando=0.2, cor="vermelho", giro=0.5), grade="sangue")},
 {"texto": "Enquanto isso, na pedreira, os seus homens encontram a barra. Ela está coberta de sangue e de algo gorduroso. Eles lavam o ferro num riacho. Um dia, ele vai voltar para as suas mãos.",
  "animacao": CINE(lugar(FERRO, "noite", 0.45, "pan-dir", figuras=[f_op(600, "andando", "preocupado", seed=12), f_op(900, "apontando", "assustado", seed=21)]), detalhe("barra", camera="pull"), grade="noite")},

 # ---------- cap 3
 CAP(3, "Ele não passa desta noite"),
 {"texto": "Por volta das seis da tarde, chega o médico que vai mudar a sua vida: John Harlow, de vinte e nove anos. Ele raspa a sua cabeça, tira lascas de osso, empurra de volta os pedaços de crânio que ainda estão presos e fecha o que dá.",
  "animacao": CINE(lugar("vila-puritana", "noite", 0.3, "push", figuras=[fig("medico", 960, "andando", "preocupado", seed=40)]), close(HARLOW, "determinado", 0.6, camera="mao", luz="esquerda", marcas=[marca("nome", "DR. JOHN HARLOW", 8, 36), marca("idade", "29 ANOS", 8, 46)]), close(GAGE_FERIDO, "dor", "fechado", 0.5, camera="push", enquadra="extremo", luz="esquerda"), grade="noite")},
 {"texto": "Na cidade, ninguém acha que você sobrevive. Um marceneiro já tira as suas medidas para o caixão. Ele fica pronto, encostado num canto, esperando.",
  "animacao": CINE(lugar("vila-puritana", "noite", 0.4, "pull", figuras=[fig("campones", 700, "falando", "preocupado", seed=70), fig("puritana", 1000, "ouvindo", "assustado", seed=71)]), detalhe("caixao", camera="push", forca=1.3), grade="noite")},
 {"texto": "Nos dias seguintes, a ferida infecciona. Você delira. Pede as calças para sair de casa. Fala de negócios que não existem. Depois, entra em coma.",
  "animacao": CINE(close(GAGE_FERIDO, "medo", "grito", 0.3, 0.45, "mao", "close", "direita", forca=1.5), c3("tunel", ate=0.75), close(GAGE_FERIDO, "fechado", camera="pull", luz="direita"), grade="sangue")},
 {"texto": "Harlow faz uma coisa ousada para a época: abre um abscesso embaixo do seu olho e drena o pus. E mantém a sua cabeça elevada, para a ferida escorrer. Contra tudo, você melhora.",
  "animacao": CINE(close(HARLOW, "determinado", 0.45, camera="push", luz="esquerda", enquadra="medio"), lugar("hospital", "dourado", camera="pull"), grade="dourado")},
 {"texto": "Dez semanas depois, você volta para a casa dos seus pais, em New Hampshire. Perdeu a visão do olho esquerdo, e ficou com uma cicatriz funda na testa. O resto funciona: você anda, fala, lembra das pessoas, faz contas.",
  "animacao": CINE(lugar("vila-puritana", "dia", 0.4, "grua", figuras=[f_gage(960, "andando")]), close(GAGE_DEPOIS, "neutro", "sorriso", 0.5, camera="push", luz="direita", marcas=[marca("livre", "10 SEMANAS DEPOIS", 62, 30)]), grade="dourado")},
 {"texto": "Harlow publica o seu caso numa revista médica de Boston. E muitos médicos simplesmente não acreditam. Um homem com um buraco desses no cérebro, vivo? Só pode ser exagero de médico do interior.",
  "animacao": {"tipo": "documento", "titulo": "Passage of an iron rod through the head", "autor": "J. M. Harlow", "ano": 1848, "trecho": "The patient was thrown upon his back by the explosion, and gave a few convulsive motions of the extremities, but spoke in a few minutes.", "destaque": "spoke in a few minutes"}},
 {"texto": "Então, no ano seguinte, você vai até Boston. Um professor da Universidade Harvard, Henry Bigelow, te examina pessoalmente, mede a barra, apalpa o crânio. E escreve: o caso não tem paralelo na história da cirurgia.", "local": {"texto": "Boston, Massachusetts", "ano": 1849},
  "animacao": CINE(lugar("universidade", "dia", 0.35, "push", figuras=[fig("medico", 760, "apontando", "preocupado", seed=42), f_gage(1160)]), close(BIGELOW, "serio", "surpresa", 0.5, 0.7, "push", "close", "esquerda", marcas=[marca("nome", "PROF. HENRY BIGELOW", 8, 36)]), texto("“SEM PARALELO NA HISTÓRIA DA CIRURGIA”", "Henry Bigelow, Harvard, 1850"), grade="dourado")},
 {"texto": "Parece um milagre. Mas é aqui que a história fica estranha.", "lofi": "forte",
  "animacao": CINE(close(GAGE_DEPOIS, "sorriso", "serio", 0.4, camera="push", enquadra="extremo", luz="direita", forca=1.4), grade="sangue")},

 # ---------- cap 4
 CAP(4, "Gage não é mais Gage"),
 {"texto": "Você tenta voltar para o seu posto de capataz. E a empresa não te aceita de volta.",
  "animacao": CINE(lugar(FERRO, "dia", 0.5, "push", figuras=[f_gage(960, "parado", "fechado")]), close(GAGE_DEPOIS, "neutro", "raiva", 0.45, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Os seus amigos dizem que você agora é impaciente, teimoso, solta palavrões o tempo todo. Faz mil planos e abandona todos. Que virou uma criança no corpo de um homem forte.",
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.35, "pan-dir", figuras=[fig("campones", 640, "falando", "preocupado", seed=21), fig("puritana", 900, "ouvindo", "preocupado", seed=33), f_gage(1360, "apontando", "fechado")]), close(AMIGO, "triste", 0.65, camera="push", luz="direita"), close(GAGE_DEPOIS, "raiva", "grito", 0.5, camera="mao", luz="esquerda", forca=1.4), grade="dourado")},
 {"texto": "Vinte anos depois, o doutor Harlow escreveu o retrato que ficou famoso. Instável. Sem respeito pelos outros. Impaciente com qualquer conselho que contrarie a sua vontade. Teimoso e, ao mesmo tempo, indeciso. E a frase final: segundo os seus amigos, você não era mais o Gage.",
  "animacao": CINE(close(dict(HARLOW, idade=0.7), "serio", 0.4, camera="push", luz="esquerda", marcas=[marca("livre", "20 ANOS DEPOIS", 62, 30)]), detalhe("carta", 0.75, "push"), texto("“ELE NÃO ERA MAIS O GAGE”", "John Harlow, 1868"), grade="noite")},
 {"texto": "A sua memória continuava ali. A sua inteligência também. O que a barra levou foi outra coisa: o freio.",
  "animacao": CINE(close(GAGE_DEPOIS, "neutro", 0.5, camera="push", enquadra="extremo", luz="direita"), c3("cabeca"), grade="frio")},
 {"texto": "E é aqui que eu entro. A parte da frente do seu cérebro, atrás da testa, funciona como o freio de um carro. Ela segura o impulso, pensa no amanhã e pesa o que os outros vão sentir.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "frontal", "quando": 0.2, "rotulo": "CÓRTEX PRÉ-FRONTAL", "cor": "amarelo"}}},
 {"texto": "Sem esse freio, a vontade sai direto pela boca. Você continua sabendo o que é certo. Só não consegue mais esperar.",
  "animacao": CINE(close(GAGE_DEPOIS, "raiva", "triste", 0.6, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Na época, uma pseudociência estava na moda: a frenologia. Ela dizia que o caráter de uma pessoa podia ser lido pelos calombos do crânio. E os frenólogos adoraram o seu caso.",
  "animacao": {"tipo": "documento", "titulo": "Phrenological chart", "autor": "Frenologia, século 19", "ano": 1848, "trecho": "Veneration. Benevolence. Firmness. Each faculty of the mind has its organ in the brain.", "destaque": "its organ in the brain"}},
 {"texto": "Segundo eles, a barra tinha destruído o seu órgão da veneração e o da bondade. Por isso você teria ficado grosso. A explicação estava errada. Mas a pergunta era boa: será que cada parte do cérebro faz uma coisa diferente?",
  "animacao": CINE(detalhe("cranio", 0.5, "pan-esq"), c3("cerebro", ate=None), grade="frio")},

 # ---------- cap 5
 CAP(5, "O que inventaram sobre você"),
 {"texto": "E aí começa a segunda tragédia da sua vida: a das histórias inventadas. Durante mais de cem anos, livros e aulas de psicologia disseram que você virou um bêbado, um mentiroso, um homem que batia na família, um vagabundo de circo.",
  "animacao": CINE(lugar("universidade", "noite", 0.3, "push", figuras=[fig("jaleco", 760, "apontando", "neutro", seed=80), fig("estudante", 1100, "sentado", "neutro", seed=81), fig("estudante", 1300, "sentado", "neutro", seed=82)]), close(GAGE_DEPOIS, "neutro", "triste", 0.4, 0.65, "push", "close", "direita"), texto("BÊBADO · MENTIROSO · VIOLENTO · VAGABUNDO", "o que os livros disseram"), grade="noite")},
 {"texto": "O pesquisador australiano Malcolm Macmillan passou décadas atrás de documentos sobre você. E não encontrou nenhuma prova de nada disso.",
  "animacao": CINE(close(MACMILLAN, "serio", "determinado", 0.5, 0.55, "push", "close", "esquerda", marcas=[marca("nome", "MALCOLM MACMILLAN", 8, 36), marca("livre", "PSICÓLOGO · AUSTRÁLIA", 8, 46)]), detalhe("carta", camera="pull"), grade="frio")},
 {"texto": "Diz a lenda que você se exibiu no museu de curiosidades de P. T. Barnum, em Nova York, com a sua barra. Pode ser verdade. Mas ninguém achou um único documento que confirme.",
  "animacao": CINE(lugar("cidade", "noite", 0.5, "grua", luz=True, pessoa="parada"), medio({"traje": "campones", "pose": "apontando", "rosto": "neutro", "seed": 7}, "cidade", "noite", camera="push", lado="direita", luz=True), grade="noite")},
 {"texto": "Cada autor foi aumentando um pouco a história, porque uma tragédia completa vende mais. Esse é um aviso para quem estuda a mente: até um caso famoso pode virar fofoca científica.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(GAGE_DEPOIS, "triste", "serio", 0.5, camera="pull", luz="direita", enquadra="medio"), grade="noite")},

 # ---------- cap 6
 CAP(6, "Você e a sua barra"),
 {"texto": "O que se sabe com segurança é isto. Sem emprego, você trabalha um tempo num estábulo, em New Hampshire. Cuida de cavalos. E a barra vai com você para todo lugar.",
  "animacao": CINE(lugar("vila-puritana", "dia", 0.5, "pan-dir", figuras=[f_gage(960)]), detalhe("barra", camera="push"), grade="dourado")},
 {"texto": "Em mil oitocentos e cinquenta e dois, você faz algo que ninguém espera. Aceita um convite e vai para o Chile, ajudar a montar uma linha de diligências. E passa uns sete anos dirigindo carruagens de seis cavalos na estrada entre Valparaíso e Santiago. São mais de cento e cinquenta quilômetros, por montanhas, em um dia.", "local": {"texto": "Valparaíso, Chile", "ano": 1852},
  "animacao": CINE(texto("CHILE", "1852", ate=0.15), lugar("vila-puritana", "dourado", 0.6, "grua", pessoa="andando"), close(GAGE_DEPOIS, "determinado", camera="mao", luz="direita", enquadra="medio"), grade="dourado")},
 {"texto": "Pensa no que isso exige: acordar de madrugada, preparar os cavalos, decorar cada curva, cobrar passagem e ser educado com os passageiros. Não parece o homem sem freio que os livros descreveram.",
  "animacao": CINE(detalhe("relogio", 0.3, "push"), lugar("vila-puritana", "noite", 0.65, "pan-esq", figuras=[f_gage(900, "falando", "feliz"), fig("anos30mulher", 1200, "ouvindo", "feliz", seed=90)]), close(GAGE_DEPOIS, "sorriso", camera="push", luz="esquerda"), grade="noite")},
 {"texto": "Por isso, muitos pesquisadores hoje acham que você se recuperou em boa parte. Que a rotina organizada do trabalho te ajudou a reaprender o controle. Que o cérebro, aos poucos, montou outro freio.",
  "animacao": CINE(c3("neuronios", "PLASTICIDADE", 0.6), sm("cabeca/regiao", regiao="frontal", quando=0.2, cor="ciano", rotulo="OUTRO FREIO"), grade="frio")},
 {"texto": "E existe uma prova surpreendente. Em dois mil e nove, um casal de colecionadores percebeu que um retrato antigo que eles tinham não mostrava um baleeiro segurando um arpão. Era você. Um homem bem vestido, com um olho fechado, segurando a sua barra.",
  "animacao": CINE(preto("2009", 0.15), close(GAGE_DEPOIS, "determinado", 0.7, camera="pull", enquadra="medio", luz="esquerda", forca=1.3, marcas=[marca("livre", "O RETRATO · c. 1850", 62, 30)]), detalhe("barra", camera="fixa"), grade="dourado")},
 {"texto": "No retrato, você não parece um homem destruído. Parece orgulhoso. Firme. Como alguém que sobreviveu e sabe disso.",
  "animacao": CINE(close(GAGE_DEPOIS, "determinado", "sorriso", 0.55, camera="push", enquadra="close", luz="esquerda", forca=0.8), grade="dourado")},
 {"texto": "Mas a saúde não aguenta. Em mil oitocentos e cinquenta e nove, doente, você vai morar com a sua mãe e a sua irmã, em San Francisco. Trabalha um pouco numa fazenda.", "local": {"texto": "San Francisco, Califórnia", "ano": 1859},
  "animacao": CINE(lugar("vila-puritana", "noite", 0.5, "push", figuras=[fig("camponesa", 760, "ouvindo", "preocupado", seed=50), f_gage(1100, "andando", "preocupado")]), close(MAE, "triste", camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "Em fevereiro de mil oitocentos e sessenta começam as convulsões. Primeiro, de vez em quando. Depois, uma atrás da outra. No dia vinte e um de maio, você morre. Tem trinta e seis anos.",
  "animacao": CINE(close(GAGE_VELHO, "cansado", "dor", 0.3, 0.45, "mao", "close", "direita", forca=1.6), close(MAE, "medo", "triste", 0.5, 0.75, "push", "close", "esquerda"), preto("21 DE MAIO DE 1860"), grade="sangue")},
 {"texto": "Hoje se acredita que as convulsões vieram da cicatriz deixada pela barra no seu cérebro. O ferro levou doze anos para terminar o que começou.",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "frontal-esq", "quando": 0.3, "rotulo": "A CICATRIZ"}}},
 {"texto": "Sete anos depois, o doutor Harlow descobre que você morreu e escreve para a sua família. Ele pede uma coisa macabra: o seu crânio. O corpo é desenterrado. E o crânio e a barra vão parar nas mãos dele.",
  "animacao": CINE(close(dict(HARLOW, idade=0.7), "serio", 0.3, camera="push", luz="esquerda"), detalhe("carta", 0.5, "push"), lugar("vila-puritana", "noite", 0.75, "pull", figuras=[fig("campones", 800, "andando", "fechado", seed=70), fig("campones", 1100, "andando", "fechado", seed=71)]), detalhe("cranio", camera="push", flash=True), grade="noite")},
 {"texto": "Hoje, os dois estão lado a lado num museu da Universidade Harvard, em Boston. Na barra, ainda dá para ler a inscrição gravada contando o acidente. E qualquer pessoa pode ir lá e ver o buraco no seu crânio.",
  "animacao": CINE(lugar("universidade", "dia", 0.4, "grua"), detalhe("cranio", 0.7, "pan-dir"), detalhe("barra", camera="push"), grade="dourado")},

 # ---------- cap 7
 CAP(7, "E a sua cabeça?"),
 {"texto": "A sua história virou a mais famosa da neurociência. Ela ajudou a mostrar que o cérebro não é uma peça só. Cada parte tem um papel. E a personalidade mora em algum lugar.",
  "animacao": CINE(c3("cerebro", ate=0.5), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="ciano"), grade="frio")},
 {"texto": "Em mil novecentos e noventa e quatro, a neurocientista Hanna Damásio usou fotos e medidas do seu crânio para refazer no computador o caminho da barra. Ela atingiu justamente a área que nos ajuda a tomar decisões sobre outras pessoas.",
  "animacao": CINE(close(DAMASIO, "determinado", 0.4, camera="push", luz="esquerda", marcas=[marca("nome", "HANNA DAMÁSIO", 8, 36), marca("livre", "NEUROCIENTISTA · 1994", 8, 46)]), sm("cabeca/regiao", regiao="frontal", objeto="barra", quando=0.25, rotulo="DECISÕES SOCIAIS", cor="ciano"), grade="frio")},
 {"texto": "Em dois mil e doze, outro grupo foi mais longe e mapeou os fios que a barra cortou. A estimativa: ela destruiu cerca de onze por cento das fibras de ligação do seu cérebro, os cabos que conectam a frente com o resto.",
  "animacao": CINE(c3("neuronios", "11% DAS LIGAÇÕES"), grade="frio")},
 {"texto": "E existe um caso moderno parecido com o seu. O marido de Hanna, o neurologista António Damásio, atendeu um homem que ele chamou de Elliot. Elliot teve um tumor removido da mesma região. Depois da cirurgia, passava em todos os testes de inteligência.",
  "animacao": CINE(lugar("hospital", "dia", 0.35, "push", figuras=[fig("medico", 760, "falando", "neutro", seed=63), fig("comum", 1100, "sentado", "neutro", seed=62)]), close(ELLIOT, "neutro", camera="push", luz="direita", marcas=[marca("nome", "“ELLIOT”", 8, 36)]), grade="dia" if False else "frio")},
 {"texto": "Mas Elliot não conseguia mais decidir. Podia passar meia hora pesando prós e contras só para escolher o dia de uma consulta. Perdeu o emprego, o casamento e as economias com decisões ruins.",
  "animacao": CINE(detalhe("relogio", 0.35, "push"), close(ELLIOT, "neutro", "cansado", 0.5, camera="mao", luz="direita", enquadra="extremo"), grade="frio")},
 {"texto": "A conclusão de Damásio virou uma ideia famosa: a emoção não atrapalha a razão. Ela é o que faz a razão funcionar. Sem sentir, você não consegue escolher.",
  "animacao": CINE(texto("A EMOÇÃO FAZ A RAZÃO FUNCIONAR", "António Damásio, O Erro de Descartes", 0.6), c3("cabeca"), grade="frio")},
 {"texto": "Então, da próxima vez que você engolir uma resposta atravessada, ou esperar em vez de explodir, lembra: é essa parte da sua cabeça trabalhando. A parte que uma barra de ferro tirou de Phineas Gage.",
  "animacao": CINE(close(GAGE_DEPOIS, "serio", "sorriso", 0.6, 0.6, "push", "close", "esquerda"), detalhe("barra", camera="pull"), grade="dourado")},
 {"texto": "E me conta nos comentários: você decide mais com a razão ou com o instinto?", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Você decide mais com...", "a": "A razão", "b": "O instinto"}},
 {"texto": "No próximo episódio: e se você fosse Nikola Tesla, e visse máquinas inteiras funcionando dentro da sua cabeça? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Uma Barra de Ferro Atravessasse a Sua Cabeça? (Phineas Gage)",
 "descricao": "Em 1848, uma barra de ferro de 6 quilos atravessou a cabeça de Phineas Gage. Ele sobreviveu, conversou com o médico minutos depois... e virou outra pessoa. Neste episódio da série E se fosse a sua cabeça?, você vive a história de dentro: o acidente, o médico que salvou a sua vida, os mitos que inventaram sobre você por cem anos, os anos no Chile, o retrato descoberto em 2009 e o que a barra revelou sobre o seu próprio cérebro.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Harlow, J. M. (1848). Passage of an iron rod through the head. Boston Medical and Surgical Journal.\n- Bigelow, H. J. (1850). Dr. Harlow's case of recovery from the passage of an iron bar through the head. American Journal of the Medical Sciences.\n- Harlow, J. M. (1868). Recovery from the passage of an iron bar through the head. Publications of the Massachusetts Medical Society.\n- Macmillan, M. (2000). An Odd Kind of Fame: Stories of Phineas Gage. MIT Press.\n- Macmillan, M. e Lena, M. L. (2010). Rehabilitating Phineas Gage. Neuropsychological Rehabilitation.\n- Wilgus, J. e Wilgus, B. (2009). Face to face with Phineas Gage. Journal of the History of the Neurosciences.\n- Damasio, H. e colegas (1994). The return of Phineas Gage. Science.\n- Damasio, A. (1994). O Erro de Descartes.\n- Van Horn, J. D. e colegas (2012). Mapping connectivity damage in the case of Phineas Gage. PLoS ONE.\n- Warren Anatomical Museum, Harvard Medical School." + FIM_DESC,
 "tags": ["Phineas Gage", "barra de ferro na cabeça", "lobo frontal", "córtex pré-frontal", "neurociência", "história da medicina", "casos médicos reais", "e se você fosse", "psicologia", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "E se fosse a", "destaque": "sua cabeça?", "selo": "CASO REAL"},
}
salvar("010", "E se você fosse Phineas Gage?", cenas, "drama1", meta)

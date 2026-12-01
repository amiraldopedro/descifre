import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

KH = {"cabelo": "baguncado", "barba": "nenhuma", "cabeloCor": "#7A5233", "pele": "#F7DCC8", "idade": 0.1, "seed": 401}
KH_DEPOIS = dict(KH, cabelo="repartido", idade=0.2)
SAPATEIRO = {"cabelo": "curto", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#E3B48E", "idade": 0.5, "seed": 402, "chapeu": "boina"}
DAUMER = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.35, "seed": 403, "oculos": True}
FEUERBACH = {"cabelo": "careca", "barba": "costeleta", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.75, "seed": 404}
STANHOPE = {"cabelo": "repartido", "barba": "costeleta", "cabeloCor": "#8A8A92", "pele": "#F7DCC8", "idade": 0.6, "seed": 405}
MEYER = {"cabelo": "curto", "barba": "bigode", "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.5, "seed": 406}
POLICIA = {"cabelo": "curto", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 407, "chapeu": "capotain"}
GENIE_PESQ = {"cabelo": "longo", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.4, "seed": 408}
fk = lambda x, pose="parado", rosto="neutro", **k: fig("campones", x, pose, rosto, seed=401, **k)

cenas = [
 {"texto": "Você tem dezesseis anos. Está de pé numa praça, numa cidade que nunca viu, com uma carta na mão.", "capitulo": "Abertura",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "grua", figuras=[fk(960, "parado", "assustado")]), close(KH, "medo", camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Você só sabe dizer uma frase. Não sabe comer pão. Não sabe o que é uma escada. A luz do sol dói.",
  "animacao": CINE(close(KH, "medo", "dor", 0.5, 0.5, "push", "extremo", "esquerda"), detalhe("carta", camera="push"), grade="dourado")},
 {"texto": "Porque, até ontem, você passou a vida inteira trancado num buraco escuro, sem ver um único rosto humano.", "lofi": "forte",
  "animacao": CINE(preto(ate=0.4), close(KH, "neutro", 0.7, camera="push", luz="direita", enquadra="close"), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="vermelho"), grade="noite")},
 {"texto": "Esta é a história real de Kaspar Hauser, o menino que apareceu do nada. E do que acontece com um cérebro que cresce sem gente, sem luz e sem palavras.",
  "animacao": CINE(detalhe("carta", 0.4, "pull"), texto("E SE VOCÊ FOSSE CRIADO", "NO ESCURO ATÉ OS 16?"), grade="noite")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O menino da praça"),
 {"texto": "Vinte e seis de maio de mil oitocentos e vinte e oito. Segunda-feira de Pentecostes, em Nuremberg, na Alemanha. Um sapateiro vê um rapaz parado numa praça, cambaleando, vestido com roupas de camponês que não são dele.", "local": {"texto": "Nuremberg, Alemanha", "ano": 1828},
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.4, "grua", figuras=[fk(960, "parado", "assustado"), fig("campones", 500, "andando", "neutro", seed=402, fundo=0.2)]), close(SAPATEIRO, "neutro", "surpresa", 0.5, camera="push", luz="direita"), close(KH, "medo", camera="mao", luz="esquerda", marcas=[marca("data", "26 DE MAIO DE 1828", 8, 36)]), grade="dourado")},
 {"texto": "Você estende uma carta. Está endereçada ao capitão da cavalaria. Dentro, alguém escreveu que você foi entregue a ele quando bebê, que nunca saiu de casa, e que agora quer ser soldado como o pai.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(SAPATEIRO, "serio", camera="push", luz="direita", enquadra="medio"), grade="dourado")},
 {"texto": "O sapateiro te leva até o capitão. Você só repete uma frase, como um papagaio: quero ser cavaleiro como meu pai foi. E outra palavra: cavalo. A tudo que te mostram, você diz: cavalo.",
  "animacao": CINE(lugar("governo", "dia", 0.4, "push", figuras=[fk(800, "parado", "assustado"), fig("campones", 1100, "apontando", "neutro", seed=402)]), close(KH, "neutro", 0.7, camera="mao", luz="esquerda"), texto("“QUERO SER CAVALEIRO COMO MEU PAI FOI”", "a única frase"), grade="dourado")},
 {"texto": "Você recusa a carne e a cerveja. Vomita. Só aceita pão e água. Quando te dão um espelho, você olha atrás dele, procurando a pessoa. Quando acendem uma vela, você tenta pegar a chama com a mão.",
  "animacao": CINE(close(KH, "surpresa", 0.3, camera="push", luz="direita"), detalhe("lampiao", 0.6, "push"), close(KH, "surpresa", "dor", 0.4, camera="mao", luz="direita", flash=True), grade="noite")},
 {"texto": "Pedem para você escrever. E você escreve, com letra de criança, um nome: Kaspar Hauser.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), texto("KASPAR HAUSER"), grade="noite")},
 {"texto": "A polícia não sabe o que fazer e te tranca numa torre. Um carcereiro te observa por um buraco na porta. Você fica sentado no chão, horas, sem se mexer, sem se entediar. Como quem sempre viveu assim.",
  "animacao": CINE(close(POLICIA, "serio", 0.3, camera="push", luz="esquerda"), lugar("corredor", "noite", 0.65, "push"), close(KH, "neutro", camera="fixa", luz="esquerda", enquadra="medio"), grade="noite")},

 CAP(2, "O buraco"),
 {"texto": "Aos poucos, você aprende palavras. E, com elas, conta de onde veio. Você diz que viveu numa cela pequena, onde não dava para ficar de pé. Sem janela. Chão de terra, um cobertor de palha.",
  "animacao": CINE(close(KH_DEPOIS, "neutro", "triste", 0.5, 0.45, "push", "close", "esquerda"), preto("UMA CELA ONDE NÃO DAVA PARA FICAR DE PÉ"), grade="noite")},
 {"texto": "Toda manhã, ao acordar, havia pão e água ao seu lado. Às vezes a água tinha um gosto amargo, e você dormia pesado. Quando acordava, estava limpo, com as unhas cortadas e o cabelo aparado. Nunca viu quem fazia isso.",
  "animacao": CINE(detalhe("relogio", 0.3, "push"), close(KH_DEPOIS, "cansado", "fechado", 0.5, 0.7, "mao", "close", "esquerda"), preto(), grade="noite")},
 {"texto": "Os seus brinquedos eram dois cavalinhos de madeira e um cachorro. Você brincava com eles no escuro, e enfeitava os cavalos com fitas. Não sabia que existiam outras pessoas. Não sabia que existia o dia.",
  "animacao": CINE(close(KH_DEPOIS, "neutro", "sorriso", 0.5, 0.6, "push", "close", "direita"), texto("DOIS CAVALINHOS DE MADEIRA", "os únicos amigos"), grade="noite")},
 {"texto": "Um dia, um homem apareceu. Você nunca viu o rosto dele. Ele te ensinou a escrever o nome, te fez decorar a frase do cavaleiro, te colocou de pé pela primeira vez, e te carregou por um caminho longo até a praça. E sumiu.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.5, "pan-dir", figuras=[fig("puritano", 800, "andando", "fechado", seed=410), fk(1050, "andando", "assustado")]), close(KH_DEPOIS, "medo", camera="mao", luz="direita"), grade="noite")},
 {"texto": "Deixa eu entrar aqui. O seu cérebro nasce esperando o mundo. Esperando luz para montar a visão, vozes para montar a linguagem, rostos para montar a emoção. Existem janelas de tempo para isso. Quando a janela fecha sem o mundo ter entrado, uma parte nunca se monta direito.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "visual", "quando": 0.2, "rotulo": "JANELAS DO DESENVOLVIMENTO", "cor": "amarelo"}}},

 {"texto": "Na prisão, as primeiras pessoas que te visitam notam coisas estranhas. Os seus pés são macios como os de um bebê, sem calo nenhum. Você anda como quem aprendeu ontem. E tem uma marca de vacina no braço, coisa que, naquela época, só as famílias ricas faziam.",
  "animacao": CINE(close(POLICIA, "neutro", "surpresa", 0.5, 0.4, "push", "close", "direita"), close(KH, "neutro", 0.7, camera="mao", luz="esquerda", enquadra="medio"), texto("UMA MARCA DE VACINA", "coisa de família rica"), grade="noite")},
 CAP(3, "O menino que virou experimento"),
 {"texto": "A cidade inteira quer te ver. Nuremberg te declara filho adotivo da cidade. Um professor chamado Georg Daumer te leva para casa, para te educar. E te observa como um cientista observa um bicho raro.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.4, "grua", multidao={"n": 10, "traje": "campones", "pose": "apontando", "rosto": "feliz"}), close(DAUMER, "determinado", "sorriso", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "GEORG DAUMER", 8, 36), marca("livre", "PROFESSOR", 8, 46)]), grade="dourado")},
 {"texto": "Daumer anota tudo. Você enxerga no escuro como um gato, e lê a Bíblia à noite sem vela. Reconhece pessoas pelo cheiro a metros de distância. Sente o cheiro de um cemitério antes de vê-lo, e passa mal.",
  "animacao": CINE(close(KH_DEPOIS, "neutro", 0.35, camera="push", luz="esquerda", enquadra="extremo"), detalhe("carta", 0.65, "push"), lugar("vila-medieval", "noite", camera="pull", figuras=[fk(960, "andando", "preocupado")]), grade="noite")},
 {"texto": "O sol te machuca. Um trovão te derruba. O cheiro de café te deixa doente. Tudo o que para os outros é normal, para você chega no volume máximo.",
  "animacao": CINE(close(KH_DEPOIS, "dor", 0.4, camera="mao", luz="direita", forca=1.5), sm("cabeca/regiao", regiao="tudo", objeto="raios", quando=0.2, cor="vermelho", rotulo="SEM FILTRO"), grade="sangue")},
 {"texto": "E você aprende rápido. Em um ano, fala, lê, escreve, toca piano, desenha. Mas sente as coisas como criança: chora quando vê uma árvore ser podada, porque acha que ela sente dor.",
  "animacao": CINE(lugar("escola", "dia", 0.45, "push", figuras=[fk(900, "sentado", "feliz"), fig("anos30", 1200, "apontando", "feliz", seed=403)]), close(KH_DEPOIS, "sorriso", "triste", 0.5, camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "Quanto mais o mundo entra, mais os seus sentidos especiais somem. A visão noturna vai embora. O olfato fica normal. É como se o cérebro, finalmente recebendo o que esperava, desligasse o que tinha inventado para sobreviver.",
  "animacao": CINE(sm("cabeca/regiao", 0.6, regiao="visual", acao="apagar", quando=0.3, cor="ciano", rotulo="O CÉREBRO SE REORGANIZA"), close(KH_DEPOIS, "neutro", camera="push", luz="esquerda"), grade="frio")},

 {"texto": "Mas tem um lado que incomoda Daumer. Você mente. Pequenas mentiras, de criança: diz que fez a lição quando não fez, inventa desculpas. E gosta demais de ser olhado. Quando a atenção some, você fica doente, ou aparece com um machucado.",
  "animacao": CINE(close(DAUMER, "sorriso", "serio", 0.5, 0.5, "push", "close", "esquerda"), close(KH_DEPOIS, "sorriso", "triste", 0.5, camera="mao", luz="direita"), grade="noite")},
 CAP(4, "O príncipe perdido"),
 {"texto": "E então começam os boatos. Quem é esse menino? Por que alguém o esconderia por dezesseis anos? A resposta que a Europa inteira adora: ele é um príncipe.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "pan-esq", multidao={"n": 8, "traje": "campones", "pose": "falando", "rosto": "feliz"}), texto("UM PRÍNCIPE?", "o boato que a Europa adorou"), grade="dourado")},
 {"texto": "A teoria: você seria o herdeiro do trono de Baden, trocado no berço por um bebê moribundo em mil oitocentos e doze, para que outro ramo da família ficasse com a coroa. A sua idade bate. Os seus modos bateriam. Ninguém consegue provar.",
  "animacao": CINE(lugar("governo", "noite", 0.45, "grua"), detalhe("carta", 0.75, "push"), close(KH_DEPOIS, "neutro", "surpresa", 0.5, camera="push", luz="direita"), grade="noite")},
 {"texto": "Em outubro de mil oitocentos e vinte e nove, você aparece no porão da casa de Daumer com um corte na testa, sangrando. Diz que um homem de rosto coberto te atacou com uma lâmina. A polícia não encontra ninguém.",
  "animacao": CINE(lugar("corredor", "noite", 0.4, "mao", forca=1.4), close(dict(KH_DEPOIS, sangue=True), "medo", "dor", 0.4, 0.75, "push", "close", "esquerda", flash=True), close(POLICIA, "serio", camera="push", luz="direita"), grade="sangue")},
 {"texto": "Alguns acham que foi o homem do buraco, mandado para te calar. Outros começam a desconfiar que você mesmo fez o corte, para chamar atenção. A dúvida nunca mais te larga.",
  "animacao": CINE(close(DAUMER, "medo", "serio", 0.5, 0.5, "push", "close", "esquerda"), close(KH_DEPOIS, "triste", camera="mao", luz="direita", enquadra="extremo"), grade="noite")},
 {"texto": "Um nobre inglês excêntrico, Lord Stanhope, aparece, te cobre de presentes e promete te levar para a Inglaterra. Ele investiga a sua origem por meses. Depois, de repente, perde o interesse, te deixa numa cidade pequena e vai embora. Mais tarde, escreve um livro dizendo que você era um impostor.",
  "animacao": CINE(close(STANHOPE, "sorriso", 0.35, camera="push", luz="direita", marcas=[marca("nome", "LORD STANHOPE", 8, 36)]), lugar("cidade", "dourado", 0.65, "pan-dir", pessoa="andando"), close(STANHOPE, "sorriso", "serio", 0.5, camera="push", luz="direita"), grade="dourado")},
 {"texto": "Você vai morar em Ansbach, com um professor chamado Meyer, que não gosta de você. Ele te acha mentiroso e preguiçoso. Você trabalha num cartório, copiando documentos. A cidade que te adorava já te esqueceu.", "local": {"texto": "Ansbach, Alemanha", "ano": 1831},
  "animacao": CINE(close(MEYER, "raiva", 0.35, camera="push", luz="esquerda", marcas=[marca("nome", "JOHANN MEYER", 8, 36)]), lugar("governo", "noite", 0.7, "push", figuras=[fk(960, "sentado", "preocupado")]), close(KH_DEPOIS, "triste", camera="mao", luz="direita"), grade="noite")},
 {"texto": "O jurista Anselm von Feuerbach, um dos homens mais respeitados da Alemanha, escreve um livro sobre você. Chama o que te fizeram de crime contra a alma de um ser humano. É a primeira vez que alguém diz que roubar a infância de uma criança é um crime.",
  "animacao": CINE(close(FEUERBACH, "serio", "determinado", 0.5, 0.5, "push", "close", "esquerda", marcas=[marca("nome", "ANSELM VON FEUERBACH", 8, 36), marca("livre", "JURISTA", 8, 46)]), texto("“CRIME CONTRA A ALMA”", "Feuerbach, 1832"), grade="noite")},
 {"texto": "Feuerbach morre meses depois, de repente. Há quem diga que foi envenenado por saber demais. Provavelmente foi um derrame. Mas a lenda não precisa de provas.",
  "animacao": CINE(close(FEUERBACH, "determinado", "fechado", 0.5, 0.6, "push", "close", "esquerda"), preto(), grade="noite")},

 {"texto": "Você começa a sonhar com um castelo, com uma mulher de vestido bonito, com um brasão. Daumer e Feuerbach anotam os sonhos como pistas. Hoje, qualquer psicólogo diria: um menino que ouviu mil vezes que podia ser príncipe passa a sonhar com castelos.",
  "animacao": CINE(close(KH_DEPOIS, "fechado", 0.4, camera="push", luz="esquerda"), lugar("governo", "dourado", 0.75, "grua"), close(FEUERBACH, "surpresa", camera="push", luz="direita"), grade="dourado")},
 CAP(5, "O jardim do palácio"),
 {"texto": "Catorze de dezembro de mil oitocentos e trinta e três. Você tem vinte e um anos. Volta para casa, no frio, com a mão apertada na barriga. Diz que um homem te chamou ao jardim do palácio, prometendo revelar quem era a sua mãe. E te esfaqueou.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.4, "mao", figuras=[fk(960, "andando", "assustado")], forca=1.3), close(dict(KH_DEPOIS, suor=True), "dor", 0.75, camera="push", luz="esquerda", flash=True), lugar("governo", "noite", camera="pull"), grade="sangue")},
 {"texto": "No jardim, a polícia encontra um bilhete, escrito de trás para a frente, em espelho. Diz: Hauser vai poder contar exatamente como eu sou e de onde venho. Para poupar o esforço, eu mesmo digo. Eu venho da fronteira da Baviera. O meu nome é M. L. Ö.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), texto("M. L. Ö.", "o bilhete escrito em espelho"), grade="noite")},
 {"texto": "Você agoniza por três dias. Meyer te acusa, até o fim, de ter se ferido sozinho. As suas últimas palavras, segundo quem estava lá: cansado, muito cansado. Ainda tenho que fazer uma longa viagem.",
  "animacao": CINE(close(MEYER, "raiva", 0.3, camera="push", luz="direita"), close(dict(KH_DEPOIS, suor=True), "cansado", "fechado", 0.6, 0.85, "mao", "close", "esquerda"), preto("17 DE DEZEMBRO DE 1833"), grade="noite")},
 {"texto": "O rei da Baviera oferece uma recompensa pelo assassino. Ninguém é preso. Na sua lápide, escrevem em latim: aqui jaz Kaspar Hauser, enigma do seu tempo, de nascimento desconhecido, de morte misteriosa.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "grua"), texto("“ENIGMA DO SEU TEMPO”", "a lápide, em Ansbach"), grade="dourado")},

 CAP(6, "Príncipe ou impostor?"),
 {"texto": "Em mil novecentos e noventa e seis, cientistas testam o DNA do sangue da sua cueca, guardada num museu, contra descendentes da família de Baden. Não bate. Impostor, dizem as manchetes.",
  "animacao": CINE(lugar("laboratorio", "dia", 0.5, "push", figuras=[fig("jaleco", 900, "apontando", "neutro", seed=420)]), texto("DNA: NÃO BATE", "1996"), grade="frio")},
 {"texto": "Em dois mil e dois, outro teste, com fios de cabelo e suor de roupas suas: o DNA é parecido com o da família, mas não conclusivo. Príncipe de novo, dizem as manchetes.",
  "animacao": CINE(c3("neuronios", ate=0.5), texto("DNA: PARECIDO", "2002"), grade="frio")},
 {"texto": "Em dois mil e vinte e quatro, uma análise mais completa do DNA das amostras fecha a questão: você não era da linhagem de Baden. Não era príncipe. O que você era, ninguém descobriu.",
  "animacao": CINE(close(GENIE_PESQ, "determinado", 0.5, camera="push", luz="esquerda"), texto("NÃO ERA PRÍNCIPE", "análise de 2024"), grade="frio")},
 {"texto": "Resta a outra pergunta: a história do buraco era verdade? Muitos pesquisadores hoje acham que não, pelo menos não inteira. Uma criança trancada no escuro por dezesseis anos, sem andar, dificilmente teria pernas, olhos e cérebro capazes de aprender tão rápido. Talvez você tenha sido mantido isolado, sim. Mas não daquele jeito.",
  "animacao": CINE(close(KH_DEPOIS, "neutro", 0.4, camera="push", luz="direita", enquadra="extremo"), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="amarelo", rotulo="A HISTÓRIA ERA VERDADE?"), grade="frio")},

 {"texto": "Então por que a história de Kaspar nunca morreu? Porque ela junta tudo o que a gente teme e deseja ao mesmo tempo: a criança abandonada, o segredo de família, o príncipe escondido, o assassino sem rosto. Werner Herzog fez um filme. Verlaine fez um poema. Até hoje, Ansbach faz um festival em sua homenagem.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "pan-dir", multidao={"n": 9, "traje": "campones", "pose": "dancando", "rosto": "feliz"}), close(KH, "sorriso", camera="push", luz="esquerda"), grade="dourado")},
 CAP(7, "E a sua cabeça?"),
 {"texto": "A ciência sabe disso porque viu casos reais. Em mil novecentos e setenta, na Califórnia, uma menina de treze anos chamada Genie foi encontrada depois de passar a vida amarrada numa cadeira, num quarto fechado, sem ninguém falar com ela.", "local": {"texto": "Los Angeles", "ano": 1970},
  "animacao": CINE(lugar("hospital", "dia", 0.45, "push", figuras=[fig("estudante", 960, "parado", "assustado", seed=430, escala=0.8)]), close(GENIE_PESQ, "triste", camera="push", luz="esquerda", marcas=[marca("livre", "O CASO GENIE · 1970", 8, 36)]), grade="frio")},
 {"texto": "Genie aprendeu centenas de palavras. Mas nunca aprendeu gramática: nunca conseguiu montar uma frase de verdade. A janela da linguagem tinha fechado. O que Kaspar talvez tenha inventado, Genie viveu de verdade.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="frontal-esq", acao="apagar", quando=0.3, cor="vermelho", rotulo="A JANELA FECHOU"), close(GENIE_PESQ, "triste", "serio", 0.5, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Agora pensa na sua cabeça. Tudo o que você é foi montado nos primeiros anos, por rostos que te olharam, vozes que te chamaram e mãos que te pegaram no colo. Você não lembra de nada disso. Mas está tudo aí, no jeito como você fala, ama e tem medo.",
  "animacao": CINE(close(KH, "neutro", "sorriso", 0.5, 0.5, "push", "close", "esquerda"), c3("cabeca"), grade="dourado")},
 {"texto": "Me conta nos comentários: você acredita na história do buraco, ou acha que Kaspar inventou?", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "A história do buraco era...", "a": "Verdade", "b": "Invenção"}},
 {"texto": "No próximo episódio: e se você nunca mais conseguisse dormir? Nem uma noite. Até morrer. Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Fosse Criado no Escuro Até os 16 Anos? (Kaspar Hauser)",
 "descricao": "Em 1828, um rapaz de 16 anos apareceu numa praça de Nuremberg com uma carta na mão. Só sabia dizer uma frase, não sabia comer pão e dizia ter passado a vida inteira trancado num buraco escuro. Virou o enigma da Europa: príncipe trocado no berço ou impostor? Foi esfaqueado por um desconhecido aos 21 anos. Neste episódio da série E se fosse a sua cabeça?, você vive a história de Kaspar Hauser e descobre o que acontece com um cérebro que cresce sem o mundo.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Feuerbach, A. von (1832). Kaspar Hauser: Beispiel eines Verbrechens am Seelenleben des Menschen.\n- Daumer, G. F. (1832). Mittheilungen über Kaspar Hauser.\n- Kitchen, M. (2001). Kaspar Hauser: Europe's Child.\n- Weichhold, G. M. e colegas (1998). DNA analysis in the case of Kaspar Hauser. International Journal of Legal Medicine.\n- Parson, W. e colegas (2024). Kaspar Hauser's alleged noble origin: new molecular genetic analyses. iScience.\n- Curtiss, S. (1977). Genie: A Psycholinguistic Study of a Modern-Day Wild Child.\n- Rymer, R. (1993). Genie: A Scientific Tragedy." + FIM_DESC,
 "tags": ["Kaspar Hauser", "menino selvagem", "privação", "desenvolvimento do cérebro", "Genie", "mistério histórico", "casos reais", "e se você", "psicologia", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "16 anos trancado", "destaque": "no escuro", "selo": "CASO REAL"},
}
salvar("015", "E se você fosse criado no escuro até os 16?", cenas, "misterio3", meta)

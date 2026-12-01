import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

KAREN = {"cabelo": "longo", "mulher": True, "cabeloCor": "#7A5233", "pele": "#F7DCC8", "idade": 0.45, "seed": 1201}
MARIDO = {"cabelo": "curto", "barba": "cavanhaque", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 1202}
GOLDSTEIN = {"cabelo": "repartido", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 1203, "oculos": True}
PACIENTE1908 = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.55, "seed": 1204}
SPERRY = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.65, "seed": 1205}
GAZZ = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.35, "seed": 1206}
WJ = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 1207}
NEURO = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#9A6440", "idade": 0.4, "seed": 1208}
fk = lambda x, pose="parado", rosto="neutro", **k: fig("anos30mulher", x, pose, rosto, seed=1201, **k)

cenas = [
 {"texto": "Você está dormindo. E acorda sem ar. Tem uma mão no seu pescoço, apertando.", "capitulo": "Abertura",
  "animacao": CINE(sm("anima/quarto", 0.45, cenario="quarto", luz="apagada", pose="deitado", olhos="fechados", camera="aproxima"), close(KAREN, "fechado", "medo", 0.3, camera="mao", luz="esquerda", forca=1.5, flash=True), grade="sangue")},
 {"texto": "Você agarra a mão com a outra mão e puxa. Ela resiste. E aí você percebe: a mão no seu pescoço é a sua.",
  "animacao": CINE(close(KAREN, "medo", "grito", 0.4, 0.6, "mao", "extremo", "esquerda", forca=1.6), preto(), grade="sangue")},
 {"texto": "A sua mão esquerda tem vontade própria. Ela desabotoa a camisa que a direita acabou de abotoar. Pega coisas na prateleira do mercado. Bate no seu rosto. E você não manda nela.", "lofi": "forte",
  "animacao": CINE(close(KAREN, "surpresa", "raiva", 0.5, 0.5, "push", "close", "esquerda"), sm("cabeca/regiao", regiao="hemisferio-esq", quando=0.2, cor="vermelho"), grade="sangue")},
 {"texto": "Esta é a história real da síndrome da mão alheia. E do que ela revela sobre quem, dentro da sua cabeça, realmente decide o que você faz.",
  "animacao": CINE(c3("cabeca", ate=0.45), texto("E SE A SUA MÃO TIVESSE", "VONTADE PRÓPRIA?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "Karen"),
 {"texto": "Nova Jersey, dois mil e sete. Você se chama Karen Byrne. Tem epilepsia desde criança: crises que nenhum remédio controla. Aos vinte e sete anos, os médicos propõem uma cirurgia radical: cortar o cabo que liga as duas metades do seu cérebro, para as crises não passarem de um lado para o outro.", "local": {"texto": "Nova Jersey", "ano": 1980},
  "animacao": CINE(lugar("hospital", "dia", 0.4, "grua"), close(KAREN, "neutro", "medo", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "KAREN BYRNE", 8, 36), marca("idade", "27 ANOS", 8, 46)]), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="ciano", rotulo="CORTAR O CABO"), grade="frio")},
 {"texto": "A cirurgia funciona. As crises diminuem muito. Você acorda aliviada. E então, numa consulta de rotina, o médico percebe que você está se despindo. A sua mão esquerda está desabotoando a blusa, sozinha, enquanto você conversa.",
  "animacao": CINE(close(GOLDSTEIN, "sorriso", "surpresa", 0.5, 0.5, "push", "close", "direita"), close(KAREN, "sorriso", "surpresa", 0.5, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Você pergunta: o que ela está fazendo? Como se falasse de outra pessoa. O médico pede para você parar. Você tenta. A mão direita segura a esquerda. A esquerda se solta e continua.",
  "animacao": CINE(close(KAREN, "surpresa", "raiva", 0.5, 0.6, "mao", "extremo", "esquerda"), texto("“O QUE ELA ESTÁ FAZENDO?”", "Karen, sobre a própria mão"), grade="frio")},
 {"texto": "Em casa, piora. A mão esquerda tira coisas da bolsa e joga no chão. Apaga o cigarro que a direita acendeu. Pega o telefone e desliga no meio da ligação. E, à noite, algumas vezes, vai até o seu pescoço.",
  "animacao": CINE(lugar("quarto-hotel", "noite", 0.45, "push"), close(KAREN, "neutro", "medo", 0.5, 0.75, "push", "close", "esquerda"), close(MARIDO, "medo", camera="push", luz="direita"), grade="noite")},
 {"texto": "Você passa a dormir com a mão esquerda presa. Dá nome a ela. Fala com ela. Diz, em entrevistas: eu a odeio. Ela não me obedece. E ela é parte de mim.",
  "animacao": CINE(close(KAREN, "raiva", "triste", 0.5, 0.5, "push", "close", "esquerda"), texto("“ELA NÃO ME OBEDECE. E É PARTE DE MIM.”", "Karen Byrne"), grade="noite")},

 {"texto": "Numa das histórias que você conta, você está no supermercado. A mão direita coloca uma lata no carrinho. A esquerda tira. A direita coloca. A esquerda tira. Você fica ali, no corredor, assistindo às suas próprias mãos brigarem, até uma estranha perguntar se está tudo bem.",
  "animacao": CINE(lugar("cidade", "dia", 0.45, "push", figuras=[fk(960, "parado", "preocupado"), fig("comum", 1250, "apontando", "preocupado", seed=1215, fundo=0.2)]), close(KAREN, "raiva", "triste", 0.5, camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "E a sua perna esquerda, às vezes, também. Você quer ir para um lado, ela puxa para o outro. Você já caminhou em círculos numa calçada, como um carro com uma roda travada.",
  "animacao": CINE(lugar("cidade", "dourado", 0.5, "pan-dir", figuras=[fk(960, "andando", "preocupado")]), close(KAREN, "cansado", camera="push", luz="esquerda", enquadra="medio"), grade="dourado")},
 CAP(2, "1908"),
 {"texto": "O primeiro caso descrito na medicina é de mil novecentos e oito. Uma mulher alemã de cinquenta e sete anos, depois de um derrame, começou a ser atacada pela própria mão esquerda. A mão a estrangulava, puxava o lençol, jogava as coisas longe. Ela dizia: tem um espírito mau na minha mão.", "local": {"texto": "Frankfurt, Alemanha", "ano": 1908},
  "animacao": CINE(lugar("hospital", "noite", 0.4, "grua"), close(PACIENTE1908, "medo", 0.7, camera="mao", luz="esquerda", marcas=[marca("idade", "57 ANOS · 1908", 8, 36)]), texto("“UM ESPÍRITO MAU NA MINHA MÃO”"), grade="noite")},
 {"texto": "O neurologista Kurt Goldstein a examinou e escreveu algo revolucionário para a época: não era espírito, não era loucura. Era uma parte do cérebro agindo sem a supervisão da outra. Ele previu que, se abrissem o cérebro dela, encontrariam um dano no cabo entre os dois lados. Quando ela morreu, abriram. Ele estava certo.",
  "animacao": CINE(close(GOLDSTEIN, "determinado", 0.5, camera="push", luz="direita", marcas=[marca("nome", "KURT GOLDSTEIN", 8, 36), marca("livre", "NEUROLOGISTA · 1908", 8, 46)]), sm("cabeca/regiao", regiao="tudo", acao="apagar", quando=0.3, cor="vermelho", rotulo="O CABO ROMPIDO"), grade="noite")},
 {"texto": "Deixa eu explicar esse cabo. Ele se chama corpo caloso: duzentos milhões de fibras ligando a metade esquerda à metade direita do cérebro. É por ele que os dois lados conversam, mil vezes por segundo, e combinam o que o corpo vai fazer. Com ele, você é um. Sem ele, você pode ser dois.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "tudo", "quando": 0.2, "rotulo": "CORPO CALOSO · 200 MILHÕES DE FIBRAS", "cor": "amarelo"}}},

 {"texto": "O caso de Goldstein ficou esquecido por décadas. O nome síndrome da mão alheia só apareceu em mil novecentos e setenta e dois, num artigo francês. Até hoje, são poucas centenas de casos descritos no mundo. Derrames, tumores, Alzheimer e a cirurgia de Karen são as causas mais comuns.",
  "animacao": CINE(detalhe("carta", 0.45, "push"), lugar("hospital", "dia", camera="pull", figuras=[fig("medico", 900, "falando", "neutro", seed=1216), fig("comum", 1200, "sentado", "preocupado", seed=1217)]), grade="frio")},
 CAP(3, "Duas pessoas numa cabeça"),
 {"texto": "Nos anos sessenta, na Califórnia, o neurocientista Roger Sperry e o seu aluno Michael Gazzaniga estudam pacientes como Karen: pessoas com o corpo caloso cortado para tratar epilepsia. E descobrem uma coisa que ninguém esperava.", "local": {"texto": "Caltech, Califórnia", "ano": 1962},
  "animacao": CINE(lugar("universidade", "dourado", 0.4, "grua"), close(SPERRY, "determinado", 0.7, camera="push", luz="esquerda", marcas=[marca("nome", "ROGER SPERRY", 8, 36), marca("livre", "NOBEL DE 1981", 8, 46)]), close(GAZZ, "determinado", camera="push", luz="direita", marcas=[marca("nome", "MICHAEL GAZZANIGA", 8, 36)]), grade="dourado")},
 {"texto": "Eles montam um experimento simples. O paciente olha para um ponto no centro de uma tela. Uma palavra pisca rápido só do lado direito, e vai só para o hemisfério esquerdo. Outra pisca só do lado esquerdo, e vai só para o direito. Os dois lados não podem mais conversar.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.45, "push", figuras=[fig("comum", 900, "sentado", "neutro", seed=1207), fig("jaleco", 1200, "apontando", "neutro", seed=1206)]), c3("neuronios", "DOIS LADOS SEPARADOS"), grade="frio")},
 {"texto": "O resultado: quando a palavra vai para o lado esquerdo, o paciente diz o que viu. Quando vai para o direito, ele diz que não viu nada. Mas se você pedir para a mão esquerda pegar o objeto correspondente, ela pega. O lado direito viu. Só não consegue falar. A fala mora na esquerda.",
  "animacao": CINE(close(WJ, "neutro", 0.3, camera="push", luz="esquerda"), texto("“NÃO VI NADA”", "diz a boca. A mão esquerda pega o objeto.", 0.7), close(GAZZ, "surpresa", camera="mao", luz="direita"), grade="frio")},
 {"texto": "E então a experiência que mudou tudo. Mostram ao lado direito, o que não fala, uma ordem: ande. O paciente levanta e anda. Perguntam: por que você levantou? E o lado esquerdo, que não viu a ordem, responde na hora, sem hesitar: fui pegar uma Coca-Cola.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.4, "pan-dir", figuras=[fig("comum", 900, "andando", "neutro", seed=1207), fig("jaleco", 1250, "apontando", "surpresa" if False else "assustado", seed=1206)]), close(WJ, "neutro", "sorriso", 0.5, camera="push", luz="esquerda"), texto("“FUI PEGAR UMA COCA-COLA”", "a explicação inventada na hora"), grade="frio")},
 {"texto": "Ele não mentiu. Ele acreditou. Gazzaniga chamou essa parte do cérebro de o intérprete: uma região do lado esquerdo cujo trabalho é inventar uma história que explique o que o corpo acabou de fazer. Mesmo quando não sabe o motivo. Principalmente quando não sabe.",
  "animacao": CINE(close(GAZZ, "determinado", 0.5, camera="push", luz="direita"), sm("cabeca/regiao", regiao="frontal-esq", quando=0.2, cor="amarelo", rotulo="O INTÉRPRETE"), grade="frio")},
 {"texto": "Sperry ganhou o Nobel em mil novecentos e oitenta e um por isso. A conclusão dele foi assustadora: cada hemisfério parece ter uma mente própria, com percepções, memórias e vontades. E, em quem tem o cabo inteiro, as duas mentes passam a vida inteira fingindo ser uma só.",
  "animacao": CINE(close(SPERRY, "serio", 0.4, camera="push", luz="esquerda"), c3("cerebro", "DUAS MENTES, UMA PESSOA"), grade="frio")},

 {"texto": "Numa das sessões mais famosas, Gazzaniga mostra ao lado direito de um paciente a foto de uma cena de neve, e ao esquerdo, uma pata de galinha. Pede para cada mão apontar uma imagem relacionada. A direita aponta uma galinha. A esquerda, uma pá. Perguntam por que a pá. E o paciente, sem ver a neve, responde: para limpar o galinheiro.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.4, "push", figuras=[fig("comum", 900, "apontando", "neutro", seed=1207), fig("jaleco", 1200, "ouvindo", "neutro", seed=1206)]), close(WJ, "neutro", "sorriso", 0.5, 0.75, "push", "close", "esquerda"), texto("“PARA LIMPAR O GALINHEIRO”", "o intérprete em ação"), grade="frio")},
 CAP(4, "A mão que discorda"),
 {"texto": "Agora volta para a sua mão, Karen. Entende o que acontece: o seu lado direito, que controla a mão esquerda, tem opiniões. Não gosta daquela blusa. Não quer aquele cigarro. Antes da cirurgia, ele discutia pelo cabo e perdia. Agora, não tem com quem discutir. Então age.",
  "animacao": CINE(close(KAREN, "neutro", "surpresa", 0.5, 0.5, "push", "close", "esquerda"), sm("cabeca/regiao", regiao="hemisferio-esq", acao="apagar", quando=0.3, cor="vermelho", rotulo="SEM COM QUEM DISCUTIR"), grade="frio")},
 {"texto": "E o seu lado esquerdo, o que fala, o que você chama de eu, não reconhece aquelas ações como suas. Porque, para ele, não são. Vêm de um lugar que ele não enxerga. Por isso a mão parece de outra pessoa. É de outra pessoa, de certa forma. Que mora com você.",
  "animacao": CINE(close(KAREN, "surpresa", "triste", 0.5, camera="mao", luz="esquerda", enquadra="extremo"), grade="noite")},
 {"texto": "Há variações. Em pessoas com derrame na frente do cérebro, a mão alheia não briga: ela pega tudo o que vê. Maçanetas, talheres, a mão do médico. Não solta. É a versão sem freio. Em quem tem lesão atrás, a mão flutua, levita, evita contato, como se tivesse nojo do mundo.",
  "animacao": CINE(lugar("hospital", "dia", 0.5, "pan-esq", figuras=[fig("comum", 900, "apontando", "preocupado", seed=1210), fig("medico", 1200, "assustado", "assustado", seed=1211)]), texto("PEGA TUDO · OU FOGE DE TUDO", "as versões da mão alheia"), grade="frio")},
 {"texto": "Karen conviveu com a mão por quase vinte anos. Em dois mil e sete, um remédio usado para outra coisa acalmou a mão. Não curou. Mas ela parou de atacar. Karen disse que, pela primeira vez em décadas, conseguia dormir sem prender o braço.",
  "animacao": CINE(close(NEURO, "determinado", "sorriso", 0.5, 0.4, "push", "close", "direita"), close(KAREN, "cansado", "sorriso", 0.5, camera="push", luz="esquerda"), sm("anima/quarto", cenario="quarto", luz="apagada", pose="deitado", olhos="fechados", efeito="zzz", camera="rosto"), grade="dourado")},

 {"texto": "Hoje, a cirurgia de Karen quase não se faz mais. Quando se faz, corta-se só uma parte do cabo, e as mãos raramente brigam. Mas as pessoas operadas nos anos sessenta e setenta, as que ensinaram tudo isso à ciência, foram envelhecendo e morrendo. Restam poucas. E com elas vai embora a janela mais estranha já aberta para dentro da mente humana.",
  "animacao": CINE(lugar("universidade", "dourado", 0.5, "grua"), close(GAZZ, "serio", "triste", 0.5, camera="push", luz="direita"), grade="dourado")},
 CAP(5, "E a sua cabeça?"),
 {"texto": "Aqui é onde fica desconfortável. O intérprete de Gazzaniga não é um defeito de quem teve o cabo cortado. Você tem um. Todo mundo tem. Ele está, agora, inventando os motivos para tudo o que você faz. E você acredita em cada um.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="frontal-esq", quando=0.2, cor="amarelo", rotulo="O SEU INTÉRPRETE"), close(KAREN, "neutro", camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Experimentos mostram isso em gente comum. Pessoas escolhem uma foto entre duas e, quando o pesquisador troca a foto escondido e pede para explicar a escolha, elas explicam com convicção por que escolheram a foto que não escolheram. O intérprete nunca diz: não sei. Ele sempre tem uma história.",
  "animacao": CINE(lugar("laboratorio", "dia", 0.5, "push", figuras=[fig("comum", 900, "falando", "feliz", seed=1212), fig("jaleco", 1200, "ouvindo", "neutro", seed=1213)]), texto("“ESCOLHI ESSA PORQUE...”", "sobre a foto que não escolheu"), grade="frio")},
 {"texto": "Então a pergunta que Karen deixa não é sobre a mão dela. É sobre você: quando você explica por que fez alguma coisa, quem está falando? E ele sabe mesmo?",
  "animacao": CINE(c3("cabeca", ate=0.5), close(KAREN, "neutro", "sorriso", 0.5, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Me conta nos comentários: você já se pegou fazendo algo e, só depois, inventando o motivo?", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Já inventou o motivo depois de agir?", "a": "Sim, várias vezes", "b": "Acho que não"}},
 {"texto": "Pensa.", "animacao": {"tipo": "contagem"}},
 {"texto": "No próximo e último episódio do mês: e se você sentisse no seu corpo a dor que vê nos outros? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se a Sua Mão Tivesse Vontade Própria? (Síndrome da Mão Alheia)",
 "descricao": "Depois de uma cirurgia que cortou o cabo entre os dois lados do cérebro, a mão esquerda de Karen Byrne passou a agir sozinha: desabotoava a blusa, jogava coisas fora e, à noite, ia até o pescoço dela. Neste episódio da série E se fosse a sua cabeça?, você vive a síndrome da mão alheia, conhece os experimentos de cérebro dividido que ganharam o Nobel e descobre a parte da sua cabeça que inventa motivos para tudo o que você faz.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Goldstein, K. (1908). Zur Lehre der motorischen Apraxie. Journal für Psychologie und Neurologie.\n- Sperry, R. W. (1968). Hemisphere deconnection and unity in conscious awareness. American Psychologist.\n- Gazzaniga, M. S. (2011). Who's in Charge? Free Will and the Science of the Brain.\n- Scepkowski, L. A. e Cronin-Golomb, A. (2003). The alien hand: cases, categorizations, and anatomical correlates. Behavioral and Cognitive Neuroscience Reviews.\n- Johansson, P. e colegas (2005). Failure to detect mismatches between intention and outcome in a simple decision task. Science.\n- Documentário Brain Story (BBC, 2000), com Karen Byrne." + FIM_DESC,
 "tags": ["síndrome da mão alheia", "mão com vontade própria", "cérebro dividido", "corpo caloso", "Gazzaniga", "Sperry", "livre-arbítrio", "neurociência", "casos reais", "e se você", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "A mão que tentou", "destaque": "estrangular a dona", "selo": "CASO REAL"},
}
salvar("023", "E se a sua mão tivesse vontade própria?", cenas, "suspense1", meta)

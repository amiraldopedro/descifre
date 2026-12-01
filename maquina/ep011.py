import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

TESLA = {"cabelo": "repartido", "barba": "bigode", "cabeloCor": "#1A1A22", "pele": "#F2D2B6", "idade": 0.3, "seed": 5}
TESLA_JOVEM = dict(TESLA, barba="nenhuma", idade=0.1)
TESLA_VELHO = dict(TESLA, cabeloCor="#8A8A92", idade=0.85, barba="bigode")
MAE = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#E3B48E", "idade": 0.5, "seed": 14}
PAI = {"cabelo": "curto", "barba": "cheia", "cabeloCor": "#2A1D16", "pele": "#E3B48E", "idade": 0.55, "seed": 15}
EDISON = {"cabelo": "baguncado", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.5, "seed": 16}
WESTING = {"cabelo": "repartido", "barba": "costeleta", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.55, "seed": 17}
MORGAN = {"cabelo": "careca", "barba": "bigode", "cabeloCor": "#8A8A92", "pele": "#F7DCC8", "idade": 0.75, "seed": 18}
SECRET = {"cabelo": "coque", "mulher": True, "cabeloCor": "#7A5233", "pele": "#F2D2B6", "idade": 0.3, "seed": 19}
CAMAREIRA = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.4, "seed": 20, "chapeu": "touca"}
AMIGO = {"cabelo": "curto", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.3, "seed": 31, "chapeu": "fedora"}
t30 = lambda x, pose="parado", rosto="neutro", **k: fig("anos30", x, pose, rosto, seed=5, **k)

cenas = [
 {"texto": "Você fecha os olhos e vê uma máquina.", "capitulo": "Abertura",
  "animacao": CINE(close(TESLA, "neutro", "fechado", 0.4, camera="push", enquadra="close", luz="esquerda"), grade="frio")},
 {"texto": "Ela gira, esquenta, faz barulho. Você troca as peças sem encostar em nada.",
  "animacao": CINE(sm("cabeca/regiao", 0.6, regiao="visual", objeto="raios", quando=0.1, cor="ciano"), c3("neuronios"), grade="frio")},
 {"texto": "E, quando abre os olhos, sabe exatamente como construir.",
  "animacao": CINE(close(TESLA, "fechado", "determinado", 0.3, camera="push", enquadra="extremo", luz="esquerda"), grade="frio")},
 {"texto": "Mas a mesma cabeça que inventou o mundo moderno ia te deixar sozinho num quarto de hotel... conversando com um pombo.",
  "animacao": CINE(lugar("quarto-hotel", "noite", 0.5, "push"), close(TESLA_VELHO, "cansado", "triste", 0.5, camera="mao", luz="direita", fundo="lugar", lugar="quarto-hotel", hora="noite"), grade="noite")},
 {"texto": "Esta é a história de como funcionava a cabeça de Nikola Tesla. O homem que via o futuro de olhos fechados. Com o dom, e com o preço.",
  "animacao": CINE(detalhe("lampiao", 0.35, "pull"), detalhe("pombo", 0.65, "push"), texto("E SE VOCÊ FOSSE", "NIKOLA TESLA?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "A cabeça que via demais"),
 {"texto": "Você nasce em mil oitocentos e cinquenta e seis, numa vila chamada Smiljan, onde hoje fica a Croácia. Conta a família que você nasceu à meia-noite, no meio de uma tempestade de raios.", "local": {"texto": "Smiljan, Império Austríaco", "ano": 1856},
  "animacao": CINE(lugar("vila-medieval", "noite", 0.55, "grua", luz=True), sm("cabeca/regiao", regiao="nenhuma", objeto="raios", quando=0.1, cor="ciano", flash=True), grade="noite")},
 {"texto": "O seu pai é padre e quer que você também seja. A sua mãe nunca foi à escola, mas inventa ferramentas para a casa, tece como ninguém e recita poemas inteiros de cor. Você vai dizer, a vida toda, que puxou a ela.",
  "animacao": CINE(close(PAI, "serio", 0.3, camera="push", luz="esquerda", marcas=[marca("nome", "MILUTIN TESLA · PADRE", 8, 36)]), close(MAE, "neutro", "sorriso", 0.5, 0.7, "push", "close", "direita", marcas=[marca("nome", "DJUKA TESLA", 8, 36)]), lugar("vila-medieval", "dourado", camera="pull", figuras=[fig("camponesa", 800, "falando", "feliz", seed=14), fig("estudante", 1150, "ouvindo", "neutro", seed=5, escala=0.7)]), grade="dourado")},
 {"texto": "Quando você tem uns sete anos, o seu irmão mais velho, Dane, morre depois de cair de um cavalo. Ele era o filho brilhante, o preferido. A família nunca se recupera. E você passa a infância tentando estar à altura de um irmão morto.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.4, "pan-esq", figuras=[fig("campones", 700, "andando", "preocupado", seed=70), fig("camponesa", 1000, "assustado", "grito", seed=14)]), close(MAE, "medo", "triste", 0.4, 0.7, "mao", "close", "esquerda"), close(TESLA_JOVEM, "triste", camera="push", luz="direita", enquadra="medio"), grade="noite")},
 {"texto": "É nessa época que uma coisa começa a te assustar: clarões de luz na frente dos olhos. Imagens tão fortes que você não sabe se são reais. Alguém fala uma palavra, e o objeto aparece inteiro na sua frente, sólido, com sombra.",
  "animacao": CINE(close(TESLA_JOVEM, "neutro", "medo", 0.3, 0.4, "push", "extremo", "direita", flash=True), sm("cabeca/regiao", regiao="visual", objeto="raios", quando=0.25, rotulo="CÓRTEX VISUAL", cor="ciano"), grade="frio")},
 {"texto": "Para fugir delas, você aprende a viajar com a mente. Toda noite, visita cidades que nunca viu, mora em casas imaginárias e conversa com pessoas que não existem. Você escreveu que elas eram tão queridas quanto as reais.",
  "animacao": CINE(close(TESLA_JOVEM, "fechado", 0.35, camera="push", luz="esquerda"), lugar("cidade", "noite", 0.7, "grua", luz=True, pessoa="andando"), c3("tunel"), grade="frio")},
 {"texto": "Muitos pesquisadores acham que hoje isso teria um nome: uma imaginação visual tão forte que parece realidade. A maioria das pessoas mal consegue ver uma maçã de olhos fechados. Você via fábricas.",
  "animacao": CINE(texto("HIPERFANTASIA", "imaginar como se fosse real", 0.5), lugar("cidade", "dia", camera="pull", luz=False), grade="frio")},
 {"texto": "Aos dezessete anos, você pega cólera e passa nove meses de cama, quase morrendo. Num dia de febre, faz uma proposta ao seu pai: se ele deixar você estudar engenharia, você vai melhorar. O pai promete. E você melhora.",
  "animacao": CINE(close(dict(TESLA_JOVEM, suor=True), "dor", "cansado", 0.5, 0.45, "mao", "close", "esquerda"), close(PAI, "serio", "triste", 0.5, 0.75, "push", "close", "direita"), close(TESLA_JOVEM, "cansado", "sorriso", 0.5, camera="push", luz="esquerda", enquadra="medio"), grade="noite")},

 CAP(2, "Quando o mundo ficou alto demais"),
 {"texto": "Você vai estudar na Áustria, na cidade de Graz. No primeiro ano, estuda de três da manhã às onze da noite, sem domingo. Tira as maiores notas da escola. Os professores escrevem ao seu pai pedindo que ele te tire de lá, antes que você morra de tanto estudar.", "local": {"texto": "Graz, Áustria", "ano": 1875},
  "animacao": CINE(lugar("universidade", "noite", 0.35, "grua", pessoa="parada"), detalhe("relogio", 0.55, "push"), close(TESLA_JOVEM, "determinado", "cansado", 0.6, camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "Depois, vem o outro lado. Você se vicia em jogos de cartas e de bilhar. Perde a bolsa, larga os estudos e some sem avisar a família.",
  "animacao": CINE(lugar("cidade", "noite", 0.5, "pan-dir", luz=True, figuras=[t30(900, "sentado", "feliz"), fig("anos30", 1200, "sentado", "riso", seed=31)]), close(TESLA_JOVEM, "sorriso", "serio", 0.5, camera="push", luz="direita"), grade="noite")},
 {"texto": "Em mil oitocentos e oitenta e um, em Budapeste, o seu corpo entra em colapso. E os seus sentidos ficam afiados de um jeito assustador. Você conta que ouvia o tique-taque de um relógio a três cômodos de distância.", "local": {"texto": "Budapeste, Hungria", "ano": 1881},
  "animacao": CINE(close(dict(TESLA, suor=True), "dor", 0.4, camera="mao", luz="esquerda", enquadra="extremo", forca=1.5), detalhe("relogio", 0.7, "push", forca=1.6), sm("cabeca/regiao", regiao="tudo", quando=0.1, cor="vermelho"), grade="sangue")},
 {"texto": "Uma mosca pousando na mesa soava como um trovão no seu ouvido. Uma carroça passando a quilômetros fazia o seu corpo inteiro tremer. A luz do sol batia como um soco na cabeça. Os médicos desistem de você.",
  "animacao": CINE(close(dict(TESLA, suor=True), "medo", "grito", 0.4, 0.5, "mao", "close", "direita", forca=1.6, flash=True), lugar("cidade", "dia", 0.75, "push", forca=1.5), close(dict(TESLA, suor=True), "fechado", camera="pull", luz="direita"), grade="sangue")},
 {"texto": "Aqui eu entro um minuto. O seu cérebro está o tempo todo filtrando o mundo, jogando fora quase tudo o que os sentidos captam. Quando esse filtro falha, tudo chega ao mesmo tempo e no volume máximo. É exaustivo.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "tudo", "quando": 0.2, "rotulo": "O FILTRO", "cor": "amarelo"}}},

 CAP(3, "O motor no parque"),
 {"texto": "Fevereiro de mil oitocentos e oitenta e dois. Já recuperado, você caminha num parque de Budapeste ao pôr do sol, com um amigo, recitando um poema de Goethe. E, de repente, a ideia chega inteira: um motor que funciona com corrente alternada.",
  "animacao": CINE(lugar("universidade", "dourado", 0.45, "pan-dir", figuras=[t30(860, "andando"), fig("anos30", 1160, "andando", "neutro", seed=31)]), close(TESLA, "neutro", "surpresa", 0.6, camera="push", luz="direita", flash=False), grade="dourado")},
 {"texto": "Você pega um graveto e desenha o motor na terra, para o amigo. Seis anos depois, patenteia exatamente aquele desenho.",
  "animacao": CINE(detalhe("graveto", 0.6, "push"), close(AMIGO, "surpresa", camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "É assim que você trabalha. Quase sem papel. Você monta a máquina na cabeça, liga, deixa rodar e depois volta para ver que peça gastou. Você escreveu que as máquinas sempre funcionavam do jeito que tinha imaginado.",
  "animacao": CINE(close(TESLA, "fechado", 0.35, camera="push", luz="esquerda"), c3("neuronios", ate=0.7), close(TESLA, "fechado", "sorriso", 0.5, camera="pull", luz="esquerda", enquadra="medio"), grade="frio")},
 {"texto": "Em mil oitocentos e oitenta e quatro, você chega a Nova York com quatro centavos no bolso, alguns poemas e uma carta de recomendação. Ela é para Thomas Edison.", "local": {"texto": "Nova York", "ano": 1884},
  "animacao": CINE(lugar("cidade", "dia", 0.4, "grua", pessoa="andando"), detalhe("carta", 0.7, "push"), close(EDISON, "serio", camera="push", luz="direita", marcas=[marca("nome", "THOMAS EDISON", 8, 36)]), grade="dourado")},
 {"texto": "Edison te contrata. Segundo a sua versão, ele promete cinquenta mil dólares se você melhorar os geradores dele. Você trabalha meses, quase sem dormir, e consegue. Quando cobra, ele ri: Tesla, você não entende o nosso humor americano.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.3, "push", figuras=[t30(700, "apontando"), fig("anos30", 1100, "ouvindo", "neutro", seed=16)]), close(TESLA, "determinado", 0.5, camera="mao", luz="esquerda"), close(EDISON, "serio", "sorriso", 0.5, 0.8, "push", "close", "direita"), close(TESLA, "surpresa", "raiva", 0.4, camera="push", luz="esquerda"), grade="noite")},
 {"texto": "Você pede demissão. Abre a sua própria empresa, e os sócios te passam a perna. Em mil oitocentos e oitenta e seis, o homem que vai iluminar o mundo está cavando valas em Nova York por dois dólares por dia.",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "pan-esq", figuras=[t30(900, "parado", "preocupado"), fig("campones", 600, "andando", "neutro", seed=72, fundo=0.2)]), close(dict(TESLA, suor=True), "cansado", camera="push", luz="direita", marcas=[marca("livre", "US$ 2 POR DIA", 62, 30)]), grade="dourado")},
 {"texto": "Mas a sorte vira. O empresário George Westinghouse compra as suas patentes. E começa a Guerra das Correntes: Edison com a contínua, você com a alternada.",
  "animacao": CINE(close(WESTING, "neutro", "sorriso", 0.5, 0.5, "push", "close", "esquerda", marcas=[marca("nome", "GEORGE WESTINGHOUSE", 8, 36)]), texto("A GUERRA DAS CORRENTES", "Edison × Tesla"), grade="noite")},
 {"texto": "Você vence. A sua corrente ilumina a Feira Mundial de Chicago e leva a força das Cataratas do Niágara até a cidade de Buffalo.",
  "animacao": CINE(lugar("cidade", "noite", 0.6, "grua", luz=True, forca=1.3), close(TESLA, "determinado", "sorriso", 0.5, camera="push", luz="esquerda"), grade="noite")},
 {"texto": "Conta-se que, quando a empresa de Westinghouse estava quase quebrando, você rasgou o contrato que te pagaria royalties por cada cavalo de força vendido. Abriu mão de uma fortuna. Os historiadores discutem os detalhes. O dinheiro, você nunca viu.",
  "animacao": CINE(detalhe("carta", 0.45, "push"), close(TESLA, "serio", "determinado", 0.5, 0.75, "mao", "close", "direita"), close(WESTING, "surpresa", camera="push", luz="esquerda"), grade="noite")},
 {"texto": "A energia que chega hoje na sua tomada, onde você carrega o celular, funciona do jeito que você imaginou naquele parque.",
  "animacao": CINE(lugar("cidade", "noite", 0.5, "pull", luz=True), texto("CORRENTE ALTERNADA", "a energia da sua tomada"), grade="frio")},

 CAP(4, "O número três"),
 {"texto": "Você vira uma celebridade. Faz demonstrações em que raios atravessam o seu corpo sem te ferir, e a plateia grita. Janta todas as noites no mesmo restaurante, na mesma mesa, na mesma hora.",
  "animacao": CINE(sm("cabeca/regiao", 0.4, regiao="nenhuma", objeto="raios", quando=0.1, cor="ciano", flash=True), lugar("cidade", "noite", 0.7, "push", luz=True, figuras=[t30(960, "apontando", "feliz"), fig("anos30mulher", 600, "assustado", "grito", seed=90, fundo=0.3), fig("anos30", 1300, "assustado", "assustado", seed=91, fundo=0.3)]), detalhe("relogio", camera="push"), grade="noite")},
 {"texto": "Mas a cabeça que via demais também não te deixa em paz. Você conta os passos quando anda. Dá três voltas no quarteirão antes de entrar num prédio.",
  "animacao": CINE(lugar("cidade", "noite", 0.5, "pan-dir", figuras=[t30(900, "andando")]), close(TESLA, "serio", camera="mao", luz="esquerda", enquadra="extremo", marcas=[marca("livre", "1 · 2 · 3", 62, 30)]), grade="noite")},
 {"texto": "No restaurante, limpa os talheres com dezoito guardanapos. Dezoito: divisível por três. Calcula o volume da sopa e da xícara de café antes de comer, ou não sente prazer na comida. O número do quarto de hotel também precisa ser divisível por três.",
  "animacao": CINE(detalhe("guardanapos", 0.45, "push"), close(TESLA, "serio", 0.7, camera="push", luz="direita", enquadra="medio"), texto("18", "divisível por 3"), grade="noite")},
 {"texto": "Você tem pavor de germes e evita apertar a mão das pessoas. E sente um nojo enorme de brincos de pérola. Segundo uma secretária, você mandou uma funcionária para casa por usar um.",
  "animacao": CINE(close(TESLA, "neutro", "raiva", 0.5, 0.5, "push", "close", "esquerda"), close(SECRET, "surpresa", "triste", 0.5, camera="mao", luz="direita"), grade="noite")},
 {"texto": "Você diz que dorme duas horas por noite. Nunca se casa. Diz que um inventor precisa de solidão, e que o casamento roubaria a sua energia.",
  "animacao": CINE(lugar("quarto-hotel", "noite", 0.5, "push"), close(TESLA, "cansado", camera="push", luz="esquerda", fundo="lugar", lugar="quarto-hotel", hora="noite"), grade="noite")},
 {"texto": "Aqui eu preciso ser honesto com você. Muitos especialistas dizem que Tesla, hoje, talvez recebesse um diagnóstico de transtorno obsessivo-compulsivo. Mas ninguém consegue diagnosticar alguém que morreu há oitenta anos.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "frontal", "quando": 0.3, "rotulo": "DÁ PRA DIAGNOSTICAR?", "cor": "amarelo", "giro": 0.6}}},
 {"texto": "O que dá para dizer é: a mesma mente que via tudo também não conseguia desligar. O dom e o preço vinham juntos.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="tudo", quando=0.2, cor="amarelo", rotulo="NÃO DESLIGA"), close(TESLA, "serio", "cansado", 0.5, camera="push", luz="direita"), grade="frio")},

 CAP(5, "A queda"),
 {"texto": "Em mil oitocentos e noventa e cinco, o seu laboratório pega fogo. Anos de anotações, máquinas e testes viram cinza numa noite.",
  "animacao": CINE(lugar("cidade", "noite", 0.45, "mao", luz=True, pessoa="parada", forca=1.4), close(TESLA, "surpresa", "triste", 0.4, camera="push", luz="direita", flash=True), grade="sangue")},
 {"texto": "Você se muda para Colorado Springs, no alto das montanhas, e constrói um laboratório gigante. Lá, cria raios artificiais de dezenas de metros, com estrondos ouvidos a quilômetros. E anuncia que captou sinais vindos de outro planeta.", "local": {"texto": "Colorado Springs", "ano": 1899},
  "animacao": CINE(lugar("acampamento", "noite", 0.35, "grua", luz=True), sm("cabeca/regiao", 0.75, regiao="nenhuma", objeto="raios", quando=0.1, cor="ciano", rotulo="RAIOS ARTIFICIAIS", flash=True), close(TESLA, "determinado", "surpresa", 0.5, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Numa das experiências, você puxa tanta energia que queima o gerador da companhia elétrica da cidade. Colorado Springs fica no escuro, e você tem que pagar o conserto.",
  "animacao": CINE(lugar("cidade", "noite", 0.5, "push", luz=True), preto(ate=0.65), close(TESLA, "surpresa", "cansado", 0.4, camera="push", luz="direita"), grade="noite")},
 {"texto": "Depois, sonha mais alto: uma torre enorme em Long Island, para mandar energia e mensagens sem fio para o mundo inteiro. O banqueiro J. P. Morgan para de financiar. A torre nunca funciona e acaba demolida.",
  "animacao": CINE(close(MORGAN, "serio", "raiva", 0.5, 0.5, "push", "close", "esquerda", marcas=[marca("nome", "J. P. MORGAN", 8, 36)]), close(TESLA, "determinado", "triste", 0.4, camera="mao", luz="direita"), grade="noite")},
 {"texto": "Enquanto isso, o italiano Guglielmo Marconi manda um sinal de rádio pelo Atlântico e leva a fama, usando ideias que você tinha patenteado antes. Você assiste ao mundo celebrar outro homem.",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "pan-esq", figuras=[fig("anos30", 700, "dancando", "riso", seed=93), fig("anos30mulher", 1000, "rindo", "riso", seed=94), t30(1400, "parado", "preocupado")]), close(TESLA, "triste", camera="push", luz="direita", enquadra="medio"), grade="dourado")},
 {"texto": "Você segue anunciando invenções: um raio da morte, máquinas de terremoto, conversas com outros planetas. Os jornais adoram. Mas ninguém mais te dá dinheiro. Você troca de hotel em hotel, deixando contas para trás.",
  "animacao": CINE(detalhe("carta", 0.4, "push"), lugar("cidade", "noite", 0.7, "pan-dir", pessoa="andando"), close(TESLA_VELHO, "cansado", camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "Em mil novecentos e trinta e um, no seu aniversário de setenta e cinco anos, você aparece na capa da revista Time. A partir daí, todo aniversário vira uma entrevista coletiva. Você recebe jornalistas no hotel e anuncia, a cada ano, uma invenção mais impossível que a outra.",
  "animacao": {"tipo": "documento", "titulo": "TIME", "autor": "Capa de 20 de julho de 1931", "ano": 1931, "trecho": "Nikola Tesla, aos 75 anos: \"All the world's his power house.\"", "destaque": "All the world's his power house."}},
 {"texto": "Os repórteres anotam tudo e saem rindo. O gênio virou personagem. E você parece não perceber, ou finge que não percebe.",
  "animacao": CINE(lugar("quarto-hotel", "noite", 0.4, "push"), close(AMIGO, "sorriso", 0.65, camera="mao", luz="esquerda"), close(TESLA_VELHO, "sorriso", "serio", 0.5, camera="push", luz="direita"), grade="noite")},
 {"texto": "E você passa a cuidar de quem está sempre por perto: os pombos de Nova York. Alimenta centenas deles no parque, leva os doentes para o quarto e cuida de cada um.",
  "animacao": CINE(lugar("cidade", "dourado", 0.45, "grua", figuras=[t30(900, "sentado", "feliz")]), detalhe("pombo", camera="push"), grade="dourado")},
 {"texto": "Sobre uma pomba branca, você disse uma frase estranha: que a amava como um homem ama uma mulher.",
  "animacao": CINE(close(TESLA_VELHO, "neutro", "sorriso", 0.5, 0.6, "push", "close", "esquerda"), texto("“EU AMAVA AQUELA POMBA”", "Tesla, ao jornalista John O'Neill"), grade="noite")},
 {"texto": "Quando ela morre, você conta que viu uma luz forte saindo dos olhos dela, mais forte que qualquer lâmpada do seu laboratório. E que, naquele momento, soube que o seu trabalho tinha acabado.",
  "animacao": CINE(detalhe("pombo", 0.4, "push", flash=True), close(TESLA_VELHO, "surpresa", "triste", 0.4, camera="mao", luz="direita", enquadra="extremo"), grade="sangue")},

 CAP(6, "Quarto 3327"),
 {"texto": "Janeiro de mil novecentos e quarenta e três. Você tem oitenta e seis anos e mora sozinho no quarto 3327 do Hotel New Yorker. Três mil trezentos e vinte e sete: divisível por três. Quem paga o aluguel, há anos, é a empresa Westinghouse.", "local": {"texto": "Hotel New Yorker, Nova York", "ano": 1943},
  "animacao": CINE(lugar("cidade", "noite", 0.3, "grua", luz=True), texto("3327", "divisível por 3", 0.5), lugar("quarto-hotel", "noite", camera="push"), grade="noite")},
 {"texto": "No dia oito, uma camareira entra mesmo com o aviso de não perturbe na porta. Você está morto na cama. Morreu sozinho, devendo dinheiro, no dia anterior.",
  "animacao": CINE(close(CAMAREIRA, "neutro", "medo", 0.5, 0.5, "mao", "close", "esquerda"), lugar("quarto-hotel", "noite", 0.8, "push", forca=1.4), preto("7 DE JANEIRO DE 1943"), grade="sangue")},
 {"texto": "Dias depois, agentes do governo levam todos os seus papéis. É a Segunda Guerra, e ninguém sabe o que tem neles. Um engenheiro analisa tudo e diz que não há nada perigoso. Isso só alimenta as teorias.",
  "animacao": CINE(lugar("quarto-hotel", "noite", 0.5, "pan-dir"), detalhe("carta", camera="pull"), grade="noite")},
 {"texto": "E, cinco meses depois da sua morte, a Suprema Corte dos Estados Unidos derruba uma patente importante de Marconi, em parte porque você tinha chegado antes. Você não estava lá para ver.",
  "animacao": {"tipo": "documento", "titulo": "Marconi Wireless Telegraph Co. v. United States", "autor": "Suprema Corte dos EUA", "ano": 1943, "trecho": "The Marconi patent was invalid because it was anticipated by prior work, including that of Tesla.", "destaque": "anticipated by prior work, including that of Tesla"}},

 CAP(7, "E a sua cabeça?"),
 {"texto": "Você não era um mago. Era um homem com uma cabeça que funcionava diferente. E isso vale para muita gente ao seu redor, que vê o mundo de um jeito que você nem imagina.",
  "animacao": CINE(close(TESLA, "neutro", "sorriso", 0.5, 0.5, "push", "close", "esquerda"), c3("cabeca"), grade="frio")},
 {"texto": "Faz o teste agora. Feche os olhos e imagine uma maçã.", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "TESTE", "texto": "Você vê a maçã?", "a": "Nítida, com cor", "b": "Não vejo nada"}},
 {"texto": "Imagina.", "animacao": {"tipo": "contagem"}},
 {"texto": "Se você não viu nada, isso também tem nome: afantasia. Estudos estimam que algumas pessoas em cada cem são assim, e muitas só descobrem adultas. E se você viu uma maçã brilhando, com cor e sombra, você está mais perto da cabeça de Tesla do que imagina.",
  "animacao": CINE(texto("AFANTASIA", "a mente sem imagens", 0.4), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="HIPERFANTASIA"), grade="frio")},
 {"texto": "Comenta aqui: de um a cinco, o quanto você viu a maçã?", "animacao": CINE(close(TESLA, "neutro", "sorriso", 0.4, camera="push", luz="esquerda", marcas=[marca("livre", "DE 1 A 5?", 62, 30)]), grade="frio")},
 {"texto": "No próximo episódio: e se tirassem a parte da frente do seu cérebro... de propósito? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Fosse Nikola Tesla? Como Funcionaria a Sua Cabeça",
 "descricao": "Tesla dizia que via máquinas inteiras funcionando na cabeça antes de construir. Ouvia um relógio a três cômodos de distância, contava os passos, limpava os talheres com 18 guardanapos e só aceitava quartos com número divisível por 3. Neste episódio da série E se fosse a sua cabeça?, você vive a vida de Nikola Tesla por dentro: o dom, a briga com Edison, a fortuna que ele recusou e o fim sozinho no quarto 3327.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Tesla, N. (1919). My Inventions. Electrical Experimenter.\n- O'Neill, J. J. (1944). Prodigal Genius: The Life of Nikola Tesla.\n- Carlson, W. B. (2013). Tesla: Inventor of the Electrical Age. Princeton University Press.\n- Seifer, M. (1996). Wizard: The Life and Times of Nikola Tesla.\n- Marconi Wireless Telegraph Co. of America v. United States, 320 U.S. 1 (1943).\n- Zeman, A. e colegas (2015, 2020). Lives without imagery / Phantasia. Cortex.\n- FBI Records: Nikola Tesla (relatório de John G. Trump, 1943)." + FIM_DESC,
 "tags": ["Nikola Tesla", "como funcionava a cabeça de Tesla", "Tesla número 3", "Tesla e Edison", "hiperfantasia", "afantasia", "gênios", "neurociência", "e se você fosse", "psicologia", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "E se você fosse", "destaque": "Nikola Tesla?", "selo": "CASO REAL"},
}
salvar("011", "E se você fosse Nikola Tesla?", cenas, "suspense2", meta)

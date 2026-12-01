import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

JODY = {"cabelo": "baguncado", "barba": "nenhuma", "cabeloCor": "#C79A55", "pele": "#F7DCC8", "idade": 0.05, "seed": 601}
JODY_ADULTO = dict(JODY, cabelo="curto", idade=0.35, barba="cavanhaque")
MAE = {"cabelo": "longo", "mulher": True, "cabeloCor": "#7A5233", "pele": "#F7DCC8", "idade": 0.4, "seed": 602}
PAI = {"cabelo": "curto", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 603}
CARSON = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#1A1A22", "pele": "#6E452B", "idade": 0.4, "seed": 604, "oculos": True}
FREEMAN_J = {"cabelo": "careca", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.7, "seed": 605, "oculos": True}
DANDY = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 606}
NEUROPSI = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.4, "seed": 607}
CAMERON = {"cabelo": "longo", "mulher": True, "cabeloCor": "#C79A55", "pele": "#F7DCC8", "idade": 0.08, "seed": 608}
fj = lambda x, pose="parado", rosto="neutro", **k: fig("estudante", x, pose, rosto, seed=601, escala=0.7, **k)

cenas = [
 {"texto": "Você tem cinco anos. Um cirurgião vai abrir a sua cabeça e tirar metade do seu cérebro.", "capitulo": "Abertura",
  "animacao": CINE(close(JODY, "neutro", "medo", 0.4, 0.5, "push", "close", "esquerda"), sm("cabeca/regiao", regiao="hemisferio-esq", acao="apagar", quando=0.2, cor="vermelho"), grade="sangue")},
 {"texto": "Metade. Um lado inteiro. Bilhões de células, fora.", "lofi": "forte",
  "animacao": CINE(c3("cerebro", ate=0.5), texto("METADE", "bilhões de células, fora"), grade="sangue")},
 {"texto": "E, em alguns meses, você vai estar correndo no quintal, aprendendo a ler, contando piadas. Como se nada tivesse acontecido.",
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.55, "grua", figuras=[fj(960, "dancando", "riso")]), close(JODY, "sorriso", camera="mao", luz="direita"), grade="dourado")},
 {"texto": "Esta é a história real da cirurgia mais radical que existe, das crianças que passaram por ela, e do que elas revelam sobre a sua cabeça: ela consegue muito mais do que você imagina.",
  "animacao": CINE(lugar("hospital", "dia", 0.45, "push"), texto("E SE TIRASSEM METADE", "DO SEU CÉREBRO?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O lado que pegou fogo"),
 {"texto": "Você se chama Jody. Mora em Illinois, nos Estados Unidos. Até os três anos e meio, é uma criança como qualquer outra: corre, fala, desenha. Então, numa tarde, você cai no chão com uma convulsão.", "local": {"texto": "Illinois, Estados Unidos", "ano": 1996},
  "animacao": CINE(lugar("vila-puritana", "dia", 0.4, "pan-dir", figuras=[fj(900, "andando", "feliz"), fig("anos30mulher", 1200, "parado", "feliz", seed=602)]), close(JODY, "sorriso", "dor", 0.5, 0.75, "mao", "close", "esquerda", flash=True), close(MAE, "surpresa", "medo", 0.3, camera="push", luz="direita"), grade="dourado")},
 {"texto": "Vêm outras. Dez por dia. Depois trinta. Depois cem. O lado direito do seu corpo fica fraco, você começa a arrastar a perna. Os remédios, todos eles, não param nada.",
  "animacao": CINE(sm("cabeca/regiao", 0.5, regiao="hemisferio-esq", objeto="raios", quando=0.1, cor="vermelho", rotulo="100 CRISES POR DIA"), close(JODY, "dor", "cansado", 0.5, camera="mao", luz="esquerda"), grade="sangue")},
 {"texto": "O diagnóstico tem um nome difícil: encefalite de Rasmussen. É uma doença rara em que o sistema de defesa do corpo ataca um dos lados do cérebro. Só um lado. E vai destruindo, aos poucos, até não sobrar nada dele.",
  "animacao": CINE(close(FREEMAN_J, "serio", 0.4, camera="push", luz="direita", marcas=[marca("nome", "DR. JOHN FREEMAN", 8, 36), marca("livre", "NEUROLOGISTA · JOHNS HOPKINS", 8, 46)]), sm("cabeca/regiao", regiao="hemisferio-esq", acao="apagar", quando=0.2, cor="vermelho", rotulo="ENCEFALITE DE RASMUSSEN"), grade="frio")},
 {"texto": "Os seus pais ouvem a única proposta que existe: tirar o lado doente inteiro. Se não tirar, as crises vão continuar, o lado vai morrer de qualquer jeito e você vai perder o que ainda tem. Se tirar, você perde os movimentos finos da mão direita, parte da visão de um lado, e ninguém sabe exatamente o que mais.",
  "animacao": CINE(close(PAI, "medo", 0.3, camera="push", luz="esquerda"), close(MAE, "medo", "triste", 0.5, 0.65, "mao", "close", "direita"), close(FREEMAN_J, "serio", camera="push", luz="direita", enquadra="medio"), grade="noite")},
 {"texto": "A sua mãe pergunta a pergunta que qualquer mãe faria: ele vai continuar sendo ele?",
  "animacao": CINE(close(MAE, "triste", "determinado", 0.5, camera="push", luz="direita", enquadra="extremo"), texto("“ELE VAI CONTINUAR SENDO ELE?”"), grade="noite")},

 {"texto": "Enquanto os pais decidem, você piora. Numa semana, perde palavras que já sabia. Na outra, não consegue mais segurar o copo com a mão direita. Cada dia de espera é um pedaço do lado doente que leva junto um pedaço de você.",
  "animacao": CINE(close(JODY, "neutro", "triste", 0.5, 0.5, "push", "close", "esquerda"), detalhe("relogio", 0.75, "push"), close(PAI, "triste", "determinado", 0.5, camera="mao", luz="direita"), grade="noite")},
 {"texto": "Eles conversam com outras famílias que passaram por isso. Veem vídeos de crianças operadas andando de bicicleta. E assinam.",
  "animacao": CINE(lugar("hospital", "dourado", 0.5, "pan-dir", figuras=[fig("anos30mulher", 700, "falando", "preocupado", seed=602), fig("anos30", 950, "ouvindo", "preocupado", seed=603), fig("anos30mulher", 1250, "falando", "feliz", seed=640)]), detalhe("carta", camera="push"), grade="dourado")},
 CAP(2, "Uma ideia de 1923"),
 {"texto": "A cirurgia que vão fazer em você não é nova. Em mil novecentos e vinte e três, um neurocirurgião de Baltimore chamado Walter Dandy retirou o hemisfério direito inteiro de um homem com um tumor. O paciente sobreviveu e continuou falando e pensando. Morreu do tumor, três anos depois.", "local": {"texto": "Baltimore", "ano": 1923},
  "animacao": CINE(lugar("hospital", "dourado", 0.4, "grua"), close(DANDY, "determinado", 0.7, camera="push", luz="esquerda", marcas=[marca("nome", "WALTER DANDY", 8, 36), marca("livre", "NEUROCIRURGIÃO · 1923", 8, 46)]), sm("cabeca/regiao", regiao="hemisferio-esq", acao="apagar", quando=0.2, cor="ciano"), grade="dourado")},
 {"texto": "Nos anos cinquenta, a hemisferectomia foi usada em crianças com epilepsia grave. Funcionava para as crises. Mas, anos depois, muitos pacientes tinham complicações terríveis: sangramentos no espaço vazio do crânio, pressão, morte. A cirurgia foi quase abandonada.",
  "animacao": CINE(lugar("sala-cirurgia", "noite", 0.45, "push"), detalhe("cranio", 0.75, "push"), texto("QUASE ABANDONADA", "anos 1960"), grade="sangue")},
 {"texto": "Até que, nos anos oitenta, a equipe do hospital Johns Hopkins, com o neurologista John Freeman e um jovem neurocirurgião chamado Ben Carson, retomou a técnica, com cuidados novos. Em vez de deixar um buraco, enchiam o espaço com líquido e fechavam tudo com precisão.",
  "animacao": CINE(lugar("universidade", "dia", 0.35, "grua"), close(CARSON, "determinado", 0.7, camera="push", luz="esquerda", marcas=[marca("nome", "BEN CARSON", 8, 36), marca("livre", "NEUROCIRURGIÃO · ANOS 80", 8, 46)]), close(FREEMAN_J, "determinado", "sorriso", 0.5, camera="push", luz="direita"), grade="frio")},
 {"texto": "A primeira criança operada por eles, em mil novecentos e oitenta e cinco, foi uma menina de quatro anos chamada Maranda, que tinha até cento e vinte crises por dia. Depois da cirurgia, parou de convulsionar. Hoje é adulta, fala, trabalha e anda, com um leve arrastar da perna.",
  "animacao": CINE(close(CAMERON, "dor", "sorriso", 0.5, 0.6, "push", "close", "direita", marcas=[marca("nome", "MARANDA", 8, 36), marca("idade", "4 ANOS · 1985", 8, 46)]), lugar("vila-puritana", "dourado", camera="pull", figuras=[fig("estudante", 960, "andando", "feliz", seed=608, escala=0.7)]), grade="dourado")},

 {"texto": "Carson, que anos depois ficaria famoso por separar gêmeos siameses unidos pela cabeça, contava que a primeira vez que viu a cirurgia pensou: isso é loucura. E que a segunda coisa que pensou foi: mas funciona.",
  "animacao": CINE(close(CARSON, "surpresa", "determinado", 0.5, 0.5, "push", "close", "esquerda"), texto("“ISSO É LOUCURA. MAS FUNCIONA.”", "Ben Carson"), grade="noite")},
 CAP(3, "O dia da cirurgia"),
 {"texto": "Agora é você. Mil novecentos e noventa e sete. Você tem cinco anos. A operação dura mais de dez horas. Os cirurgiões abrem o crânio, afastam as membranas, e retiram, pedaço por pedaço, todo o hemisfério esquerdo: a parte que, na maioria das pessoas, cuida da fala, da linguagem e do lado direito do corpo.",
  "animacao": CINE(lugar("sala-cirurgia", "noite", 0.3, "push"), detalhe("relogio", 0.5, "push"), sm("cabeca/regiao", 0.85, regiao="hemisferio-esq", acao="apagar", quando=0.3, rotulo="HEMISFÉRIO ESQUERDO", flash=True), close(CARSON, "determinado", camera="mao", luz="esquerda"), grade="sangue")},
 {"texto": "Deixa eu explicar o que eles tiraram. O cérebro tem duas metades, ligadas por um cabo grosso de fibras. Em geral, a esquerda controla o lado direito do corpo e a linguagem; a direita, o lado esquerdo e a noção de espaço. Tirar uma metade de um adulto seria devastador.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "hemisferio-esq", "quando": 0.2, "rotulo": "DUAS METADES", "cor": "amarelo"}}},
 {"texto": "Mas você tem cinco anos. E o cérebro de uma criança ainda não decidiu tudo. Ele é plástico: pode mudar de lugar funções inteiras. A fala, que estava do lado esquerdo, pode ir morar no direito. Isso tem um prazo. Depois dos oito ou dez anos, fica cada vez mais difícil.", "quem": "cifrinho",
  "animacao": {"tipo": "cena3d", "nome": "neuronios", "texto": "PLASTICIDADE"}},
 {"texto": "Você acorda. Não consegue falar. O braço direito não obedece. A sua mãe fica ao lado da cama com medo de ter feito a escolha errada.",
  "animacao": CINE(lugar("hospital", "noite", 0.4, "push", figuras=[fj(900, "sentado", "preocupado"), fig("anos30mulher", 1200, "parado", "preocupado", seed=602)]), close(JODY, "cansado", 0.7, camera="mao", luz="esquerda", enquadra="extremo"), close(MAE, "medo", camera="push", luz="direita"), grade="noite")},
 {"texto": "No terceiro dia, você pede água. Em algumas semanas, está andando com apoio. Em alguns meses, correndo. As crises nunca mais voltam. Nenhuma.",
  "animacao": CINE(close(JODY, "neutro", "sorriso", 0.3, 0.4, "push", "close", "esquerda"), lugar("hospital", "dourado", 0.7, "pan-dir", figuras=[fj(900, "andando", "feliz"), fig("medico", 1200, "falando", "feliz", seed=604)]), close(MAE, "medo", "sorriso", 0.5, camera="mao", luz="direita"), grade="dourado")},

 {"texto": "Um ano depois, a equipe de Johns Hopkins publica o resultado de cinquenta e oito crianças operadas, com um título que virou famoso: por que você tiraria metade de um cérebro? A resposta, nos números: a grande maioria ficou livre das crises ou quase, e a maior parte continuou a aprender.",
  "animacao": CINE({"tipo": "documento"} if False else detalhe("carta", 0.4, "push"), texto("“POR QUE VOCÊ TIRARIA METADE DE UM CÉREBRO?”", "Pediatrics, 1997 · 58 crianças"), grade="frio")},
 CAP(4, "Meio cérebro, uma vida inteira"),
 {"texto": "Você aprende a ler. Aprende a escrever com a mão esquerda. Vai para a escola normal. A mão direita nunca mais faz movimentos finos, e você não enxerga o que está à sua direita. Mas fala, pensa, discute, faz amigos.",
  "animacao": CINE(lugar("escola", "dia", 0.5, "grua", figuras=[fj(900, "sentado", "feliz"), fig("estudante", 1150, "sentado", "feliz", seed=620, escala=0.7), fig("anos30mulher", 500, "apontando", "feliz", seed=621)]), close(dict(JODY, idade=0.15), "sorriso", camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "Você cresce. Vira adulto. Faz faculdade. Trabalha. Quem te conhece na rua não desconfia de nada. Dentro do seu crânio, no lugar do hemisfério esquerdo, há líquido. E ninguém percebe.",
  "animacao": CINE(close(JODY_ADULTO, "sorriso", 0.5, camera="push", luz="esquerda", marcas=[marca("livre", "HOJE", 62, 30)]), sm("cabeca/regiao", regiao="hemisferio-esq", acao="apagar", quando=0.1, cor="ciano", rotulo="LÍQUIDO NO LUGAR"), grade="frio")},
 {"texto": "Em dois mil e dezenove, pesquisadores do Instituto de Tecnologia da Califórnia colocaram seis adultos que passaram pela cirurgia na infância num aparelho de ressonância. Queriam ver como o meio cérebro se organiza.",
  "animacao": CINE(lugar("laboratorio", "dia", 0.4, "push", figuras=[fig("jaleco", 900, "apontando", "neutro", seed=607), fig("comum", 1200, "sentado", "neutro", seed=601)]), close(NEUROPSI, "determinado", camera="push", luz="direita", marcas=[marca("livre", "CALTECH · 2019", 8, 36)]), grade="frio")},
 {"texto": "O resultado surpreendeu: as redes do cérebro, que normalmente ficam espalhadas pelos dois lados, estavam todas ali, no lado que sobrou. E mais conectadas entre si do que em pessoas com o cérebro inteiro. Como uma cidade que perdeu metade dos bairros e reorganizou todas as ruas.",
  "animacao": CINE(c3("neuronios", "MAIS CONECTADO", 0.6), close(NEUROPSI, "surpresa", "sorriso", 0.5, camera="push", luz="direita"), grade="frio")},
 {"texto": "Em outro estudo, de dois mil e vinte e dois, quarenta adultos operados na infância fizeram testes de leitura e reconhecimento de rostos. Acertaram mais de oitenta por cento. Quase o mesmo que pessoas com dois hemisférios. Com um só lado, fazendo o trabalho de dois.",
  "animacao": CINE(texto("MAIS DE 80% DE ACERTO", "com um hemisfério só", 0.5), close(JODY_ADULTO, "determinado", camera="push", luz="esquerda"), grade="frio")},

 {"texto": "Tem um detalhe que impressiona os pesquisadores: a linguagem. Em crianças operadas do lado esquerdo antes dos seis anos, a fala quase sempre se muda para o direito e fica boa. Em adolescentes, muitas vezes fica presa: entendem tudo, mas falam com dificuldade. A janela existe, e ela fecha.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="hemisferio-esq", acao="apagar", quando=0.2, cor="ciano", rotulo="A FALA SE MUDA"), close(JODY, "sorriso", camera="push", luz="esquerda"), grade="frio")},
 CAP(5, "O que se perde"),
 {"texto": "Mas é importante ser honesto. Não é mágica. Quem passa pela cirurgia perde, para sempre, a visão de um lado e os movimentos finos de uma mão. Muitos têm dificuldade com matemática, com atenção, com memória. Quanto mais tarde a cirurgia, mais se perde.",
  "animacao": CINE(close(JODY_ADULTO, "sorriso", "serio", 0.5, 0.5, "push", "close", "esquerda"), texto("NÃO É MÁGICA", "visão, mão, atenção"), grade="noite")},
 {"texto": "E a cirurgia tem riscos: sangramento, infecção, hidrocefalia. Hoje, na maioria dos casos, os cirurgiões nem retiram mais o hemisfério inteiro. Eles desconectam: cortam as ligações e deixam o tecido no lugar, morto para o resto do cérebro, mas sem o espaço vazio.",
  "animacao": CINE(lugar("sala-cirurgia", "noite", 0.45, "push"), sm("cabeca/regiao", regiao="hemisferio-esq", acao="apagar", quando=0.3, cor="ciano", rotulo="HEMISFEROTOMIA · DESCONECTAR"), grade="frio")},
 {"texto": "No Brasil, a cirurgia é feita em alguns centros, como em São Paulo e Ribeirão Preto, pelo sistema público. São poucas dezenas de casos por ano. Cada um deles é uma criança que tinha dezenas de crises por dia e, na maioria das vezes, para de ter.",
  "animacao": CINE(lugar("hospital", "dia", 0.5, "grua", figuras=[fig("medico", 800, "falando", "feliz", seed=630), fig("estudante", 1100, "parado", "feliz", seed=631, escala=0.7), fig("comum", 1350, "parado", "feliz", seed=632)]), texto("NO BRASIL", "pelo sistema público, em poucos centros"), grade="dourado")},

 {"texto": "E há adultos que descobrem, por acaso, que vivem com uma parte enorme do cérebro faltando desde o nascimento. Em dois mil e sete, um francês de quarenta e quatro anos, funcionário público, casado, pai de dois filhos, fez uma tomografia por causa de uma dor na perna. O cérebro dele era uma casca fina em volta de um espaço cheio de líquido. Ninguém nunca tinha notado.",
  "animacao": CINE(lugar("hospital", "dia", 0.4, "push", figuras=[fig("comum", 960, "parado", "neutro", seed=650)]), close({"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 650}, "neutro", "surpresa", 0.5, 0.7, "push", "close", "direita", marcas=[marca("livre", "FRANÇA · 2007", 8, 36)]), sm("cabeca/regiao", regiao="tudo", acao="apagar", quando=0.1, cor="ciano"), grade="frio")},
 CAP(6, "E a sua cabeça?"),
 {"texto": "Agora pensa no que isso diz sobre você. Durante um século, a ciência acreditou que cada parte do cérebro tinha uma função fixa, e que, perdida, estava perdida. As crianças com meio cérebro provaram o contrário: as funções têm endereço, mas podem se mudar.",
  "animacao": CINE(c3("cabeca", ate=0.5), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="amarelo", rotulo="AS FUNÇÕES SE MUDAM"), grade="frio")},
 {"texto": "Essa mesma capacidade está na sua cabeça agora. Menor que a de uma criança de cinco anos, mas está. É ela que faz um adulto se recuperar de um derrame, aprender um idioma aos sessenta, ou tocar um instrumento depois de aposentado.",
  "animacao": CINE(close(JODY_ADULTO, "sorriso", 0.5, camera="push", luz="esquerda"), c3("neuronios", "A SUA PLASTICIDADE"), grade="dourado")},
 {"texto": "E ela responde ao uso. Cada vez que você insiste numa coisa difícil, o cérebro reorganiza um pouco as ruas. Jody fez isso com metade. Você tem o dobro.",
  "animacao": CINE(close(JODY, "sorriso", 0.5, camera="push", luz="direita"), close(JODY_ADULTO, "determinado", "sorriso", 0.5, camera="fixa", luz="direita"), grade="dourado")},
 {"texto": "Me conta nos comentários: você é destro ou canhoto? E já tentou aprender a escrever com a outra mão?", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Você é...", "a": "Destro", "b": "Canhoto"}},
 {"texto": "No próximo episódio: e se a sua memória durasse só sete segundos? A história do homem que acorda pela primeira vez mil vezes por dia. Se inscreve pra não perder. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Tirassem Metade do Seu Cérebro? (Hemisferectomia)",
 "descricao": "Existe uma cirurgia em que se retira um hemisfério inteiro do cérebro. Ela é feita em crianças com epilepsias devastadoras, como a encefalite de Rasmussen. E a maioria dessas crianças cresce, fala, estuda e trabalha. Neste episódio da série E se fosse a sua cabeça?, você vive a história de uma criança que passou pela hemisferectomia, e descobre o quanto o seu cérebro consegue se reorganizar.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Dandy, W. E. (1928). Removal of right cerebral hemisphere for certain tumors with hemiplegia. JAMA.\n- Vining, E. P. G., Freeman, J. M., Carson, B. S. e colegas (1997). Why would you remove half a brain? The outcome of 58 children after hemispherectomy. Pediatrics.\n- Kliemann, D. e colegas (2019). Intrinsic functional connectivity of the brain in adults with a single cerebral hemisphere. Cell Reports.\n- Granovetter, M. C. e colegas (2022). With childhood hemispherectomy, one hemisphere can support, but is suboptimal for, word and face recognition. PNAS.\n- Moosa, A. N. V. e colegas (2013). Long-term functional outcomes and their predictors after hemispherectomy in 115 children. Epilepsia.\n- Johns Hopkins Medicine: Hemispherectomy." + FIM_DESC,
 "tags": ["hemisferectomia", "metade do cérebro", "plasticidade cerebral", "epilepsia", "Rasmussen", "Ben Carson", "neurociência", "casos reais", "e se você", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "Viver com", "destaque": "metade do cérebro", "selo": "CASO REAL"},
}
salvar("017", "E se tirassem metade do seu cérebro?", cenas, "drama3", meta)

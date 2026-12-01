import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

EIN = {"cabelo": "baguncado", "barba": "bigode", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.85, "seed": 301}
EIN_JOVEM = {"cabelo": "baguncado", "barba": "bigode", "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.25, "seed": 301}
HARVEY = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 302, "oculos": True}
HARVEY_VELHO = dict(HARVEY, cabeloCor="#8A8A92", idade=0.9)
HANS = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 303}
NATHAN = {"cabelo": "careca", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.6, "seed": 304, "oculos": True}
DIAMOND = {"cabelo": "coque", "mulher": True, "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.65, "seed": 305}
WITELSON = {"cabelo": "longo", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 306}
JORNAL = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.35, "seed": 307}
ENF = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.4, "seed": 308, "chapeu": "touca"}
fe = lambda x, pose="parado", rosto="neutro", **k: fig("anos30", x, pose, rosto, seed=301, **k)

cenas = [
 {"texto": "Você morre às uma e quinze da manhã, num hospital em Princeton. Pediu que o seu corpo fosse cremado e as cinzas espalhadas em segredo. Não queria virar relíquia.", "capitulo": "Abertura",
  "animacao": CINE(lugar("hospital", "noite", 0.5, "push"), close(EIN, "cansado", "fechado", 0.6, camera="push", luz="esquerda"), grade="noite")},
 {"texto": "Sete horas depois, um homem abre o seu crânio com uma serra e tira o seu cérebro. Pesa, fotografa, e leva para casa num pote.", "lofi": "forte",
  "animacao": CINE(close(HARVEY, "determinado", 0.4, camera="mao", luz="direita", flash=True), sm("cabeca/regiao", 0.75, regiao="tudo", acao="apagar", quando=0.2, cor="vermelho"), detalhe("cranio", camera="push"), grade="sangue")},
 {"texto": "Ninguém autorizou. E o seu cérebro vai passar os próximos quarenta anos viajando pelos Estados Unidos no porta-malas de um carro.",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "pan-dir", pessoa="andando"), close(HARVEY_VELHO, "neutro", camera="push", luz="esquerda", enquadra="medio"), grade="dourado")},
 {"texto": "Esta é a história real do que aconteceu com o cérebro de Albert Einstein. E do que ele diz, ou não diz, sobre a sua cabeça.",
  "animacao": CINE(c3("cerebro", ate=0.5), texto("E SE ROUBASSEM", "O SEU CÉREBRO?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O menino que demorou a falar"),
 {"texto": "Você nasce em mil oitocentos e setenta e nove, em Ulm, na Alemanha. A sua mãe se assusta com o tamanho da sua cabeça. Você demora a falar, e quando fala, repete as frases baixinho antes de dizer em voz alta. A empregada te chama de bobinho.", "local": {"texto": "Ulm, Alemanha", "ano": 1879},
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.45, "grua"), close(dict(EIN_JOVEM, idade=0.05, barba="nenhuma"), "neutro", "sorriso", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "ALBERT EINSTEIN", 8, 36)]), grade="dourado")},
 {"texto": "Aos cinco anos, doente na cama, você ganha do seu pai uma bússola. A agulha se mexe sozinha, sem ninguém tocar. Você conta, décadas depois, que tremeu de frio: alguma coisa invisível estava ali, por trás das coisas.",
  "animacao": CINE(close(dict(EIN_JOVEM, idade=0.05, barba="nenhuma"), "neutro", "surpresa", 0.4, 0.5, "push", "close", "direita"), detalhe("relogio", 0.8, "push"), texto("“ALGO INVISÍVEL POR TRÁS DAS COISAS”", "Einstein, sobre a bússola"), grade="noite")},
 {"texto": "Na escola, você odeia a disciplina militar. Um professor diz que você nunca vai dar em nada. Você larga o colégio aos quinze anos, sem diploma, e vai atrás da família na Itália.",
  "animacao": CINE(lugar("escola", "dia", 0.5, "push", figuras=[fig("anos30", 700, "apontando", "fechado", seed=310), fig("estudante", 1100, "sentado", "preocupado", seed=301, escala=0.8)]), close(dict(EIN_JOVEM, idade=0.1, barba="nenhuma"), "serio", "determinado", 0.5, camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Você é reprovado no vestibular da escola politécnica de Zurique. Passa na segunda tentativa. Depois de formado, nenhuma universidade te quer. Você acaba num escritório de patentes, em Berna, avaliando invenções dos outros.", "local": {"texto": "Berna, Suíça", "ano": 1902},
  "animacao": CINE(lugar("governo", "dia", 0.45, "grua", pessoa="andando"), close(EIN_JOVEM, "cansado", 0.75, camera="push", luz="direita", marcas=[marca("livre", "ESCRITÓRIO DE PATENTES", 62, 30)]), detalhe("carta", camera="push"), grade="dourado")},
 {"texto": "E é ali, entre um pedido de patente e outro, que você faz o impossível. Em mil novecentos e cinco, com vinte e seis anos, publica quatro artigos que mudam a física. Um deles explica que o tempo não passa igual para todo mundo.",
  "animacao": CINE(close(EIN_JOVEM, "neutro", "surpresa", 0.4, 0.5, "push", "close", "esquerda", marcas=[marca("idade", "26 ANOS", 8, 36), marca("data", "1905", 8, 46)]), c3("tunel"), grade="frio")},
 {"texto": "Você conta que pensa em imagens, não em palavras. Que se imaginou cavalgando num raio de luz. Que sentia as ideias no corpo antes de conseguir escrevê-las.",
  "animacao": CINE(close(EIN_JOVEM, "fechado", 0.4, camera="push", luz="esquerda"), sm("cabeca/regiao", regiao="visual", objeto="raios", quando=0.2, cor="ciano", rotulo="PENSAR EM IMAGENS"), grade="frio")},

 {"texto": "Você casa com Mileva, uma colega de faculdade, física como você. Tem dois filhos com ela. O casamento azeda, e anos depois você promete a ela o dinheiro de um futuro Prêmio Nobel como parte do divórcio. Você ainda não tinha ganhado. Ganhou. E pagou.",
  "animacao": CINE(close({"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.35, "seed": 330}, "neutro", "triste", 0.5, 0.5, "push", "close", "direita", marcas=[marca("nome", "MILEVA MARIĆ", 8, 36), marca("livre", "FÍSICA · A PRIMEIRA ESPOSA", 8, 46)]), detalhe("carta", camera="push"), grade="noite")},
 CAP(2, "O homem mais famoso do mundo"),
 {"texto": "Em mil novecentos e dezenove, um eclipse confirma a sua teoria: a luz das estrelas se curva perto do Sol. No dia seguinte, os jornais do mundo inteiro estampam o seu nome. Você vira o primeiro cientista celebridade.",
  "animacao": CINE(lugar("cidade", "noite", 0.4, "grua", luz=True), detalhe("carta", 0.7, "push"), close(dict(EIN, idade=0.4, cabeloCor="#4A3324"), "sorriso", camera="push", luz="direita"), grade="noite")},
 {"texto": "Você ganha o Nobel em mil novecentos e vinte e um. Foge da Alemanha nazista em mil novecentos e trinta e três e se instala em Princeton, nos Estados Unidos, onde passa o resto da vida, com o cabelo desgrenhado, sem meias, andando de bicicleta.", "local": {"texto": "Princeton, Nova Jersey", "ano": 1933},
  "animacao": CINE(lugar("universidade", "dourado", 0.5, "pan-dir", figuras=[fe(960, "andando", "feliz")]), close(EIN, "sorriso", camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Todo mundo quer saber: o que tem dentro dessa cabeça? Você mesmo acha a pergunta boba. Diz que não tem talento especial, só uma curiosidade apaixonada. E deixa escrito que não quer ser estudado nem venerado depois de morto.",
  "animacao": CINE(close(EIN, "sorriso", "serio", 0.5, 0.5, "push", "close", "esquerda"), texto("“SÓ UMA CURIOSIDADE APAIXONADA”", "Einstein, sobre si mesmo"), grade="noite")},

 {"texto": "Em Princeton, você passa os últimos vinte anos tentando uma teoria que una todas as forças da natureza. Não consegue. Os físicos mais jovens já te acham ultrapassado. Você continua, sozinho, com um lápis.",
  "animacao": CINE(lugar("universidade", "noite", 0.45, "push", figuras=[fe(960, "sentado", "preocupado")]), close(EIN, "cansado", "determinado", 0.5, camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "Na véspera da morte, você ainda pede os seus cálculos e os óculos. Até o fim, trabalha. Ao lado da cama, doze páginas de equações que nunca fecharam.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(EIN, "cansado", camera="push", luz="esquerda", enquadra="extremo"), grade="noite")},
 CAP(3, "O patologista com uma serra"),
 {"texto": "Dezoito de abril de mil novecentos e cinquenta e cinco. Você tem setenta e seis anos e um aneurisma na barriga que estourou. Recusa a cirurgia: quer ir com elegância. Morre de madrugada, murmurando palavras em alemão que a enfermeira não entende.", "local": {"texto": "Hospital de Princeton", "ano": 1955},
  "animacao": CINE(lugar("hospital", "noite", 0.35, "push"), close(EIN, "cansado", "fechado", 0.6, 0.7, "mao", "close", "esquerda"), close(ENF, "neutro", "triste", 0.5, camera="push", luz="direita"), grade="noite")},
 {"texto": "O patologista de plantão se chama Thomas Harvey. Quarenta e dois anos. Ele faz a autópsia de rotina. E então, sem pedir a ninguém, serra o seu crânio, retira o cérebro e o coloca num pote de formol.",
  "animacao": CINE(close(HARVEY, "neutro", "determinado", 0.5, 0.4, "push", "close", "direita", marcas=[marca("nome", "THOMAS HARVEY", 8, 36), marca("livre", "PATOLOGISTA · 42 ANOS", 8, 46)]), lugar("sala-cirurgia", "noite", 0.7, "push"), detalhe("cranio", camera="push", flash=True), grade="sangue")},
 {"texto": "Ele também retira os seus olhos e os entrega ao seu oftalmologista, que os guarda num cofre de banco em Nova Jersey. Até onde se sabe, estão lá até hoje.",
  "animacao": CINE(close(HARVEY, "serio", 0.4, camera="mao", luz="direita", enquadra="extremo"), texto("OS OLHOS", "num cofre de banco, até hoje"), grade="sangue")},
 {"texto": "No dia seguinte, o seu filho Hans Albert lê no jornal que o cérebro do pai foi removido. Ele fica furioso. Harvey o convence, por telefone, de que é pela ciência. Que vai estudar o órgão e publicar os resultados. Hans aceita, com uma condição: só para a ciência, nunca para o espetáculo.",
  "animacao": CINE(detalhe("carta", 0.3, "push"), close(HANS, "surpresa", "raiva", 0.4, 0.6, "mao", "close", "esquerda", marcas=[marca("nome", "HANS ALBERT EINSTEIN", 8, 36), marca("livre", "O FILHO", 8, 46)]), close(HARVEY, "medo", "sorriso", 0.5, camera="push", luz="direita"), grade="noite")},
 {"texto": "Harvey pesa o cérebro: um quilo e duzentos e trinta gramas. Menos que a média de um homem adulto. Fotografa de todos os ângulos. Depois, corta em duzentos e quarenta blocos, e manda fatiar em lâminas finíssimas, mais de mil.",
  "animacao": CINE(c3("cerebro", ate=0.4), texto("1.230 GRAMAS", "abaixo da média", 0.65), texto("240 BLOCOS", "e mais de mil lâminas"), grade="frio")},
 {"texto": "Ele manda pedaços para alguns dos maiores neurologistas da época. E espera. Os relatórios voltam todos iguais: nada de especial. É um cérebro normal.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.5, "pan-esq", figuras=[fig("jaleco", 800, "parado", "neutro", seed=320), fig("jaleco", 1150, "apontando", "preocupado", seed=321)]), close(HARVEY, "determinado", "triste", 0.5, camera="push", luz="esquerda"), texto("“NADA DE ESPECIAL”", "os primeiros relatórios"), grade="noite")},

 CAP(4, "Quarenta anos no porta-malas"),
 {"texto": "Harvey não publica nada. É demitido do hospital. Perde a licença médica anos depois, por reprovar num exame. O casamento acaba. E ele carrega o cérebro com ele, de mudança em mudança: Filadélfia, Kansas, Missouri.",
  "animacao": CINE(lugar("hospital", "dia", 0.3, "pull", figuras=[fig("medico", 960, "andando", "preocupado", seed=302)]), lugar("cidade", "dourado", 0.6, "pan-dir", pessoa="andando"), close(HARVEY, "cansado", camera="mao", luz="direita"), grade="dourado")},
 {"texto": "Os potes ficam guardados numa caixa de cidra, debaixo de um refrigerador de cerveja. Por mais de vinte anos, quase ninguém sabe onde o cérebro de Einstein está.",
  "animacao": CINE(lugar("quarto-hotel", "noite", 0.5, "push"), detalhe("lampiao", camera="pull"), grade="noite")},
 {"texto": "Em mil novecentos e setenta e oito, um jornalista iniciante chamado Steven Levy recebe uma missão: achar o cérebro. Ele encontra Harvey em Wichita, no Kansas. O médico abre uma caixa e mostra dois potes de vidro com pedaços boiando. O repórter conta que quase caiu da cadeira.", "local": {"texto": "Wichita, Kansas", "ano": 1978},
  "animacao": CINE(close(JORNAL, "determinado", 0.3, camera="push", luz="esquerda", marcas=[marca("nome", "STEVEN LEVY", 8, 36), marca("livre", "JORNALISTA", 8, 46)]), close(HARVEY, "neutro", "sorriso", 0.5, 0.65, "mao", "close", "direita"), close(JORNAL, "neutro", "surpresa", 0.4, camera="push", luz="esquerda", flash=True), grade="noite")},
 {"texto": "A reportagem sai e o mundo redescobre o cérebro. Cientistas começam a pedir amostras. Harvey, que tinha setenta anos e trabalhava numa fábrica de plástico, passa a mandar fatias pelo correio, em potes de maionese.",
  "animacao": CINE(detalhe("carta", 0.4, "push"), lugar("laboratorio", "dia", camera="push", figuras=[fig("jaleco", 900, "surpresa" if False else "assustado", "assustado", seed=322)]), grade="dourado")},
 {"texto": "Em mil novecentos e noventa e sete, já com oitenta e quatro anos, Harvey atravessa os Estados Unidos de carro com um escritor, levando o cérebro no porta-malas, para entregar um pedaço à neta de Einstein, na Califórnia. Ela recusa. Não quer aquilo em casa.",
  "animacao": CINE(lugar("cidade", "dourado", 0.45, "pan-dir", pessoa="andando"), close(HARVEY_VELHO, "sorriso", "triste", 0.5, 0.75, "push", "close", "direita"), close(WITELSON, "serio", camera="push", luz="esquerda", enquadra="medio"), grade="dourado")},
 {"texto": "No ano seguinte, ele devolve o que restou ao hospital de Princeton, o mesmo de onde tirou. Diz que está aliviado. Morre em dois mil e sete, aos noventa e quatro anos.",
  "animacao": CINE(lugar("hospital", "dourado", 0.5, "push"), close(HARVEY_VELHO, "cansado", "sorriso", 0.5, camera="push", luz="esquerda"), grade="dourado")},

 {"texto": "Harvey nunca ganhou dinheiro com o cérebro. Recusou ofertas. Dizia que só queria fazer a coisa certa. Para a família Einstein, ele era um ladrão. Para alguns cientistas, um guardião. Ele mesmo, perto do fim, disse que não sabia se faria tudo de novo.",
  "animacao": CINE(close(HARVEY_VELHO, "serio", "triste", 0.5, 0.6, "push", "close", "direita"), texto("LADRÃO OU GUARDIÃO?"), grade="noite")},
 CAP(5, "O que acharam lá dentro"),
 {"texto": "E a ciência? Em mil novecentos e oitenta e cinco, a pesquisadora Marian Diamond, da Universidade da Califórnia, recebe quatro pedaços pelo correio. Ela conta as células.",
  "animacao": CINE(close(DIAMOND, "determinado", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "MARIAN DIAMOND", 8, 36), marca("livre", "NEUROANATOMISTA · BERKELEY", 8, 46)]), lugar("laboratorio", "noite", camera="push", figuras=[fig("jaleco", 960, "sentado", "neutro", seed=305)]), grade="frio")},
 {"texto": "Ela encontra, numa região, mais células de apoio por neurônio do que em outros cérebros. São as células gliais, que alimentam e limpam os neurônios. A manchete sai no mundo todo: o segredo do gênio.",
  "animacao": CINE(c3("neuronios", "CÉLULAS GLIAIS", 0.5), texto("“O SEGREDO DO GÊNIO”", "manchetes de 1985"), grade="frio")},
 {"texto": "Depois, vieram as críticas. Os cérebros de comparação eram de homens mais jovens, mortos em hospital de veteranos. A diferença podia ser só idade. O estudo não provava nada.",
  "animacao": CINE(close(DIAMOND, "sorriso", "serio", 0.5, 0.5, "push", "close", "esquerda"), close(NATHAN, "serio", camera="mao", luz="direita", marcas=[marca("livre", "OS CRÍTICOS", 8, 36)]), grade="noite")},
 {"texto": "Em mil novecentos e noventa e nove, a neurocientista Sandra Witelson, no Canadá, analisa as fotos e os pedaços e descobre algo mais chamativo: a região do seu cérebro ligada ao raciocínio espacial e matemático é quinze por cento mais larga que o normal, e falta um sulco que quase todo mundo tem.",
  "animacao": CINE(close(WITELSON, "determinado", 0.35, camera="push", luz="esquerda", marcas=[marca("nome", "SANDRA WITELSON", 8, 36), marca("livre", "NEUROCIENTISTA · CANADÁ", 8, 46)]), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="LOBO PARIETAL · +15%"), grade="frio")},
 {"texto": "Em dois mil e treze, com fotos que Harvey tinha guardado e ninguém tinha visto, outro grupo descreve mais dobras do que o normal na parte da frente do cérebro. A imprensa adora de novo.",
  "animacao": CINE(detalhe("carta", 0.4, "push"), sm("cabeca/regiao", regiao="frontal", quando=0.2, cor="amarelo", rotulo="MAIS DOBRAS"), grade="frio")},
 {"texto": "Aqui eu entro. Todos esses estudos têm o mesmo problema: é um cérebro só, comparado depois de já se saber que era de um gênio. Quando você procura algo especial, acha. É como ler o futuro na borra do café: sempre aparece um desenho.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "tudo", "quando": 0.2, "rotulo": "UM CÉREBRO SÓ", "cor": "amarelo"}}},
 {"texto": "Um psicólogo chamado Terence Hines revisou tudo em dois mil e catorze e concluiu: nenhum estudo mostra, de forma convincente, qualquer coisa que explique a genialidade de Einstein. O cérebro mais famoso do mundo pode ser, simplesmente, um cérebro.",
  "animacao": CINE(close(NATHAN, "serio", "determinado", 0.5, 0.5, "push", "close", "direita"), texto("“NADA CONVINCENTE”", "Terence Hines, 2014"), grade="frio")},

 CAP(6, "E a sua cabeça?"),
 {"texto": "Então, de onde veio Einstein? Provavelmente de uma mistura que não cabe num pote: a bússola aos cinco anos, a teimosia de largar a escola, dez anos pensando num só problema no escritório de patentes, e a liberdade de imaginar coisas que ninguém imaginava.",
  "animacao": CINE(detalhe("relogio", 0.3, "push"), close(EIN_JOVEM, "fechado", "sorriso", 0.5, 0.65, "push", "close", "esquerda"), c3("tunel"), grade="dourado")},
 {"texto": "O seu cérebro muda com o que você faz com ele. Músicos têm regiões de audição maiores. Taxistas de Londres têm o hipocampo maior. A dobra a mais de Einstein pode ser causa da genialidade, ou consequência de sessenta anos pensando em física.",
  "animacao": CINE(c3("neuronios", "PLASTICIDADE", 0.5), sm("cabeca/regiao", regiao="hipocampo", quando=0.2, cor="ciano", rotulo="O CÉREBRO MUDA"), grade="frio")},
 {"texto": "Hoje, pedaços do cérebro estão num museu na Filadélfia, outros num museu de Londres, e as lâminas restantes foram doadas em dois mil e dez ao Museu Nacional de Saúde e Medicina, nos Estados Unidos. Você pode ir lá e ver fatias de Einstein numa vitrine. Ele não queria. Está lá mesmo assim.",
  "animacao": CINE(lugar("universidade", "dia", 0.5, "grua", pessoa="andando"), detalhe("cranio", camera="push"), grade="dourado")},
 {"texto": "E o que Einstein pediu, ninguém respeitou. Pensa nisso: você acha certo estudar o cérebro de alguém que disse que não queria?",
  "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Foi certo guardar o cérebro dele?", "a": "Sim, pela ciência", "b": "Não, ele não quis"}},
 {"texto": "Pensa.", "animacao": {"tipo": "contagem"}},
 {"texto": "Me conta nos comentários. E lembra: a próxima grande ideia não vai sair de um pote. Vai sair de uma cabeça como a sua, fazendo uma pergunta que ninguém fez.",
  "animacao": CINE(close(EIN, "sorriso", 0.6, camera="push", luz="esquerda"), detalhe("cranio", camera="pull"), grade="dourado")},
 {"texto": "No próximo episódio: e se você fosse criado trancado num porão, sem ver ninguém, até os dezesseis anos? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Roubassem o Seu Cérebro Depois de Morto? (O Cérebro de Einstein)",
 "descricao": "Einstein pediu para ser cremado. Sete horas depois da morte, o patologista Thomas Harvey serrou o crânio dele, tirou o cérebro sem autorização e passou 40 anos carregando os pedaços em potes, de mudança em mudança, até num porta-malas atravessando os Estados Unidos. Neste episódio da série E se fosse a sua cabeça?, você vive a história do cérebro mais famoso do mundo, e descobre o que a ciência achou (ou não achou) dentro dele.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Levy, S. (1978). My Search for Einstein's Brain. New Jersey Monthly.\n- Paterniti, M. (2000). Driving Mr. Albert: A Trip Across America with Einstein's Brain.\n- Abraham, C. (2001). Possessing Genius: The Bizarre Odyssey of Einstein's Brain.\n- Diamond, M. C. e colegas (1985). On the brain of a scientist: Albert Einstein. Experimental Neurology.\n- Witelson, S. F., Kigar, D. L. e Harvey, T. (1999). The exceptional brain of Albert Einstein. The Lancet.\n- Falk, D., Lepore, F. E. e Noe, A. (2013). The cerebral cortex of Albert Einstein. Brain.\n- Hines, T. (2014). Neuromythology of Einstein's brain. Brain and Cognition.\n- Isaacson, W. (2007). Einstein: Sua Vida, Seu Universo." + FIM_DESC,
 "tags": ["cérebro de Einstein", "Albert Einstein", "Thomas Harvey", "neurociência", "gênio", "história da ciência", "casos reais", "e se você", "psicologia", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "Roubaram o cérebro", "destaque": "de Einstein", "selo": "CASO REAL"},
}
salvar("014", "E se roubassem o seu cérebro depois de morto?", cenas, "misterio2", meta)

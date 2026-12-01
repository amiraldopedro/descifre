import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

SILV = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#E3B48E", "idade": 0.5, "seed": 501}
SILV_DOENTE = dict(SILV, idade=0.75, suor=True)
IGN = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#E3B48E", "idade": 0.45, "seed": 502, "oculos": True}
ELIS = {"cabelo": "longo", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#E3B48E", "idade": 0.4, "seed": 503}
LUGARESI = {"cabelo": "careca", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.65, "seed": 504, "oculos": True}
GAMBETTI = {"cabelo": "repartido", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 505}
PRUSINER = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.6, "seed": 506, "oculos": True}
RANDY = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F7DCC8", "idade": 0.1, "seed": 507}
MAX = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.5, "seed": 508}
MED = {"cabelo": "coque", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.4, "seed": 509}
fs = lambda x, pose="parado", rosto="neutro", **k: fig("comum", x, pose, rosto, seed=501, **k)

cenas = [
 {"texto": "Você se deita. Fecha os olhos. E nada acontece.", "capitulo": "Abertura",
  "animacao": CINE(sm("anima/quarto", 0.5, cenario="quarto", luz="apagada", pose="deitado", olhos="abertos", camera="aproxima"), close(SILV, "neutro", "fechado", 0.3, camera="push", luz="esquerda"), grade="noite")},
 {"texto": "Amanhã também não. Nem depois. Nem nunca mais.",
  "animacao": CINE(detalhe("relogio", 0.5, "push", forca=1.4), close(SILV_DOENTE, "fechado", "medo", 0.4, camera="mao", luz="esquerda", enquadra="extremo"), grade="noite")},
 {"texto": "Em alguns meses, o seu corpo vai desistir. E não existe remédio, cirurgia ou médico no mundo que consiga te fazer dormir.", "lofi": "forte",
  "animacao": CINE(sm("cabeca/regiao", 0.6, regiao="hipocampo", acao="apagar", quando=0.2, cor="vermelho"), lugar("hospital", "noite", camera="pull"), grade="sangue")},
 {"texto": "Esta é a história real de uma família italiana que carrega, há mais de duzentos anos, a doença mais rara e mais cruel do sono. E do que ela ensina sobre o que acontece na sua cabeça toda noite.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.45, "grua"), texto("E SE VOCÊ NUNCA MAIS", "CONSEGUISSE DORMIR?"), grade="noite")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O médico que não dormia"),
 {"texto": "Veneza, mil novecentos e oitenta e quatro. Você se chama Silvano. Tem cinquenta e três anos, é um homem elegante, de família boa, que gosta de festas e de dançar. E há semanas você não consegue dormir.", "local": {"texto": "Veneza, Itália", "ano": 1984},
  "animacao": CINE(lugar("cidade", "noite", 0.45, "grua", luz=True, figuras=[fs(960, "dancando", "feliz")]), close(SILV, "sorriso", "cansado", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "SILVANO", 8, 36), marca("idade", "53 ANOS", 8, 46)]), grade="noite")},
 {"texto": "Primeiro, foram as pupilas: as pessoas comentavam que os seus olhos pareciam dois pontos. Depois, o suor sem motivo. Depois, as noites em claro. Você sabe exatamente o que é. Você viu a sua mãe e as suas duas irmãs morrerem disso.",
  "animacao": CINE(close(SILV, "neutro", 0.3, camera="push", luz="direita", enquadra="extremo"), close(SILV_DOENTE, "cansado", "medo", 0.5, 0.7, "mao", "close", "esquerda"), lugar("hospital", "noite", camera="pull", figuras=[fig("anos30mulher", 700, "sentado", "fechado", seed=510), fig("anos30mulher", 1000, "sentado", "fechado", seed=511)]), grade="noite")},
 {"texto": "Na sua família, a doença tem apelido. Todo mundo sabe que ela existe desde sempre. Um antepassado, um médico veneziano, morreu assim em mil setecentos e sessenta e cinco. Desde então, em cada geração, alguns param de dormir por volta dos cinquenta anos, e morrem em menos de um ano.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.4, "pan-dir", multidao={"n": 8, "traje": "puritano", "pose": "parado", "rosto": "preocupado"}), detalhe("carta", 0.7, "push"), texto("DESDE 1765", "em cada geração, alguém"), grade="dourado")},
 {"texto": "A família chama de a maldição. Os médicos chamavam de encefalite, de depressão, de alcoolismo, de esquizofrenia. Ninguém nunca acertou. E ninguém nunca olhou de perto.",
  "animacao": CINE(close(ELIS, "triste", 0.4, camera="push", luz="direita"), texto("“A MALDIÇÃO”", "o nome que a família usava"), grade="noite")},
 {"texto": "Você decide fazer diferente. Procura um sobrinho, Ignazio Roiter, que é médico. E faz um pedido: me estude. Filme tudo. E, quando eu morrer, mande o meu cérebro para quem puder entender.",
  "animacao": CINE(close(IGN, "neutro", "surpresa", 0.5, 0.5, "push", "close", "esquerda", marcas=[marca("nome", "IGNAZIO ROITER", 8, 36), marca("livre", "MÉDICO · O SOBRINHO", 8, 46)]), close(SILV_DOENTE, "determinado", camera="mao", luz="direita"), texto("“QUANDO EU MORRER, MANDE O MEU CÉREBRO”", "o pedido de Silvano"), grade="noite")},

 {"texto": "Antes de você, a sua irmã mais velha morreu em mil novecentos e setenta e três, depois de meses sem dormir, internada como louca. A outra, em mil novecentos e setenta e oito. Os médicos escreveram na ficha: distúrbio psiquiátrico. Você jurou que com você seria diferente.",
  "animacao": CINE(lugar("hospital", "noite", 0.4, "push", figuras=[fig("anos30mulher", 960, "sentado", "fechado", seed=510)]), close(dict(ELIS, idade=0.6, suor=True), "cansado", "fechado", 0.5, 0.75, "mao", "close", "esquerda"), close(SILV, "triste", "determinado", 0.5, camera="push", luz="direita"), grade="noite")},
 CAP(2, "Oito meses"),
 {"texto": "Roiter te leva à clínica do sono da Universidade de Bolonha, do professor Elio Lugaresi, um dos maiores especialistas em sono da Europa. Eles colocam eletrodos na sua cabeça e te observam por noites inteiras.", "local": {"texto": "Bolonha, Itália", "ano": 1984},
  "animacao": CINE(lugar("universidade", "noite", 0.35, "grua"), close(LUGARESI, "determinado", 0.6, camera="push", luz="esquerda", marcas=[marca("nome", "ELIO LUGARESI", 8, 36), marca("livre", "CLÍNICA DO SONO · BOLONHA", 8, 46)]), lugar("laboratorio", "noite", camera="push", figuras=[fs(900, "sentado", "preocupado"), fig("jaleco", 1200, "apontando", "neutro", seed=504)]), grade="noite")},
 {"texto": "O que eles veem não existe nos livros. O seu cérebro tenta dormir e não consegue passar da primeira fase. Nunca chega ao sono profundo. Nunca chega ao sono dos sonhos. Você fica numa terra de ninguém, entre acordado e dormindo, o tempo todo.",
  "animacao": CINE(c3("neuronios", "SEM SONO PROFUNDO", 0.5), close(SILV_DOENTE, "cansado", camera="push", luz="esquerda", enquadra="extremo"), grade="frio")},
 {"texto": "Você passa a sonhar acordado. Faz gestos de quem penteia o cabelo, de quem faz a barba, de quem brinda numa festa. São sonhos vazando para o dia, porque a noite não existe mais.",
  "animacao": CINE(close(SILV_DOENTE, "fechado", "sorriso", 0.4, 0.5, "mao", "close", "direita"), lugar("quarto-hotel", "noite", camera="push"), grade="noite")},
 {"texto": "A pressão sobe e desce sem controle. A temperatura também. O coração dispara sem motivo. O corpo perde peso. Os médicos tentam sedativos, os mais fortes que existem. Eles pioram tudo: você fica num coma agitado, sem dormir.",
  "animacao": CINE(close(MED, "determinado", "medo", 0.5, 0.45, "push", "close", "esquerda"), close(SILV_DOENTE, "dor", "grito", 0.5, camera="mao", luz="direita", forca=1.5, flash=True), grade="sangue")},
 {"texto": "Você sabe que vai morrer. Pede que filmem. Nas gravações, você aparece de pijama, magro, com o olhar perdido, repetindo gestos de uma vida que já não consegue viver.",
  "animacao": CINE(lugar("hospital", "noite", 0.5, "push", figuras=[fs(960, "parado", "fechado")]), close(SILV_DOENTE, "cansado", camera="push", luz="esquerda"), grade="noite")},
 {"texto": "Oito meses depois do início dos sintomas, em julho de mil novecentos e oitenta e quatro, você morre. O seu cérebro é retirado e embarcado para os Estados Unidos, como você pediu.",
  "animacao": CINE(close(SILV_DOENTE, "cansado", "fechado", 0.5, 0.6, "push", "close", "esquerda"), preto("JULHO DE 1984"), grade="noite")},

 {"texto": "O sobrinho Roiter vai mais longe: reconstrói a árvore da família desde o século dezoito, registro por registro, em paróquias de Veneza e do interior. Encontra mais de trinta mortes com a mesma descrição: suor, pupilas pequenas, insônia, delírio, morte em meses. Sempre adultos. Sempre por volta dos cinquenta.",
  "animacao": CINE(detalhe("carta", 0.4, "push"), lugar("vila-medieval", "noite", 0.7, "grua"), close(IGN, "determinado", "triste", 0.5, camera="push", luz="esquerda"), grade="noite")},
 CAP(3, "Buracos no cérebro"),
 {"texto": "Em Cleveland, o neuropatologista Pierluigi Gambetti abre o pote. Corta o cérebro em fatias. E encontra algo que o deixa sem fala.", "local": {"texto": "Cleveland, Estados Unidos", "ano": 1985},
  "animacao": CINE(lugar("laboratorio", "noite", 0.4, "push", figuras=[fig("jaleco", 960, "apontando", "neutro", seed=505)]), close(GAMBETTI, "neutro", "surpresa", 0.5, camera="push", luz="direita", marcas=[marca("nome", "PIERLUIGI GAMBETTI", 8, 36), marca("livre", "NEUROPATOLOGISTA", 8, 46)]), grade="frio")},
 {"texto": "O cérebro está quase todo normal. Mas uma estrutura pequena, no centro, chamada tálamo, está destruída. Cheia de buracos, como uma esponja. Em algumas partes, mais de noventa por cento das células sumiram.",
  "animacao": CINE(sm("cabeca/regiao", 0.7, regiao="hipocampo", acao="apagar", quando=0.25, rotulo="TÁLAMO · 90% DESTRUÍDO"), close(GAMBETTI, "surpresa", camera="mao", luz="direita"), grade="sangue")},
 {"texto": "Deixa eu explicar o que é o tálamo. Ele fica bem no meio da sua cabeça e funciona como a central telefônica do cérebro: tudo o que os sentidos captam passa por ele antes de chegar à consciência. E é ele que, à noite, abaixa o volume do mundo para você conseguir dormir.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "hipocampo", "quando": 0.2, "rotulo": "O TÁLAMO", "cor": "amarelo"}}},
 {"texto": "Sem o tálamo, a central nunca desliga. O corpo fica em alerta permanente: suor, pressão, coração. E o sono, que precisa dessa pausa, simplesmente não acontece.", "quem": "cifrinho",
  "animacao": {"tipo": "cena3d", "nome": "neuronios", "texto": "A CENTRAL NUNCA DESLIGA"}},
 {"texto": "Em mil novecentos e oitenta e seis, Lugaresi e Gambetti publicam o caso numa das revistas médicas mais importantes do mundo. Dão um nome à doença: insônia familiar fatal. Pela primeira vez em duzentos anos, a maldição tem um nome científico.",
  "animacao": CINE({"tipo": "documento"} if False else detalhe("carta", 0.5, "push"), texto("INSÔNIA FAMILIAR FATAL", "New England Journal of Medicine, 1986"), grade="frio")},

 CAP(4, "A proteína que se dobra errado"),
 {"texto": "Mas o que causava os buracos? A resposta vem de outro lugar. Na Califórnia, o médico Stanley Prusiner estuda há anos doenças estranhas que deixam o cérebro esponjoso: a doença da vaca louca, o kuru dos canibais da Nova Guiné, a doença de Creutzfeldt-Jakob.", "local": {"texto": "São Francisco", "ano": 1982},
  "animacao": CINE(close(PRUSINER, "determinado", 0.4, camera="push", luz="esquerda", marcas=[marca("nome", "STANLEY PRUSINER", 8, 36), marca("livre", "NEUROLOGISTA · UCSF", 8, 46)]), lugar("laboratorio", "dia", camera="push", figuras=[fig("jaleco", 900, "sentado", "neutro", seed=506)]), grade="frio")},
 {"texto": "Prusiner tem uma ideia que todo mundo acha absurda: não é vírus, não é bactéria. É uma proteína. Uma proteína que existe normalmente no seu cérebro, mas que, dobrada do jeito errado, vira uma espécie de molde: toca as vizinhas e as dobra errado também. Em cadeia. Ele chama de príon.",
  "animacao": CINE(c3("cristais", ate=0.5), c3("neuronios", "PRÍON · O MOLDE ERRADO"), grade="frio")},
 {"texto": "Riram dele por anos. Em mil novecentos e noventa e sete, ele ganha o Prêmio Nobel.",
  "animacao": CINE(close(PRUSINER, "serio", "sorriso", 0.5, 0.5, "push", "close", "esquerda"), texto("PRÊMIO NOBEL", "1997"), grade="dourado")},
 {"texto": "Em mil novecentos e noventa e dois, a equipe de Gambetti encontra o defeito: uma única letra trocada no gene da proteína do príon. Uma mutação herdada. Quem nasce com ela tem cinquenta por cento de chance de passar para cada filho. E quase cem por cento de chance de adoecer.",
  "animacao": CINE(close(GAMBETTI, "determinado", 0.4, camera="push", luz="direita"), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="vermelho", rotulo="UMA LETRA TROCADA"), grade="sangue")},
 {"texto": "A família de Silvano é a maior do mundo com essa mutação. Mas não é a única. Hoje se conhecem umas sessenta famílias, em vários países, inclusive no Brasil. Alguns poucos casos aparecem sem herança nenhuma, do nada.",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "grua", multidao={"n": 12, "traje": "comum", "pose": "parado", "rosto": "neutro"}), texto("CERCA DE 60 FAMÍLIAS", "no mundo"), grade="frio")},

 {"texto": "E a parte mais inquietante: os príons são indestrutíveis. Sobrevivem a fervura, álcool, formol e radiação. Instrumentos cirúrgicos usados num paciente já transmitiram a doença a outros, mesmo depois de esterilizados. Por isso, em alguns países, quem tem a mutação na família não pode doar sangue.",
  "animacao": CINE(lugar("sala-cirurgia", "noite", 0.45, "push"), detalhe("picador", 0.7, "pan-dir"), texto("INDESTRUTÍVEL", "fervura, álcool, formol, radiação"), grade="sangue")},
 CAP(5, "A família que sabe"),
 {"texto": "Agora pensa na sua família. Imagina crescer sabendo que uma moeda foi jogada no dia em que você nasceu. Cara, você vive. Coroa, por volta dos cinquenta anos, você para de dormir.",
  "animacao": CINE(close(ELIS, "neutro", "medo", 0.5, 0.5, "push", "close", "direita"), close(RANDY, "sorriso", camera="push", luz="esquerda", enquadra="medio"), grade="noite")},
 {"texto": "Existe um teste genético. Muitos membros da família não querem fazer. Preferem não saber. Outros fazem, descobrem que têm a mutação, e passam a viver com um relógio.",
  "animacao": CINE(detalhe("relogio", 0.45, "push"), close(ELIS, "medo", "determinado", 0.5, camera="mao", luz="direita"), grade="noite")},
 {"texto": "Nos Estados Unidos, uma mulher chamada Sonia Vallabh viu a mãe morrer da doença em dois mil e dez, aos cinquenta e dois anos. Fez o teste. Positivo. Ela e o marido, Eric, largaram as carreiras, voltaram para a universidade e viraram cientistas, para tentar inventar um remédio antes que a doença chegue nela.", "local": {"texto": "Boston", "ano": 2011},
  "animacao": CINE(close({"cabelo": "longo", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.3, "seed": 520}, "triste", "determinado", 0.5, 0.5, "push", "close", "esquerda", marcas=[marca("nome", "SONIA VALLABH", 8, 36), marca("livre", "CIENTISTA · PORTADORA", 8, 46)]), lugar("laboratorio", "dia", camera="push", figuras=[fig("jaleco", 850, "apontando", "neutro", seed=520), fig("jaleco", 1150, "ouvindo", "neutro", seed=521)]), grade="frio")},
 {"texto": "Hoje eles lideram um laboratório em Harvard e no MIT, e um dos remédios que ajudaram a criar está em teste. Ela ainda não adoeceu. A corrida continua.",
  "animacao": CINE(lugar("universidade", "dia", 0.5, "grua"), texto("A CORRIDA CONTINUA"), grade="frio")},

 {"texto": "Na Itália, a família de Silvano criou uma associação, deu entrevistas, abriu os arquivos. Alguns ainda preferem não ser identificados: têm medo de perder emprego, seguro, casamento. A maldição saiu do segredo. O medo, não.",
  "animacao": CINE(lugar("cidade", "dourado", 0.5, "pan-esq", multidao={"n": 7, "traje": "comum", "pose": "falando", "rosto": "preocupado"}), close(ELIS, "determinado", "triste", 0.5, camera="push", luz="direita"), grade="dourado")},
 CAP(6, "O que o sono faz com você"),
 {"texto": "Agora, a pergunta que o caso de Silvano responde: por que a gente morre sem dormir? Durante décadas, ninguém sabia para que o sono servia. Parecia um desperdício: um terço da vida de olhos fechados, indefeso.",
  "animacao": CINE(sm("anima/quarto", 0.5, cenario="quarto", luz="apagada", pose="deitado", olhos="fechados", camera="cima"), c3("cabeca"), grade="noite")},
 {"texto": "Hoje se sabe. Enquanto você dorme, o cérebro se limpa: um sistema de canais abre e lava os resíduos do dia, inclusive as proteínas que, acumuladas, causam Alzheimer. Em dois mil e treze, pesquisadores mostraram que isso acontece dez vezes mais durante o sono.",
  "animacao": CINE(sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="ciano", rotulo="A LIMPEZA NOTURNA"), grade="frio")},
 {"texto": "Também é no sono que a memória é arquivada, que o sistema de defesa se ajusta, que a temperatura, a pressão e os hormônios se acertam. Sem sono, tudo isso desanda ao mesmo tempo. Foi exatamente isso que aconteceu com Silvano.",
  "animacao": CINE(c3("neuronios", "MEMÓRIA · DEFESA · HORMÔNIOS", 0.5), close(SILV_DOENTE, "cansado", camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Em mil novecentos e sessenta e cinco, um estudante americano de dezessete anos, Randy Gardner, ficou onze dias acordado para uma feira de ciências. Teve alucinações, paranoia, esqueceu o que estava fazendo no meio das frases. Depois dormiu catorze horas e se recuperou. Ele tinha um tálamo. Silvano, não.",
  "animacao": CINE(close(RANDY, "cansado", "medo", 0.5, 0.5, "mao", "close", "direita", marcas=[marca("nome", "RANDY GARDNER", 8, 36), marca("livre", "11 DIAS ACORDADO · 1965", 8, 46)]), close(RANDY, "cansado", "sorriso", 0.5, camera="push", luz="direita"), grade="dourado")},

 CAP(7, "E a sua cabeça?"),
 {"texto": "Você provavelmente nunca vai ter insônia familiar fatal. Ela atinge uma pessoa em cada milhão. Mas você tem o mesmo tálamo, e ele faz a mesma coisa toda noite: desliga o mundo para você consertar a cabeça.",
  "animacao": CINE(sm("cabeca/regiao", 0.6, regiao="hipocampo", quando=0.2, cor="amarelo", rotulo="O SEU TÁLAMO"), sm("anima/quarto", cenario="quarto", luz="apagada", pose="deitado", olhos="fechados", efeito="zzz", camera="rosto"), grade="noite")},
 {"texto": "Quando você dorme cinco horas por semanas seguidas, você está fazendo, devagar e em miniatura, o que a doença fez com Silvano em oito meses: deixando a limpeza por fazer.",
  "animacao": CINE(detalhe("relogio", 0.4, "push"), close(SILV, "neutro", "serio", 0.5, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Silvano pediu para ser filmado e estudado para que a maldição da família dele virasse ciência. Virou. Hoje, graças a ele, existe o nome, o gene, o teste e a corrida pelo remédio.",
  "animacao": CINE(close(SILV, "sorriso", 0.5, camera="push", luz="esquerda"), lugar("laboratorio", "dia", camera="pull", figuras=[fig("jaleco", 900, "apontando", "feliz", seed=505)]), grade="dourado")},
 {"texto": "Me conta nos comentários: quantas horas você dormiu esta noite?", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Quantas horas você dormiu?", "a": "7 ou mais", "b": "Menos de 6"}},
 {"texto": "No próximo episódio: e se tirassem metade do seu cérebro, e você continuasse normal? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Nunca Mais Conseguisse Dormir? (Insônia Familiar Fatal)",
 "descricao": "Uma família de Veneza carrega há mais de 200 anos uma mutação que, por volta dos 50 anos, faz a pessoa parar de dormir. Para sempre. Em 1984, Silvano pediu para ser filmado e estudado até a morte, e o cérebro dele revelou a doença mais rara e cruel do sono. Neste episódio da série E se fosse a sua cabeça?, você vive o caso da insônia familiar fatal e descobre o que o sono faz com o seu cérebro toda noite.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Lugaresi, E. e colegas (1986). Fatal familial insomnia and dysautonomia with selective degeneration of thalamic nuclei. New England Journal of Medicine.\n- Medori, R. e colegas (1992). Fatal familial insomnia, a prion disease with a mutation at codon 178 of the prion protein gene. New England Journal of Medicine.\n- Prusiner, S. B. (1982). Novel proteinaceous infectious particles cause scrapie. Science.\n- Max, D. T. (2006). The Family That Couldn't Sleep: A Medical Mystery.\n- Xie, L. e colegas (2013). Sleep drives metabolite clearance from the adult brain. Science.\n- Vallabh, S. M. e Minikel, E. V. (Broad Institute): Prion Alliance.\n- Gulevich, G., Dement, W. e Johnson, L. (1966). Psychiatric and EEG observations on a case of prolonged (264 hours) wakefulness." + FIM_DESC,
 "tags": ["insônia familiar fatal", "não conseguir dormir", "príon", "tálamo", "sono", "Silvano", "doença rara", "casos reais", "e se você", "neurociência", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "A família que não", "destaque": "consegue dormir", "selo": "CASO REAL"},
}
salvar("016", "E se você nunca mais conseguisse dormir?", cenas, "suspense3", meta)

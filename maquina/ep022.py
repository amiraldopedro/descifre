import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

FRAU = {"cabelo": "coque", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.4, "seed": 1101, "chapeu": "touca"}
MARIDO = {"cabelo": "curto", "barba": "cheia", "cabeloCor": "#4A3324", "pele": "#E3B48E", "idade": 0.45, "seed": 1102}
MEDICO = {"cabelo": "careca", "barba": "cavanhaque", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.7, "seed": 1103, "chapeu": "capotain"}
PREFEITO = {"cabelo": "repartido", "barba": "cheia", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.55, "seed": 1104, "chapeu": "capotain"}
PADRE = {"cabelo": "careca", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.65, "seed": 1105}
WALLER = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 1106, "oculos": True}
PROF = {"cabelo": "longo", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.4, "seed": 1107}
ff = lambda x, pose="dancando", rosto="neutro", seed=1101, **k: fig("camponesa", x, pose, rosto, seed=seed, **k)

cenas = [
 {"texto": "Você está no meio da rua, numa manhã de julho. E começa a dançar.", "capitulo": "Abertura",
  "animacao": CINE(lugar("vila-medieval", "dia", 0.5, "grua", figuras=[ff(960, "dancando", "neutro")]), close(FRAU, "neutro", "medo", 0.5, camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Não tem música. Você não quer dançar. Mas os seus pés não param. Uma hora. Seis horas. Um dia inteiro. Até cair.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "pan-dir", figuras=[ff(960, "dancando", "assustado", intensidade=1.2)]), close(dict(FRAU, suor=True), "dor", "cansado", 0.5, camera="mao", luz="direita", enquadra="extremo"), grade="dourado")},
 {"texto": "E, quando você acorda, levanta e dança de novo. E outras pessoas começam a dançar com você. Dezenas. Depois, centenas. Até morrerem.", "lofi": "forte",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.55, "grua", multidao={"n": 14, "traje": "camponesa", "pose": "dancando", "rosto": "grito", "contagio": True, "entra": 0.1}), preto(), grade="sangue")},
 {"texto": "Esta é a história real da praga da dança de mil quinhentos e dezoito. E do que ela ensina sobre o poder que a sua mente tem sobre o seu corpo, e sobre o corpo dos outros.",
  "animacao": CINE(detalhe("carta", 0.4, "pull"), texto("E SE VOCÊ DANÇASSE", "SEM CONSEGUIR PARAR?"), grade="noite")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "Frau Troffea"),
 {"texto": "Estrasburgo, hoje na França, na época parte do Sacro Império. Julho de mil quinhentos e dezoito. Você se chama Frau Troffea. Mora numa rua estreita perto do rio, com o seu marido. E, numa manhã, sai de casa e começa a dançar.", "local": {"texto": "Estrasburgo", "ano": 1518},
  "animacao": CINE(lugar("vila-medieval", "dia", 0.4, "grua", figuras=[ff(960, "dancando", "neutro")]), close(FRAU, "neutro", camera="push", luz="esquerda", marcas=[marca("nome", "FRAU TROFFEA", 8, 36), marca("data", "JULHO DE 1518", 8, 46)]), grade="dourado")},
 {"texto": "O seu marido grita para você parar. Os vizinhos riem. Depois param de rir. Você dança a manhã inteira, a tarde inteira, até a noite. Os pés sangram. Você cai, dorme algumas horas no chão, acorda e continua.",
  "animacao": CINE(close(MARIDO, "raiva", "medo", 0.5, 0.4, "push", "close", "direita"), lugar("vila-medieval", "noite", 0.75, "pan-esq", figuras=[ff(960, "dancando", "assustado", intensidade=1.3), fig("campones", 600, "apontando", "assustado", seed=1102)]), close(dict(FRAU, suor=True), "cansado", camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "Seis dias. Você dança por seis dias. No fim da semana, outras pessoas começam a dançar. Primeiro, umas trinta. Em agosto, o relato das crônicas da cidade fala de quatrocentas pessoas dançando nas ruas, nas praças, nos salões.",
  "animacao": CINE(detalhe("relogio", 0.3, "push"), lugar("vila-medieval", "dourado", 0.75, "grua", multidao={"n": 14, "traje": "camponesa", "pose": "dancando", "rosto": "assustado", "contagio": True, "entra": 0.05}), texto("400 PESSOAS", "dançando em agosto"), grade="dourado")},
 {"texto": "Não é uma festa. As crônicas descrevem gente gritando por socorro enquanto dança. Gente com os olhos virados. Gente que dança até o coração parar. Alguns relatos falam de quinze mortos por dia no pior momento. Historiadores discutem o número. Mas que morreram, morreram.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.45, "mao", multidao={"n": 12, "traje": "camponesa", "pose": "dancando", "rosto": "grito", "intensidade": 1.4}, forca=1.3), close(FRAU, "grito", 0.75, camera="mao", luz="direita", forca=1.5), texto("ATÉ 15 MORTOS POR DIA", "segundo algumas crônicas"), grade="sangue")},

 {"texto": "Quem eram os dançarinos? As crônicas dizem: gente pobre, em maioria. Muitas mulheres. Serventes, lavadeiras, viúvas. As pessoas que mais sofriam com a fome daquele ano e que menos tinham a quem recorrer.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.5, "pan-dir", multidao={"n": 10, "traje": "camponesa", "pose": "dancando", "rosto": "preocupado"}), close(FRAU, "cansado", "triste", 0.5, camera="push", luz="esquerda"), grade="noite")},
 CAP(2, "Sangue quente"),
 {"texto": "A cidade entra em pânico. O conselho municipal chama os médicos. E os médicos da época dão o diagnóstico que a medicina da época permite: sangue quente. Um desequilíbrio dos humores, causado pelo calor do verão. O tratamento: deixar dançar até passar.",
  "animacao": CINE(lugar("governo", "noite", 0.4, "push", figuras=[fig("puritano", 800, "falando", "preocupado", seed=1103), fig("puritano", 1100, "ouvindo", "preocupado", seed=1104)]), close(MEDICO, "serio", "determinado", 0.5, camera="push", luz="direita", marcas=[marca("livre", "OS MÉDICOS DA CIDADE", 8, 36)]), texto("“SANGUE QUENTE”", "o diagnóstico de 1518"), grade="noite")},
 {"texto": "Então a cidade faz uma coisa que, cinco séculos depois, ainda parece inacreditável. Monta palcos de madeira nas praças. Abre os salões das guildas. Contrata músicos. E paga dançarinos profissionais para dançar junto, segurando os doentes para eles não caírem.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "grua", multidao={"n": 14, "traje": "camponesa", "pose": "dancando", "rosto": "assustado"}, luz=True), close(PREFEITO, "determinado", camera="push", luz="esquerda", marcas=[marca("livre", "O CONSELHO DA CIDADE", 8, 36)]), grade="dourado")},
 {"texto": "Deu tudo errado. Com música e palco, mais gente entrou na dança. A epidemia explodiu. Em poucos dias, o conselho desmonta tudo, proíbe música e dança na cidade inteira, e muda de ideia sobre a causa.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.5, "mao", multidao={"n": 14, "traje": "camponesa", "pose": "dancando", "rosto": "grito", "intensidade": 1.5}, forca=1.4), close(PREFEITO, "determinado", "medo", 0.5, camera="push", luz="esquerda"), grade="sangue")},
 {"texto": "Agora, dizem, não é doença. É castigo. A culpa é de São Vito, um santo que, segundo a crença da região, amaldiçoava com a dança quem o ofendesse. Os dançarinos são colocados em carroças e levados a um santuário nas montanhas, a mais de cinquenta quilômetros.",
  "animacao": CINE(close(PADRE, "serio", 0.4, camera="push", luz="direita", marcas=[marca("livre", "A MALDIÇÃO DE SÃO VITO", 8, 36)]), lugar("acampamento", "dourado", 0.75, "pan-dir", figuras=[fig("camponesa", 700, "andando", "preocupado", seed=1110), fig("campones", 1000, "andando", "preocupado", seed=1111), fig("camponesa", 1250, "dancando", "assustado", seed=1101)]), lugar("vila-medieval", "noite", camera="push", luz=True), grade="dourado")},
 {"texto": "Lá, eles recebem sapatos vermelhos, benzidos com óleo e água benta. Uma missa. Uma cruz pintada nas solas. E alguma coisa acontece: a maioria para de dançar. No fim de setembro, a epidemia acabou.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "grua", figuras=[ff(900, "parado", "feliz"), fig("puritano", 1150, "falando", "neutro", seed=1105)]), close(FRAU, "cansado", "sorriso", 0.5, camera="push", luz="esquerda"), texto("SAPATOS VERMELHOS BENZIDOS", "e a dança parou"), grade="dourado")},

 {"texto": "O que as crônicas registram sobre você, Frau Troffea, termina aí. Você foi levada ao santuário, numa das primeiras carroças. Voltou. Se dançou de novo, se morreu jovem ou velha, ninguém anotou. Você é a primeira dançarina da história, e a sua vida cabe em quatro linhas.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(FRAU, "neutro", camera="pull", luz="esquerda", enquadra="medio"), grade="dourado")},
 CAP(3, "As explicações"),
 {"texto": "Durante quinhentos anos, as pessoas tentaram explicar. A primeira teoria moderna: envenenamento. Existe um fungo, o esporão do centeio, que cresce no trigo úmido e produz uma substância parecida com o LSD. Quem come pão contaminado tem alucinações, convulsões e espasmos.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.4, "push", figuras=[fig("jaleco", 960, "apontando", "neutro", seed=1120)]), c3("cristais", "ESPORÃO DO CENTEIO"), grade="frio")},
 {"texto": "O problema: esse veneno também corta a circulação. Quem está envenenado mal consegue ficar de pé, quanto mais dançar por dias. E o esporão não escolhe: envenenaria a cidade inteira, não quatrocentas pessoas de uma vez, em grupo, pelas ruas.",
  "animacao": CINE(close(WALLER, "serio", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "JOHN WALLER", 8, 36), marca("livre", "HISTORIADOR DA MEDICINA", 8, 46)]), texto("NÃO FECHA", "envenenado não dança seis dias"), grade="frio")},
 {"texto": "Outra teoria: era uma seita, um ritual religioso disfarçado. Também não fecha. As crônicas são claras: as pessoas não queriam dançar. Pediam ajuda. Choravam.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.5, "pan-esq", multidao={"n": 10, "traje": "camponesa", "pose": "dancando", "rosto": "grito"}), close(FRAU, "grito", camera="mao", luz="direita", enquadra="extremo"), grade="sangue")},
 {"texto": "A explicação mais aceita hoje foi defendida pelo historiador John Waller, em dois mil e oito. E ela é mais assustadora que veneno, porque não precisa de veneno. Precisa só de três ingredientes: desespero, crença e multidão.",
  "animacao": CINE(close(WALLER, "determinado", 0.5, camera="push", luz="esquerda"), texto("DESESPERO · CRENÇA · MULTIDÃO", "os três ingredientes"), grade="noite")},

 CAP(4, "Os três ingredientes"),
 {"texto": "Primeiro, o desespero. Mil quinhentos e dezoito foi um dos piores anos da história da região. Anos seguidos de colheitas ruins, fome, o preço do pão nas alturas. Varíola, sífilis e uma doença nova, a febre do suor, matando gente aos montes. Mendigos nas portas de todas as igrejas.",
  "animacao": CINE(lugar("vila-medieval", "noite", 0.45, "grua", multidao={"n": 10, "traje": "campones", "pose": "sentado", "rosto": "preocupado"}), close(MARIDO, "cansado", "triste", 0.5, camera="push", luz="direita"), texto("FOME · PESTE · FRIO", "1518"), grade="noite")},
 {"texto": "Segundo, a crença. Todo mundo em Estrasburgo sabia da maldição de São Vito. Era uma história contada há gerações: quem desagradasse ao santo seria condenado a dançar. Quando você acredita, de verdade, que uma maldição pode fazer o seu corpo dançar, o seu corpo já sabe o que fazer.",
  "animacao": CINE(close(PADRE, "serio", 0.4, camera="push", luz="esquerda"), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="vermelho", rotulo="A CRENÇA NO CORPO"), grade="noite")},
 {"texto": "Terceiro, a multidão. Uma pessoa dançando na rua é uma louca. Trinta é um sinal. Quatrocentas é uma prova. E ver com os próprios olhos é a forma mais forte de acreditar.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.55, "grua", multidao={"n": 14, "traje": "camponesa", "pose": "dancando", "rosto": "assustado", "contagio": True, "entra": 0.05}), c3("multidao"), grade="dourado")},
 {"texto": "Deixa eu explicar o que a ciência chama isso hoje: doença psicogênica em massa. Um estado de transe, em que a mente, sob pressão extrema e com uma crença forte, toma o controle do corpo e faz coisas que a pessoa não escolhe. Não é fingimento. A pessoa sofre de verdade. Os pés sangram de verdade. E se espalha pelo olhar, como um bocejo.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "frontal", "acao": "apagar", "quando": 0.3, "rotulo": "TRANSE · A MENTE NO CONTROLE", "cor": "amarelo"}}},
 {"texto": "E agora a parte que confirma a teoria: a cura. Quando a cidade montou palcos e contratou músicos, reforçou a crença, e a dança cresceu. Quando levou todo mundo ao santuário, deu sapatos benzidos e fez a missa, ofereceu exatamente o que a crença pedia para acabar. E acabou.", "quem": "cifrinho",
  "animacao": {"tipo": "cena3d", "nome": "multidao", "texto": "O RITUAL QUE CURA"}},

 {"texto": "Há uma pista a mais na direção de Waller: a dança não era qualquer dança. Testemunhas descrevem movimentos parecidos entre as pessoas, com braços erguidos e giros, como nas procissões religiosas da região. Quem entrava em transe dançava do jeito que já tinha visto. A mente usa o repertório que tem.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "grua", multidao={"n": 12, "traje": "camponesa", "pose": "dancando", "rosto": "neutro"}), close(WALLER, "determinado", camera="push", luz="esquerda"), grade="dourado")},
 CAP(5, "Não foi só uma vez"),
 {"texto": "Estrasburgo não foi a única. Houve pelo menos dez surtos de dança na Europa entre mil trezentos e setenta e quatro e mil quinhentos e dezoito, sempre em tempos de fome e peste, sempre perto do rio Reno. Em mil trezentos e setenta e quatro, milhares dançaram de Aachen a Colônia, por meses.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.5, "pan-dir", multidao={"n": 12, "traje": "campones", "pose": "dancando", "rosto": "assustado"}), texto("10 SURTOS", "entre 1374 e 1518, no vale do Reno"), grade="dourado")},
 {"texto": "E não parou no século dezesseis. Em mil novecentos e sessenta e dois, numa escola em Tanganica, hoje Tanzânia, três meninas começaram a rir e não conseguiram parar. O riso se espalhou por noventa e cinco alunas, fechou a escola e se alastrou por aldeias vizinhas durante dezoito meses.",
  "animacao": CINE(lugar("escola", "dia", 0.5, "grua", multidao={"n": 12, "traje": "estudante", "pose": "rindo", "rosto": "riso", "contagio": True, "entra": 0.05}), texto("A EPIDEMIA DE RISO", "Tanganica, 1962 · 18 meses"), grade="dourado")},
 {"texto": "Em dois mil e onze, em Le Roy, nos Estados Unidos, dezoito adolescentes da mesma escola desenvolveram tiques e espasmos, uma depois da outra, em poucas semanas. Exames, água, solo: nada. O diagnóstico: o mesmo de Estrasburgo. E a cura veio quando a imprensa foi embora.", "local": {"texto": "Le Roy, Nova York", "ano": 2011},
  "animacao": CINE(lugar("escola", "dia", 0.45, "push", figuras=[fig("estudante", 800, "assustado", "assustado", seed=1130), fig("estudante", 1050, "assustado", "assustado", seed=1131), fig("estudante", 1300, "parado", "preocupado", seed=1132)]), close(PROF, "serio", "surpresa", 0.5, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "No Brasil, surtos assim acontecem em escolas e fábricas com alguma frequência: desmaios em cadeia, falta de ar coletiva, crises de choro que passam de uma pessoa para a outra. Quase nunca viram notícia nacional. E quase sempre, no fim, os exames não acham nada. Porque a causa não está no sangue. Está no grupo.",
  "animacao": CINE(lugar("escola", "dourado", 0.5, "pan-esq", multidao={"n": 10, "traje": "estudante", "pose": "assustado", "rosto": "assustado", "contagio": True, "entra": 0.1}), texto("NÃO ESTÁ NO SANGUE", "está no grupo"), grade="dourado")},

 {"texto": "E a internet trouxe a versão nova. Em dois mil e vinte e um, médicos de vários países notaram adolescentes chegando aos consultórios com tiques quase idênticos aos de criadores de conteúdo famosos que mostravam seus próprios tiques em vídeos. Centenas de casos. Sem contato físico. A multidão agora cabe numa tela.",
  "animacao": CINE(lugar("cidade", "noite", 0.45, "push", luz=True, multidao={"n": 10, "traje": "estudante", "pose": "parado", "rosto": "neutro"}), close(PROF, "surpresa", "serio", 0.5, camera="push", luz="esquerda", marcas=[marca("livre", "TIQUES PELA INTERNET · 2021", 8, 36)]), grade="frio")},
 CAP(6, "E a sua cabeça?"),
 {"texto": "Você acha que não dançaria. Que isso era gente de quinhentos anos atrás, sem ciência, com medo de santo. Mas pensa: você já bocejou porque alguém bocejou. Já ficou nervoso num avião porque o vizinho ficou. Já sentiu coceira ouvindo falar de piolho. O seu corpo copia os outros o tempo todo, sem pedir licença.",
  "animacao": CINE(close(FRAU, "sorriso", 0.4, camera="push", luz="esquerda"), lugar("cidade", "dia", camera="grua", multidao={"n": 12, "traje": "comum", "pose": "parado", "rosto": "neutro"}), grade="dourado")},
 {"texto": "E a sua mente também. Pânico financeiro, boato que espalha medo, moda que todo mundo segue sem saber por quê. Estrasburgo é o caso extremo de uma coisa que você faz todo dia em escala pequena: sentir o que a multidão sente.",
  "animacao": CINE(c3("multidao", ate=0.5), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="ciano", rotulo="SENTIR O QUE A MULTIDÃO SENTE"), grade="frio")},
 {"texto": "Frau Troffea sobreviveu. Dançou, foi levada ao santuário e voltou. O que ela pensou da própria dança, ninguém anotou. Me conta nos comentários: você já se pegou fazendo algo só porque todo mundo em volta estava fazendo?",
  "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Já fez algo só porque todos faziam?", "a": "Já, e me arrependi", "b": "Nunca"}},
 {"texto": "No próximo episódio: e se a sua própria mão tivesse vontade própria, e tentasse te estrangular enquanto você dorme? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Dançasse Sem Conseguir Parar? (A Praga da Dança de 1518)",
 "descricao": "Em julho de 1518, uma mulher saiu à rua em Estrasburgo e começou a dançar. Não parou por seis dias. Em agosto, eram 400 pessoas dançando até cair, algumas até morrer. A cidade montou palcos e contratou músicos, e piorou tudo. Neste episódio da série E se fosse a sua cabeça?, você vive a praga da dança por dentro e descobre o que a ciência diz hoje: não foi veneno, foi a mente de uma cidade inteira.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Waller, J. (2008). A Time to Dance, a Time to Die: The Extraordinary Story of the Dancing Plague of 1518.\n- Waller, J. (2009). A forgotten plague: making sense of dancing mania. The Lancet.\n- Midelfort, H. C. E. (1999). A History of Madness in Sixteenth-Century Germany.\n- Bartholomew, R. E. (2001). Little Green Men, Meowing Nuns and Head-Hunting Panics: A Study of Mass Psychogenic Illness and Social Delusion.\n- Rankin, A. M. e Philip, P. J. (1963). An epidemic of laughing in the Bukoba district of Tanganyika. Central African Journal of Medicine.\n- Dominus, S. (2012). What Happened to the Girls in Le Roy. The New York Times Magazine." + FIM_DESC,
 "tags": ["praga da dança", "Estrasburgo 1518", "histeria coletiva", "doença psicogênica em massa", "epidemia de riso", "Le Roy", "história", "psicologia", "e se você", "documentário", "descifre"],
 "categoria": "27",
 "thumas": None,
 "thumb": {"linha1": "A cidade que dançou", "destaque": "até morrer", "selo": "CASO REAL"},
}
meta.pop("thumas")
salvar("022", "E se você dançasse sem conseguir parar?", cenas, "suspense3", meta)

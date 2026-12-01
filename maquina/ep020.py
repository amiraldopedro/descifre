import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

VOCE = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.3, "seed": 901}
MAE = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.6, "seed": 902}
SACKS = {"cabelo": "careca", "barba": "cheia", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.7, "seed": 903, "oculos": True}
BODAMER = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 904}
SOLDADO = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.2, "seed": 905}
PITT = {"cabelo": "curto", "barba": "cavanhaque", "cabeloCor": "#C79A55", "pele": "#F7DCC8", "idade": 0.5, "seed": 906}
KANW = {"cabelo": "longo", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 907}
DUCHAINE = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 908, "oculos": True}
ESPOSA = {"cabelo": "longo", "mulher": True, "cabeloCor": "#7A5233", "pele": "#E3B48E", "idade": 0.3, "seed": 909}
fv = lambda x, pose="parado", rosto="neutro", **k: fig("comum", x, pose, rosto, seed=901, **k)

cenas = [
 {"texto": "Você acorda num quarto de hospital. Uma mulher está sentada ao lado da cama, segurando a sua mão, chorando.", "capitulo": "Abertura",
  "animacao": CINE(lugar("hospital", "dia", 0.5, "push", figuras=[fv(900, "sentado", "neutro"), fig("anos30mulher", 1200, "sentado", "preocupado", seed=902)]), close(VOCE, "fechado", "surpresa", 0.3, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Você olha bem. Olhos, nariz, boca. Não faz ideia de quem é. Ela diz: filho, sou eu.",
  "animacao": CINE(close(MAE, "triste", 0.5, camera="push", luz="direita", enquadra="close"), close(VOCE, "surpresa", "medo", 0.5, camera="mao", luz="esquerda", enquadra="extremo"), grade="frio")},
 {"texto": "É a sua mãe. Você a vê todos os dias há trinta anos. E, a partir de hoje, nunca mais vai reconhecer o rosto dela. Nem o de ninguém. Nem o seu.", "lofi": "forte",
  "animacao": CINE(sm("cabeca/regiao", 0.6, regiao="visual", acao="apagar", quando=0.2, cor="vermelho"), preto(), grade="sangue")},
 {"texto": "Esta é a história real da cegueira para rostos: a condição que atinge uma pessoa em cada cinquenta, e que a maioria delas nem sabe que tem.",
  "animacao": CINE(lugar("cidade", "dia", 0.45, "grua", multidao={"n": 12, "traje": "comum", "pose": "andando", "rosto": "neutro"}), texto("E SE VOCÊ NÃO RECONHECESSE", "NENHUM ROSTO?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O soldado que não via rostos"),
 {"texto": "Alemanha, mil novecentos e quarenta e quatro. Um soldado de vinte e quatro anos leva um tiro na cabeça. Sobrevive. Quando acorda, enxerga tudo: a cama, a janela, as mãos da enfermeira. Mas os rostos viraram uma mancha. Ele sabe que são rostos. Não sabe de quem.", "local": {"texto": "Alemanha", "ano": 1944},
  "animacao": CINE(lugar("hospital", "noite", 0.4, "push", figuras=[fig("comum", 900, "sentado", "preocupado", seed=905), fig("medico", 1200, "apontando", "neutro", seed=904)]), close(dict(SOLDADO, sangue=True), "neutro", "medo", 0.5, camera="mao", luz="esquerda", marcas=[marca("idade", "24 ANOS · SOLDADO", 8, 36)]), grade="noite")},
 {"texto": "O neurologista que o atende, Joachim Bodamer, nota que ele reconhece a mãe pela voz, a esposa pelo andar, um amigo por uma verruga. Só não pelo rosto. Bodamer inventa um nome para isso: prosopagnosia. Do grego: não conhecer a face.",
  "animacao": CINE(close(BODAMER, "determinado", 0.5, camera="push", luz="direita", marcas=[marca("nome", "JOACHIM BODAMER", 8, 36), marca("livre", "NEUROLOGISTA · 1947", 8, 46)]), texto("PROSOPAGNOSIA", "não conhecer a face"), grade="noite")},
 {"texto": "Durante cinquenta anos, a ciência achou que isso só acontecia depois de uma lesão: tiro, derrame, pancada. Um caso aqui, outro ali. Raríssimo. Estava errada.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(BODAMER, "serio", camera="push", luz="direita", enquadra="medio"), grade="noite")},

 {"texto": "O soldado de Bodamer voltou para casa. Aprendeu a reconhecer a esposa pelo vestido e pela voz. Uma vez, num almoço de família, conversou meia hora com a cunhada achando que era a mulher. Só percebeu quando ela riu de um jeito diferente.",
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.45, "pan-dir", figuras=[fig("anos30", 800, "falando", "feliz", seed=905), fig("anos30mulher", 1050, "rindo", "riso", seed=920), fig("anos30mulher", 1300, "parado", "preocupado", seed=921)]), close(SOLDADO, "sorriso", "surpresa", 0.5, camera="mao", luz="esquerda"), grade="dourado")},
 CAP(2, "A máquina de rostos"),
 {"texto": "Deixa eu explicar como você reconhece um rosto. Existe uma região do seu cérebro, atrás e embaixo, do tamanho de um grão de feijão, que faz só isso. Ela compara distâncias: olhos, nariz, boca, a forma do todo. Em menos de duzentos milissegundos, ela diz quem é. Você não pensa. Só sabe.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "visual", "quando": 0.2, "rotulo": "A ÁREA DOS ROSTOS", "cor": "amarelo"}}},
 {"texto": "Essa região foi mapeada em mil novecentos e noventa e sete por uma neurocientista chamada Nancy Kanwisher, usando ressonância magnética. Ela mostrou fotos de rostos e de objetos para voluntários. Um pontinho acendia só para rostos. Ela chamou de área fusiforme da face.", "local": {"texto": "MIT, Boston", "ano": 1997},
  "animacao": CINE(close(KANW, "determinado", "sorriso", 0.5, 0.5, "push", "close", "esquerda", marcas=[marca("nome", "NANCY KANWISHER", 8, 36), marca("livre", "NEUROCIENTISTA · MIT", 8, 46)]), lugar("laboratorio", "dia", camera="push", figuras=[fig("jaleco", 900, "apontando", "feliz", seed=907), fig("comum", 1200, "sentado", "neutro", seed=910)]), grade="frio")},
 {"texto": "É por isso que você vê rostos em tomadas, em nuvens, na frente de carros. A máquina é tão sensível que dispara com qualquer coisa que tenha dois pontos e um traço. E é por isso que, quando ela quebra, nada mais substitui.", "quem": "cifrinho",
  "animacao": {"tipo": "cena3d", "nome": "neuronios", "texto": "ROSTOS EM TODO LUGAR"}},

 {"texto": "Em quem tem a condição de nascença, a área está lá, mas as ligações dela com o resto do cérebro são mais fracas. Como um aparelho de som ligado numa tomada ruim: funciona, mas falha. E parece ser genético: em muitas famílias, pai, filho e neto têm a mesma dificuldade, e nenhum deles sabia.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="visual", quando=0.2, cor="vermelho", rotulo="LIGAÇÕES FRACAS"), lugar("vila-puritana", "dourado", camera="pull", figuras=[fig("comum", 800, "parado", "neutro", seed=922), fig("comum", 1000, "parado", "neutro", seed=923), fig("estudante", 1180, "parado", "neutro", seed=924, escala=0.7)]), grade="frio")},
 CAP(3, "Um em cada cinquenta"),
 {"texto": "Em dois mil e seis, pesquisadores na Alemanha e nos Estados Unidos fazem a pergunta que ninguém tinha feito: e se existisse gente que nasceu assim? Testam centenas de pessoas comuns. O resultado assusta: cerca de duas em cada cem têm dificuldade séria para reconhecer rostos. Desde sempre. Sem lesão nenhuma.",
  "animacao": CINE(lugar("universidade", "dia", 0.4, "grua", multidao={"n": 12, "traje": "comum", "pose": "parado", "rosto": "neutro"}), close(DUCHAINE, "surpresa", "determinado", 0.5, camera="push", luz="direita", marcas=[marca("nome", "BRAD DUCHAINE", 8, 36), marca("livre", "PESQUISADOR · DARTMOUTH", 8, 46)]), texto("2 EM CADA 100", "nasceram assim"), grade="frio")},
 {"texto": "A maioria nunca soube. Achava que era distraída, ou antipática, ou ruim com gente. Porque, quando você nunca reconheceu rostos, não tem como saber que os outros reconhecem.",
  "animacao": CINE(close(VOCE, "neutro", "triste", 0.5, 0.5, "push", "close", "esquerda"), texto("“EU ACHAVA QUE ERA DISTRAÍDO”"), grade="noite")},
 {"texto": "O neurologista Oliver Sacks descobriu aos setenta anos que tinha a condição. Ele passou a vida pedindo desculpas a pessoas que não reconhecia. Uma vez, não reconheceu o próprio reflexo numa vitrine e começou a arrumar a barba de um estranho que estava do outro lado do vidro.",
  "animacao": CINE(close(SACKS, "surpresa", "sorriso", 0.5, 0.5, "push", "close", "direita", marcas=[marca("nome", "OLIVER SACKS", 8, 36), marca("livre", "NEUROLOGISTA · TINHA A CONDIÇÃO", 8, 46)]), lugar("cidade", "dia", camera="push", figuras=[fig("anos30", 900, "parado", "neutro", seed=903), fig("anos30", 1020, "parado", "neutro", seed=911)]), grade="dourado")},
 {"texto": "O ator Brad Pitt também disse, em entrevistas, que não reconhece rostos de gente que conheceu na véspera, e que por isso passa por arrogante. Nunca fez o teste formal. Mas a descrição é a mesma de milhares de pessoas.",
  "animacao": CINE(lugar("cidade", "noite", 0.5, "pan-dir", luz=True, multidao={"n": 8, "traje": "anos30mulher", "pose": "apontando", "rosto": "feliz"}), close(PITT, "neutro", "triste", 0.5, camera="push", luz="esquerda"), grade="noite")},

 {"texto": "A artista americana Chuck Close, famoso por pintar retratos gigantes, tinha prosopagnosia severa. Ele dizia que pintava rostos justamente porque não conseguia guardá-los: na tela, achatados e divididos em quadradinhos, eles finalmente paravam quietos para ele olhar.",
  "animacao": CINE(lugar("universidade", "dia", 0.45, "push", figuras=[fig("anos30", 960, "apontando", "feliz", seed=925)]), texto("“NA TELA, OS ROSTOS PARAM QUIETOS”", "Chuck Close, pintor de retratos"), grade="dourado")},
 CAP(4, "Como se vive assim"),
 {"texto": "Agora volta para você, no hospital, sem reconhecer a sua mãe. Você vai aprender truques. O cabelo dela. O cheiro do perfume. O jeito de andar. O brinco que ela sempre usa. Você monta a pessoa por fora, como quem resolve um quebra-cabeça sem a peça do meio.",
  "animacao": CINE(close(VOCE, "triste", "determinado", 0.5, 0.5, "mao", "close", "esquerda"), close(MAE, "sorriso", camera="push", luz="direita", enquadra="medio"), grade="dourado")},
 {"texto": "No trabalho, você aprende a cumprimentar todo mundo com o mesmo sorriso, para não errar. Evita reuniões grandes. Fica tenso em festas. E tem pavor de um lugar específico: a saída da escola dos filhos, com trinta crianças de uniforme igual.",
  "animacao": CINE(lugar("escola", "dia", 0.5, "grua", multidao={"n": 12, "traje": "estudante", "pose": "andando", "rosto": "feliz"}), close(VOCE, "medo", camera="mao", luz="esquerda", enquadra="extremo"), grade="dourado")},
 {"texto": "Quem tem a condição desde o nascimento conta histórias parecidas. Passou pela própria mãe no supermercado. Cumprimentou um estranho achando que era o marido. Não reconheceu a filha quando ela mudou o corte de cabelo. Assistiu a um filme inteiro sem saber que dois personagens eram a mesma pessoa.",
  "animacao": CINE(lugar("cidade", "dia", 0.4, "pan-esq", figuras=[fig("anos30mulher", 800, "andando", "neutro", seed=902), fv(1100, "andando", "neutro")]), close(ESPOSA, "sorriso", "surpresa", 0.5, 0.7, "push", "close", "direita"), close(VOCE, "surpresa", "triste", 0.5, camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "E o espelho. Muitos contam que levam um susto com o próprio reflexo. Sabem que são eles por lógica. Não por reconhecimento.",
  "animacao": CINE(close(VOCE, "neutro", "surpresa", 0.5, camera="push", luz="esquerda", enquadra="extremo", flash=True), grade="noite")},
 {"texto": "Não existe cura. Treinos ajudam um pouco. O que ajuda mais é contar para as pessoas. Quem sabe, não se ofende quando você passa reto. E começa a dizer o nome ao te cumprimentar.",
  "animacao": CINE(close(DUCHAINE, "serio", "sorriso", 0.5, 0.5, "push", "close", "direita"), lugar("cidade", "dourado", camera="pull", figuras=[fv(880, "falando", "feliz"), fig("comum", 1100, "ouvindo", "feliz", seed=912)]), grade="dourado")},

 {"texto": "Crianças com a condição sofrem em silêncio. Não acham os pais na saída da escola e choram sem saber explicar. Não reconhecem os amigos de um dia para o outro e são chamadas de esquisitas. Muitas só descobrem o que têm aos trinta, aos quarenta anos, lendo um texto como este.",
  "animacao": CINE(lugar("escola", "dia", 0.45, "push", figuras=[fig("estudante", 900, "assustado", "assustado", seed=926, escala=0.7), fig("anos30mulher", 500, "parado", "neutro", seed=927, fundo=0.3), fig("anos30mulher", 1300, "parado", "neutro", seed=928, fundo=0.3)]), close(dict(VOCE, idade=0.05), "medo", "triste", 0.5, camera="mao", luz="esquerda"), grade="dourado")},
 CAP(5, "O contrário"),
 {"texto": "E existe o contrário. Em dois mil e nove, pesquisadores de Londres descreveram pessoas que nunca esquecem um rosto. Reconhecem o garçom de um restaurante de dez anos atrás. A figurante de um filme. O homem que passou na rua uma vez. Chamaram de super-reconhecedores.",
  "animacao": CINE(close(KANW, "surpresa", 0.5, camera="push", luz="esquerda"), texto("SUPER-RECONHECEDORES", "quem nunca esquece um rosto"), grade="frio")},
 {"texto": "A polícia de Londres montou uma unidade só com eles. Em dois mil e onze, depois de protestos violentos na cidade, um único policial identificou cento e noventa suspeitos em vídeos borrados de câmeras de segurança. O programa de computador identificou um.",
  "animacao": CINE(lugar("cidade", "noite", 0.45, "grua", luz=True), texto("190 SUSPEITOS", "um policial · o computador: 1"), grade="frio")},
 {"texto": "A capacidade de reconhecer rostos é uma escala, como altura. Numa ponta, quem não reconhece a mãe. Na outra, quem reconhece um estranho de dez anos atrás. Você está em algum lugar no meio. E provavelmente nunca pensou nisso.",
  "animacao": CINE(c3("neuronios", "UMA ESCALA", 0.5), close(VOCE, "neutro", "sorriso", 0.5, camera="push", luz="esquerda"), grade="frio")},

 {"texto": "Os super-reconhecedores também têm o seu preço. Muitos contam que cumprimentam pessoas que viram uma vez, anos atrás, e são tratados como esquisitos ou perseguidores. Aprenderam a fingir que não reconhecem. O oposto exato de quem finge que reconhece.",
  "animacao": CINE(close(ESPOSA, "sorriso", "serio", 0.5, 0.5, "push", "close", "direita"), lugar("cidade", "dia", camera="push", figuras=[fig("comum", 900, "andando", "neutro", seed=929), fig("anos30mulher", 1150, "apontando", "feliz", seed=909)]), grade="frio")},
 CAP(6, "E a sua cabeça?"),
 {"texto": "Faz o teste agora. Pensa no rosto da pessoa que você mais ama. Consegue vê-lo? Agora pensa só no nariz dela. Difícil, né? O seu cérebro guarda o rosto inteiro, como uma coisa só. É assim que a máquina funciona.",
  "animacao": CINE(close(MAE, "sorriso", 0.5, camera="push", luz="direita"), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="O ROSTO INTEIRO"), grade="dourado")},
 {"texto": "E pensa no quanto da sua vida depende disso. Reconhecer um amigo no meio da multidão. Perceber que alguém está triste antes de falar. Saber que a pessoa que entrou é a sua mãe. Um grão de feijão de cérebro cuidando de tudo isso.",
  "animacao": CINE(lugar("cidade", "dia", 0.45, "grua", multidao={"n": 12, "traje": "comum", "pose": "andando", "rosto": "neutro"}), close(VOCE, "sorriso", camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "Se você se reconheceu em alguma das histórias de hoje, existe um teste gratuito online, o teste de memória de rostos de Cambridge. Milhares de pessoas descobriram a condição assim. Me conta nos comentários: você é bom ou ruim com rostos?",
  "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Com rostos, você é...", "a": "Bom", "b": "Péssimo"}},
 {"texto": "No próximo episódio: e se você tivesse certeza de que a sua família foi trocada por impostores idênticos? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Não Reconhecesse Nenhum Rosto, Nem o da Sua Mãe? (Prosopagnosia)",
 "descricao": "Cerca de 2 em cada 100 pessoas nasceram sem conseguir reconhecer rostos, e a maioria nem sabe. Oliver Sacks arrumou a barba de um estranho achando que era o próprio reflexo. Um soldado de 1944 reconhecia a esposa pelo andar. Neste episódio da série E se fosse a sua cabeça?, você vive a cegueira para rostos e descobre a máquina minúscula do seu cérebro que reconhece quem você ama.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Bodamer, J. (1947). Die Prosop-Agnosie. Archiv für Psychiatrie und Nervenkrankheiten.\n- Kanwisher, N., McDermott, J. e Chun, M. M. (1997). The fusiform face area. Journal of Neuroscience.\n- Kennerknecht, I. e colegas (2006). First report of prevalence of non-syndromic hereditary prosopagnosia. American Journal of Medical Genetics.\n- Duchaine, B. e Nakayama, K. (2006). The Cambridge Face Memory Test. Neuropsychologia.\n- Sacks, O. (2010). The Mind's Eye (capítulo Face-Blind).\n- Russell, R., Duchaine, B. e Nakayama, K. (2009). Super-recognizers. Psychonomic Bulletin and Review.\n- Davis, J. P. e colegas (2013). Facial identification from CCTV: investigating predictors of exceptional face recognition performance amongst police officers." + FIM_DESC,
 "tags": ["prosopagnosia", "cegueira para rostos", "não reconhecer rostos", "área fusiforme da face", "Oliver Sacks", "super-reconhecedores", "neurociência", "casos reais", "e se você", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "Não reconhece", "destaque": "nem a própria mãe", "selo": "CASO REAL"},
}
salvar("020", "E se você não reconhecesse nenhum rosto?", cenas, "misterio2", meta)

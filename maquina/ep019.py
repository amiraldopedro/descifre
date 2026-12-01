import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

ASH = {"cabelo": "longo", "mulher": True, "cabeloCor": "#7A5233", "pele": "#F7DCC8", "idade": 0.05, "seed": 801}
ASH_ADULTA = dict(ASH, idade=0.25)
MAE = {"cabelo": "coque", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F7DCC8", "idade": 0.4, "seed": 802}
PAI = {"cabelo": "curto", "barba": "cavanhaque", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.4, "seed": 803}
PED = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#1A1A22", "pele": "#9A6440", "idade": 0.45, "seed": 804, "oculos": True}
WOODS = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 805}
JO = {"cabelo": "curto", "mulher": True, "cabeloCor": "#8A8A92", "pele": "#F7DCC8", "idade": 0.7, "seed": 806}
PAQUI = {"cabelo": "baguncado", "barba": "nenhuma", "cabeloCor": "#1A1A22", "pele": "#9A6440", "idade": 0.1, "seed": 807}
STEVEN = {"cabelo": "curto", "barba": "cheia", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.45, "seed": 808}
fa = lambda x, pose="parado", rosto="neutro", **k: fig("estudante", x, pose, rosto, seed=801, escala=0.65, **k)

cenas = [
 {"texto": "Você tem dois anos. Está sentada no chão da cozinha, brincando. A sua mãe olha e grita. A sua boca está cheia de sangue.", "capitulo": "Abertura",
  "animacao": CINE(lugar("sala-radio", "dia", 0.45, "push") if False else lugar("escola", "dia", 0.45, "push", figuras=[fa(960, "sentado", "feliz")]), close(MAE, "neutro", "grito", 0.5, 0.75, "mao", "close", "direita", flash=True), close(dict(ASH, sangue=True), "sorriso", camera="push", luz="esquerda"), grade="sangue")},
 {"texto": "Você mordeu a própria língua até rasgar. E não parou de brincar. Porque não sentiu nada.", "lofi": "forte",
  "animacao": CINE(close(dict(ASH, sangue=True), "sorriso", 0.5, camera="push", luz="esquerda", enquadra="extremo"), sm("cabeca/regiao", regiao="nenhuma", quando=0.2, cor="vermelho", rotulo="SEM DOR"), grade="sangue")},
 {"texto": "Você nunca vai sentir. Nem queimadura, nem osso quebrado, nem apendicite. Parece um superpoder. É uma das condições mais perigosas que existem.",
  "animacao": CINE(detalhe("lampiao", 0.4, "push"), texto("PARECE UM SUPERPODER", "é uma sentença", 0.75), close(ASH_ADULTA, "neutro", camera="push", luz="direita"), grade="frio")},
 {"texto": "Esta é a história real das pessoas que nasceram sem dor. E do que elas ensinam sobre a coisa que você mais odeia sentir.",
  "animacao": CINE(c3("neuronios", ate=0.45), texto("E SE VOCÊ NÃO SENTISSE", "DOR NENHUMA?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "A menina que não chorava"),
 {"texto": "Você se chama Ashlyn. Nasce em dois mil, numa cidade pequena da Geórgia, nos Estados Unidos. Nos primeiros dias, os seus pais acham que ganharam na loteria: o bebê mais calmo do mundo. Você não chora quando tem fome. Não chora na vacina. Não chora nunca.", "local": {"texto": "Patterson, Geórgia", "ano": 2000},
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.4, "grua"), close(MAE, "sorriso", 0.7, camera="push", luz="direita", marcas=[marca("nome", "TARA BLOCKER", 8, 36), marca("livre", "A MÃE", 8, 46)]), close(ASH, "sorriso", camera="push", luz="esquerda", marcas=[marca("nome", "ASHLYN", 8, 36)]), grade="dourado")},
 {"texto": "Aos oito meses, o seu olho fica vermelho e inchado. O médico descobre um arranhão enorme na córnea. Você tinha coçado o próprio olho até ferir. Sem reclamar.",
  "animacao": CINE(close(PED, "serio", "surpresa", 0.5, 0.5, "push", "close", "esquerda"), close(ASH, "neutro", camera="mao", luz="direita", enquadra="extremo"), grade="noite")},
 {"texto": "Depois vem a língua. Depois, a fralda que sai com os dedos em carne viva, porque você mordeu enquanto os dentes nasciam. Os pais passam a te vigiar como quem vigia uma criança à beira de um precipício. O precipício é o seu próprio corpo.",
  "animacao": CINE(close(PAI, "medo", 0.4, camera="push", luz="esquerda"), lugar("escola", "dia", 0.75, "pan-dir", figuras=[fa(900, "andando", "feliz"), fig("anos30mulher", 1200, "assustado", "assustado", seed=802)]), close(MAE, "medo", "triste", 0.5, camera="mao", luz="direita"), grade="noite")},
 {"texto": "O diagnóstico, raro entre os raros: insensibilidade congênita à dor. Você sente toque, pressão, frio, cócegas. Mas o sinal de dor nunca chega ao cérebro. Não existe. No mundo inteiro, são conhecidas poucas centenas de pessoas como você.",
  "animacao": CINE(close(PED, "serio", 0.4, camera="push", luz="esquerda"), sm("cabeca/regiao", regiao="tudo", quando=0.2, cor="ciano", rotulo="INSENSIBILIDADE CONGÊNITA À DOR"), texto("POUCAS CENTENAS", "no mundo inteiro"), grade="frio")},

 {"texto": "Os médicos explicam aos seus pais que não existe tratamento. Não há remédio que crie dor. Só existe vigilância. A sua mãe passa a dormir no seu quarto. O seu pai tranca o fogão. A casa inteira vira um lugar à prova de uma criança que não tem medo de nada.",
  "animacao": CINE(close(PED, "serio", "triste", 0.5, 0.4, "push", "close", "esquerda"), lugar("escola", "noite", 0.75, "push", figuras=[fig("anos30mulher", 900, "sentado", "preocupado", seed=802), fa(1150, "sentado", "feliz")]), close(PAI, "determinado", camera="mao", luz="direita"), grade="noite")},
 {"texto": "Na escola, as professoras recebem uma lista: olhar os joelhos depois do recreio, não deixar correr em piso molhado, mandar para a enfermaria qualquer vermelhidão. As outras crianças acham que você é durona. Você só não sabe quando se machucou.",
  "animacao": CINE(lugar("escola", "dia", 0.5, "pan-dir", figuras=[fa(800, "dancando", "feliz"), fig("estudante", 1050, "rindo", "riso", seed=830, escala=0.65), fig("anos30mulher", 1350, "apontando", "preocupado", seed=831)]), detalhe("carta", camera="push"), grade="dourado")},
 CAP(2, "A vida sem alarme"),
 {"texto": "Deixa eu explicar o que é a dor, antes de continuar. Ela não é o machucado. É um alarme. Sensores na pele, nos ossos e nos órgãos mandam um sinal elétrico pela medula até o cérebro, e o cérebro cria a sensação para você parar o que está fazendo. É um sistema de segurança. O mais importante que você tem.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "tudo", "objeto": "raios", "fase": "raios", "quando": 0.2, "rotulo": "A DOR É UM ALARME", "cor": "amarelo"}}},
 {"texto": "Em quem nasce sem dor, o defeito costuma estar num gene que fabrica um canal minúsculo nos nervos da dor. Sem esse canal, o sinal não sai do lugar. Os cientistas descobriram isso em dois mil e seis, estudando uma família no Paquistão.",
  "animacao": CINE(c3("neuronios", "UM CANAL QUE NÃO ABRE", 0.5), lugar("vila-medieval", "dourado", camera="grua"), grade="frio")},
 {"texto": "Nessa família, havia um menino de dez anos que ganhava dinheiro nas ruas de Lahore andando sobre brasas e enfiando facas nos braços, para plateias. Os cientistas quiseram conhecê-lo. Chegaram tarde: no aniversário de catorze anos, para impressionar os amigos, ele pulou de um telhado. Morreu.", "local": {"texto": "Lahore, Paquistão", "ano": 2006},
  "animacao": CINE(lugar("vila-medieval", "dourado", 0.4, "pan-dir", multidao={"n": 8, "traje": "campones", "pose": "apontando", "rosto": "assustado"}, figuras=[fig("estudante", 960, "dancando", "feliz", seed=807, escala=0.7)]), close(PAQUI, "sorriso", 0.7, camera="push", luz="esquerda", marcas=[marca("idade", "10 ANOS", 8, 36)]), preto("MORREU AOS 14"), grade="dourado")},
 {"texto": "Essa é a regra cruel da condição: a maioria das crianças não passa dos vinte e cinco anos. Não por causa da doença. Por causa de tudo o que a dor teria evitado.",
  "animacao": CINE(texto("A MAIORIA NÃO PASSA DOS 25", "por tudo o que a dor teria evitado"), grade="sangue")},
 {"texto": "Você, Ashlyn, cresce com regras que nenhuma outra criança tem. Não pode brincar no recreio sem um adulto olhando. Tem que checar os pés todo dia, à procura de cortes. Tem que tomar banho com termômetro, porque água fervendo e água morna são iguais para você.",
  "animacao": CINE(lugar("escola", "dia", 0.4, "grua", figuras=[fa(900, "parado", "preocupado"), fig("anos30mulher", 1200, "apontando", "preocupado", seed=802)]), detalhe("relogio", 0.7, "push"), close(ASH, "neutro", "triste", 0.5, camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "Aos quatro anos, você quebra o tornozelo e anda nele por dois dias. Aos oito, mete a mão numa panela quente e só percebe pelo cheiro. Nos verões, você desenvolve febre de quarenta graus, porque quem não sente dor também, muitas vezes, não sua.",
  "animacao": CINE(close(ASH, "sorriso", 0.3, camera="push", luz="direita"), detalhe("lampiao", 0.6, "push", flash=True), close(dict(ASH, suor=False), "cansado", camera="mao", luz="direita", enquadra="extremo"), grade="sangue")},
 {"texto": "E tem a parte que ninguém pensa: a apendicite. A infecção no dente. O ataque do coração. Todas as doenças que avisam pela dor, para você, chegam em silêncio. Você pode estar morrendo e não saber.",
  "animacao": CINE(sm("cabeca/regiao", 0.5, regiao="nenhuma", quando=0.2, cor="vermelho"), close(ASH_ADULTA, "neutro", "medo", 0.5, camera="push", luz="esquerda"), grade="sangue")},

 {"texto": "Existe um lado que poucos contam: a solidão. Ashlyn diz que as pessoas não acreditam nela. Que, no hospital, com um osso quebrado e sem chorar, já ouviu que estava fingindo. E que a coisa mais difícil não é se machucar. É ver os outros sentindo algo que ela nunca vai entender.",
  "animacao": CINE(close(ASH_ADULTA, "neutro", "triste", 0.5, 0.5, "push", "close", "esquerda"), lugar("hospital", "dia", camera="pull", figuras=[fig("estudante", 900, "sentado", "neutro", seed=801, escala=0.8), fig("medico", 1200, "apontando", "preocupado", seed=804)]), grade="noite")},
 CAP(3, "O outro lado"),
 {"texto": "Agora vem o outro lado da moeda. Em dois mil e treze, na Escócia, uma mulher de sessenta e seis anos chamada Jo Cameron vai ao hospital para uma cirurgia na mão, dessas que doem por semanas. Depois da operação, ela recusa os analgésicos. Diz que não precisa.", "local": {"texto": "Inverness, Escócia", "ano": 2013},
  "animacao": CINE(lugar("hospital", "dia", 0.4, "grua"), close(JO, "sorriso", 0.7, camera="push", luz="direita", marcas=[marca("nome", "JO CAMERON", 8, 36), marca("idade", "66 ANOS", 8, 46)]), close(dict(WOODS, seed=820), "surpresa", camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "O anestesista acha estranho e começa a perguntar. Jo conta que nunca sentiu dor na vida. Que deu à luz sem sentir nada. Que percebe que se queimou no fogão pelo cheiro de carne. E que tem umas cicatrizes nos braços que não sabe de onde vieram.",
  "animacao": CINE(close(JO, "sorriso", 0.5, camera="push", luz="direita"), close(dict(WOODS, seed=820), "surpresa", "determinado", 0.5, camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Jo também nunca sente ansiedade. Nem medo. Num acidente de carro, saiu do veículo capotado e foi consolar o outro motorista. Num teste de ansiedade, tirou zero em cem. E esquece as coisas com facilidade. Ela ri muito.",
  "animacao": CINE(lugar("cidade", "dia", 0.4, "pan-dir", figuras=[fig("anos30mulher", 900, "rindo", "riso", seed=806)]), texto("ANSIEDADE: 0 DE 100", "medo: nenhum"), grade="dourado")},
 {"texto": "Geneticistas de Londres descobrem, em dois mil e dezenove, que Jo tem duas mutações raras num gene até então desconhecido, ligado aos canabinoides que o próprio corpo produz. Ela vive, o tempo todo, com um nível alto da molécula que dá a sensação de calma. Nasceu assim.",
  "animacao": CINE(close(WOODS, "determinado", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "JAMES COX", 8, 36), marca("livre", "GENETICISTA · UCL", 8, 46)]), c3("neuronios", "GENE FAAH-OUT"), grade="frio")},
 {"texto": "Ao contrário de Ashlyn, Jo chegou aos setenta e tantos bem de saúde. A diferença: ela sente um pouco de desconforto, o suficiente para tirar a mão do fogo. E a mutação dela também faz as feridas cicatrizarem mais rápido. Hoje, laboratórios estudam o gene dela para criar um analgésico novo.",
  "animacao": CINE(close(JO, "sorriso", 0.5, camera="push", luz="direita"), lugar("laboratorio", "dia", camera="push", figuras=[fig("jaleco", 900, "apontando", "feliz", seed=821)]), grade="frio")},

 {"texto": "E há um terceiro tipo de pessoa: a que perde a dor no meio da vida. Na hanseníase, doença que ainda existe no Brasil, a bactéria destrói os nervos da pele. A pessoa deixa de sentir as mãos e os pés. E, sem perceber, se queima, se corta, se fere, até perder dedos. Não é a doença que tira os dedos. É a falta do aviso.",
  "animacao": CINE(lugar("hospital", "dourado", 0.45, "push", figuras=[fig("comum", 900, "sentado", "preocupado", seed=840), fig("medico", 1200, "falando", "neutro", seed=841)]), sm("cabeca/regiao", regiao="nenhuma", quando=0.2, cor="vermelho", rotulo="HANSENÍASE · O AVISO QUE SOME"), grade="dourado")},
 CAP(4, "A dor que falta e a dor que sobra"),
 {"texto": "Agora o espelho. Para cada pessoa que nasce sem dor, existem milhões que vivem com dor demais. No Brasil, pesquisas estimam que uma em cada três pessoas adultas tem dor crônica: dor que dura meses ou anos, muitas vezes sem machucado nenhum. O alarme disparado sem incêndio.",
  "animacao": CINE(lugar("cidade", "dia", 0.5, "grua", multidao={"n": 12, "traje": "comum", "pose": "parado", "rosto": "preocupado"}), texto("1 EM CADA 3", "brasileiros adultos com dor crônica"), grade="frio")},
 {"texto": "E é aí que Ashlyn e Jo viram esperança. Se um gene desligado tira toda a dor, um remédio que desligue só um pouco desse gene pode tirar a dor que sobra, sem viciar como a morfina. Dezenas de laboratórios tentam isso desde dois mil e seis. Em dois mil e vinte e cinco, o primeiro analgésico desse tipo foi aprovado nos Estados Unidos.",
  "animacao": CINE(c3("neuronios", "O CANAL NAV1.7", 0.5), lugar("laboratorio", "dia", camera="pull", figuras=[fig("jaleco", 850, "falando", "neutro", seed=822), fig("jaleco", 1150, "ouvindo", "neutro", seed=823)]), grade="frio")},
 {"texto": "Ashlyn, hoje adulta, participa de pesquisas. Diz que gostaria de sentir dor uma vez, só para saber como é. E que a pergunta que mais ouve é: você não tem sorte? A resposta dela: a dor existe por um motivo. Eu daria qualquer coisa para ter o aviso.",
  "animacao": CINE(close(ASH_ADULTA, "neutro", "serio", 0.5, 0.6, "push", "close", "esquerda"), texto("“EU DARIA QUALQUER COISA PARA TER O AVISO”", "Ashlyn Blocker"), grade="noite")},

 {"texto": "Em dois mil e dezenove, pesquisadores conseguiram criar, em laboratório, neurônios de dor a partir de células da pele de Ashlyn e de outras pessoas como ela. Pela primeira vez, puderam ver o defeito funcionando numa placa de vidro, e testar remédios nele. O corpo delas virou o mapa.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.45, "push", figuras=[fig("jaleco", 960, "apontando", "feliz", seed=842)]), c3("neuronios", "NEURÔNIOS NUMA PLACA"), grade="frio")},
 CAP(5, "E a sua cabeça?"),
 {"texto": "Pensa na última vez que você sentiu dor. Uma topada, uma queimadura, uma dor de cabeça. Você xingou. Agora pensa no que ela fez: te fez parar, olhar, cuidar. Ela é a parte do seu cérebro que mais se importa com você.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="tudo", quando=0.2, cor="amarelo", rotulo="A PARTE QUE SE IMPORTA"), close(ASH, "sorriso", camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "E a dor é fabricada na cabeça, não no machucado. Por isso um soldado ferido pode não sentir nada até o fim da batalha. Por isso um dedo amputado pode doer anos depois. Por isso medo e tristeza aumentam a dor, e uma mão amiga diminui. O alarme é inteligente. Às vezes, inteligente demais.",
  "animacao": CINE(c3("cabeca", ate=0.5), close(JO, "sorriso", camera="push", luz="direita"), grade="frio")},
 {"texto": "Me conta nos comentários: se pudesse escolher, você viveria sem dor?", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Você viveria sem dor?", "a": "Sim, sem pensar", "b": "Não, depois desse vídeo"}},
 {"texto": "Pensa.", "animacao": {"tipo": "contagem"}},
 {"texto": "No próximo episódio: e se você acordasse e não reconhecesse nenhum rosto, nem o da sua própria mãe? Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Não Sentisse Dor Nenhuma? (Insensibilidade Congênita à Dor)",
 "descricao": "Ashlyn Blocker nasceu sem sentir dor: mordeu a própria língua aos 2 anos, andou dois dias com o tornozelo quebrado e precisa tomar banho com termômetro. Jo Cameron, na Escócia, descobriu aos 66 anos que também nunca sentiu dor, nem medo, nem ansiedade. Neste episódio da série E se fosse a sua cabeça?, você vive a vida sem o alarme mais importante do corpo, e descobre por que a dor existe.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Cox, J. J. e colegas (2006). An SCN9A channelopathy causes congenital inability to experience pain. Nature.\n- Habib, A. M. e colegas (2019). Microdeletion in a FAAH pseudogene identified in a patient with high anandamide concentrations and pain insensitivity. British Journal of Anaesthesia.\n- Heckert, J. (2012). The Hazards of Growing Up Painlessly. The New York Times Magazine.\n- Nagasako, E. M., Oaklander, A. L. e Dworkin, R. H. (2003). Congenital insensitivity to pain: an update. Pain.\n- Aguiar, D. P. e colegas (2021). Prevalence of chronic pain in Brazil: systematic review. Brazilian Journal of Pain.\n- FDA (2025). Aprovação do suzetrigine (Journavx), inibidor seletivo de Nav1.8." + FIM_DESC,
 "tags": ["não sentir dor", "insensibilidade congênita à dor", "Ashlyn Blocker", "Jo Cameron", "dor crônica", "neurociência", "casos reais", "e se você", "genética", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "Nasceu sem", "destaque": "sentir dor", "selo": "CASO REAL"},
}
salvar("019", "E se você não sentisse dor nenhuma?", cenas, "suspense2", meta)

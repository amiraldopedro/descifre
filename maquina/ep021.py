import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

DAVID = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.2, "seed": 1001}
PAI = {"cabelo": "repartido", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#C98E63", "idade": 0.6, "seed": 1002}
MAE = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.55, "seed": 1003}
RAMA = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#1A1A22", "pele": "#9A6440", "idade": 0.5, "seed": 1004}
CAPGRAS = {"cabelo": "repartido", "barba": "bigode", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.55, "seed": 1005}
MADAME = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#F2D2B6", "idade": 0.5, "seed": 1006}
ELLIS = {"cabelo": "careca", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.65, "seed": 1007, "oculos": True}
ALAN = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.8, "seed": 1008}
ESPOSA = {"cabelo": "coque", "mulher": True, "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.75, "seed": 1009}
fd = lambda x, pose="parado", rosto="neutro", **k: fig("comum", x, pose, rosto, seed=1001, **k)

cenas = [
 {"texto": "Você volta do hospital. A sua mãe abre a porta, te abraça, chora de alegria. Você olha para ela. Ela é igualzinha. O mesmo rosto, a mesma voz, o mesmo cheiro.", "capitulo": "Abertura",
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.45, "push", figuras=[fd(900, "andando", "neutro"), fig("anos30mulher", 1150, "falando", "feliz", seed=1003)]), close(MAE, "sorriso", camera="push", luz="direita"), grade="dourado")},
 {"texto": "E você tem certeza absoluta de uma coisa: aquela mulher não é a sua mãe.",
  "animacao": CINE(close(DAVID, "neutro", "medo", 0.4, camera="push", luz="esquerda", enquadra="extremo"), grade="frio")},
 {"texto": "É uma cópia. Uma impostora perfeita. Alguém trocou a sua mãe por outra pessoa idêntica. E você não consegue provar, mas sabe.", "lofi": "forte",
  "animacao": CINE(close(MAE, "sorriso", 0.4, camera="push", luz="direita", enquadra="extremo"), preto(ate=0.55), texto("IMPOSTORA", "idêntica em tudo"), grade="sangue")},
 {"texto": "Esta é a história real de uma das condições mais estranhas da mente humana. E do que ela revela sobre como você sabe que as pessoas que ama são elas mesmas.",
  "animacao": CINE(sm("cabeca/regiao", 0.5, regiao="visual", quando=0.2, cor="vermelho"), texto("E SE A SUA FAMÍLIA FOSSE", "TROCADA POR IMPOSTORES?"), grade="frio")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "Madame M."),
 {"texto": "Paris, mil novecentos e dezoito. Uma mulher de cinquenta e três anos chega a um hospital psiquiátrico com uma história elaborada. Diz que o marido foi substituído por um sósia. E que não foi só uma vez: foram oitenta sósias diferentes, ao longo de dez anos.", "local": {"texto": "Paris", "ano": 1918},
  "animacao": CINE(lugar("hospital", "noite", 0.4, "grua"), close(MADAME, "serio", "determinado", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "MADAME M.", 8, 36), marca("idade", "53 ANOS", 8, 46)]), texto("80 SÓSIAS", "em dez anos"), grade="noite")},
 {"texto": "Os filhos, diz ela, também foram trocados. E os vizinhos. E a polícia. Ela afirma que os verdadeiros estão presos num porão sob a cidade, e que ela mesma é descendente de reis e vítima de uma conspiração para roubar a sua fortuna.",
  "animacao": CINE(close(MADAME, "determinado", 0.5, camera="mao", luz="esquerda"), lugar("corredor", "noite", camera="push"), grade="noite")},
 {"texto": "O psiquiatra que a atende, Joseph Capgras, escreve o caso em mil novecentos e vinte e três. Chama de ilusão dos sósias. Hoje, o nome dele batiza a condição: síndrome de Capgras.",
  "animacao": CINE(close(CAPGRAS, "serio", 0.5, camera="push", luz="direita", marcas=[marca("nome", "JOSEPH CAPGRAS", 8, 36), marca("livre", "PSIQUIATRA · 1923", 8, 46)]), detalhe("carta", camera="push"), grade="noite")},
 {"texto": "Por setenta anos, a explicação foi psicológica. Freud estava na moda, então diziam: a paciente tem sentimentos proibidos pelo marido, e para não lidar com eles, inventa que ele é outro. Ninguém olhou para o cérebro.",
  "animacao": CINE(lugar("universidade", "dourado", 0.5, "push", figuras=[fig("anos30", 900, "apontando", "neutro", seed=1010), fig("anos30", 1200, "ouvindo", "neutro", seed=1011)]), texto("“SENTIMENTOS PROIBIDOS”", "a explicação por 70 anos"), grade="dourado")},

 {"texto": "Madame M. foi internada e viveu anos no hospital, convencida até o fim. Nos registros, Capgras anotou que ela era lúcida em tudo o mais: fazia contas, lembrava de datas, conversava com educação. A loucura dela tinha um endereço exato: os rostos de quem amava.",
  "animacao": CINE(lugar("hospital", "dourado", 0.5, "push", figuras=[fig("anos30mulher", 960, "sentado", "neutro", seed=1006)]), close(MADAME, "neutro", "serio", 0.5, camera="push", luz="esquerda"), grade="dourado")},
 CAP(2, "David"),
 {"texto": "San Diego, anos noventa. Você se chama David. Tem trinta anos. Sofre um acidente de carro grave e passa semanas em coma. Quando acorda, parece recuperado: fala, anda, lembra de tudo. Até voltar para casa.", "local": {"texto": "San Diego, Califórnia", "ano": 1993},
  "animacao": CINE(lugar("cidade", "noite", 0.35, "mao", luz=True, forca=1.3), close(dict(DAVID, sangue=True), "fechado", "surpresa", 0.5, 0.7, "push", "close", "esquerda", marcas=[marca("nome", "DAVID", 8, 36), marca("idade", "30 ANOS", 8, 46)]), lugar("hospital", "dia", camera="pull", figuras=[fd(960, "andando", "feliz")]), grade="noite")},
 {"texto": "Você olha para os seus pais e diz, com calma: esse homem é idêntico ao meu pai. Mas não é ele. É um impostor. A sua mãe também. Você é educado com eles. Até gosta deles. Só não são os seus pais.",
  "animacao": CINE(close(PAI, "sorriso", "medo", 0.5, 0.4, "push", "close", "direita"), close(DAVID, "neutro", 0.7, camera="mao", luz="esquerda"), texto("“IDÊNTICO AO MEU PAI. MAS NÃO É ELE.”", "David"), grade="frio")},
 {"texto": "Os seus pais te levam a um neurocientista da universidade chamado Vilayanur Ramachandran. E ele percebe uma coisa curiosa: quando o seu pai telefona, você o reconhece na hora. Conversa normalmente. Pai, tudo bem? Só quando ele entra na sala, vira impostor.",
  "animacao": CINE(close(RAMA, "neutro", "surpresa", 0.5, 0.45, "push", "close", "esquerda", marcas=[marca("nome", "V. S. RAMACHANDRAN", 8, 36), marca("livre", "NEUROCIENTISTA · UCSD", 8, 46)]), close(DAVID, "sorriso", 0.75, camera="push", luz="direita"), close(DAVID, "sorriso", "medo", 0.4, camera="mao", luz="direita"), grade="frio")},
 {"texto": "Pela voz, pai. Pelo rosto, impostor. Ramachandran tem uma ideia. E monta um experimento.",
  "animacao": CINE(close(RAMA, "determinado", 0.5, camera="push", luz="esquerda", enquadra="extremo"), lugar("laboratorio", "noite", camera="push", figuras=[fig("jaleco", 900, "apontando", "neutro", seed=1004), fd(1200, "sentado", "neutro")]), grade="frio")},

 {"texto": "Antes do experimento, ele descarta o óbvio. Você não tem esquizofrenia. Não tem outros delírios. Reconhece rostos normalmente: sabe que aquele homem é idêntico ao seu pai, e consegue dizer quem é cada ator na televisão. O problema não é reconhecer. É outra coisa.",
  "animacao": CINE(close(RAMA, "serio", 0.45, camera="push", luz="esquerda"), close(DAVID, "neutro", camera="push", luz="direita", enquadra="medio"), texto("NÃO É RECONHECER", "é outra coisa"), grade="frio")},
 CAP(3, "O fio que liga o rosto ao coração"),
 {"texto": "Ele coloca sensores nos seus dedos, que medem o suor da pele. É assim que se mede emoção sem perguntar: quando você vê algo que te toca, a pele sua um pouquinho. Depois, mostra fotos. Estranhos. Depois, a sua mãe.",
  "animacao": CINE(lugar("laboratorio", "noite", 0.45, "push", figuras=[fd(900, "sentado", "neutro"), fig("jaleco", 1200, "apontando", "neutro", seed=1004)]), close(DAVID, "neutro", camera="push", luz="esquerda", enquadra="medio"), grade="frio")},
 {"texto": "Em qualquer pessoa, a foto da mãe dispara o sensor. O corpo reage antes do pensamento. Em você, nada. A foto da sua mãe e a foto de uma desconhecida produzem exatamente a mesma linha reta.",
  "animacao": CINE(close(MAE, "sorriso", 0.35, camera="push", luz="direita"), texto("LINHA RETA", "a mãe e uma estranha: iguais", 0.7), close(RAMA, "surpresa", "determinado", 0.5, camera="mao", luz="esquerda"), grade="frio")},
 {"texto": "Agora eu explico. Quando você vê um rosto conhecido, duas coisas acontecem ao mesmo tempo. Uma parte do cérebro reconhece: é a minha mãe. Outra parte, ligada à emoção, acende: aquele calor de familiaridade. As duas chegam juntas, e você nem percebe que são duas.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "visual", "quando": 0.2, "rotulo": "RECONHECER + SENTIR", "cor": "amarelo"}}},
 {"texto": "No acidente de David, o fio entre essas duas partes se rompeu. O rosto chega perfeito. O calor não chega. E o cérebro, que odeia contradição, inventa a única explicação que fecha a conta: se parece a minha mãe mas não sinto que é ela, então não é ela. É uma cópia.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "hipocampo", "acao": "apagar", "quando": 0.3, "rotulo": "O FIO ROMPIDO", "cor": "vermelho"}}},
 {"texto": "Pela voz, o caminho é outro, e o fio está inteiro. Por isso, ao telefone, o pai é o pai. Ramachandran publica o caso em mil novecentos e noventa e sete. Pela primeira vez, a síndrome de Capgras tem uma explicação no cérebro, não na alma.",
  "animacao": CINE(c3("neuronios", "DOIS CAMINHOS", 0.5), detalhe("carta", camera="push"), grade="frio")},
 {"texto": "Na mesma época, na Inglaterra, o psicólogo Hadyn Ellis e colegas chegam à mesma conclusão por outro caminho, testando cinco pacientes. A ideia é a mesma: Capgras é o espelho da prosopagnosia do episódio passado. Lá, a pessoa não reconhece, mas sente. Aqui, reconhece, mas não sente.",
  "animacao": CINE(close(ELLIS, "determinado", 0.5, camera="push", luz="direita", marcas=[marca("nome", "HADYN ELLIS", 8, 36), marca("livre", "PSICÓLOGO · CARDIFF", 8, 46)]), texto("O ESPELHO DA PROSOPAGNOSIA", "reconhece, mas não sente"), grade="frio")},

 {"texto": "Ramachandran faz mais um teste, que ele conta nos livros com gosto. Pergunta a David: e o senhor mesmo, quando se olha no espelho? David responde que é ele. Mas, ao olhar fotos antigas, fica em dúvida: aquele rapaz é parecido comigo, mas não tenho certeza de que sou eu.",
  "animacao": CINE(close(RAMA, "sorriso", 0.35, camera="push", luz="esquerda"), close(DAVID, "neutro", "surpresa", 0.5, 0.75, "push", "extremo", "direita"), detalhe("carta", camera="push"), grade="frio")},
 CAP(4, "Viver com impostores"),
 {"texto": "Agora pensa no que é viver assim. Você janta com duas pessoas que são iguais aos seus pais, que te amam, que choram por você. E, para você, são atores. Educados. Bem treinados. Mas atores.",
  "animacao": CINE(lugar("vila-puritana", "noite", 0.45, "push", figuras=[fig("anos30", 800, "sentado", "preocupado", seed=1002), fd(1000, "sentado", "neutro"), fig("anos30mulher", 1200, "sentado", "preocupado", seed=1003)]), close(DAVID, "neutro", "serio", 0.5, camera="mao", luz="esquerda"), grade="noite")},
 {"texto": "David perguntava à mãe onde estava a mãe de verdade. Dizia que a cópia era até mais simpática. Uma vez, perguntou ao pai: por que o senhor finge ser o meu pai? O pai não sabia o que responder.",
  "animacao": CINE(close(DAVID, "neutro", 0.4, camera="push", luz="esquerda"), close(PAI, "triste", camera="push", luz="direita", enquadra="extremo"), grade="noite")},
 {"texto": "Em alguns casos, a história fica perigosa. Há relatos de pacientes que atacaram o impostor para libertar a pessoa verdadeira. Em mil novecentos e noventa e um, nos Estados Unidos, um homem matou o pai, convencido de que era um robô. Não é a regra. Mas é um risco que os médicos levam a sério.",
  "animacao": CINE(lugar("corredor", "noite", 0.5, "mao", forca=1.3), texto("UM RISCO REAL", "quando o delírio vira ação"), grade="sangue")},
 {"texto": "E a síndrome não ataca só pessoas. Há quem ache que o próprio cachorro foi trocado. Que a casa é uma réplica. Um paciente dizia que o seu violão tinha sido substituído por uma cópia barata. Tudo o que tinha um laço emocional vira falso.",
  "animacao": CINE(close(ALAN, "serio", "medo", 0.5, 0.5, "push", "close", "esquerda"), texto("O CACHORRO · A CASA · O VIOLÃO", "tudo o que tinha um laço"), grade="noite")},
 {"texto": "David, com o tempo e com a cicatrização do cérebro, melhorou. Em alguns meses, os pais voltaram a ser os pais. Ele nunca soube explicar o que mudou. Só que, um dia, olhou para a mãe e ela estava de volta.",
  "animacao": CINE(close(DAVID, "serio", "sorriso", 0.5, 0.6, "push", "close", "esquerda"), close(MAE, "triste", "sorriso", 0.5, camera="push", luz="direita"), grade="dourado")},

 {"texto": "Existem casos ainda mais estranhos, da mesma família. Na síndrome de Fregoli, a pessoa acha que um único perseguidor se disfarça de todas as pessoas que ela encontra. Na de Cotard, a pessoa tem certeza de que está morta, de que os órgãos apodreceram, e às vezes para de comer porque, afinal, mortos não comem. Em todos, o mesmo mecanismo: um sentimento que falha, e uma história inventada para explicar.",
  "animacao": CINE(lugar("cidade", "noite", 0.4, "mao", multidao={"n": 10, "traje": "comum", "pose": "andando", "rosto": "neutro"}, forca=1.2), texto("FREGOLI · COTARD", "a mesma família de delírios", 0.7), close(ELLIS, "serio", camera="push", luz="direita"), grade="sangue")},
 CAP(5, "Quando o impostor é você"),
 {"texto": "Mas a maioria dos casos hoje não vem de acidente. Vem de demência. Em pessoas com Alzheimer ou demência com corpos de Lewy, a síndrome é comum: até uma em cada seis pode passar por isso. E, nesses casos, não melhora.",
  "animacao": CINE(lugar("hospital", "dourado", 0.5, "grua", multidao={"n": 8, "traje": "comum", "pose": "sentado", "rosto": "neutro"}), texto("1 EM CADA 6", "em algumas demências"), grade="dourado")},
 {"texto": "Imagina o outro lado. Você cuida da sua esposa há cinquenta anos. Ela tem Alzheimer. E, um dia, ela te olha com medo e pergunta quem é você e o que fez com o marido dela. Você é o impostor da história. E não tem como provar que é você.",
  "animacao": CINE(close(ESPOSA, "neutro", "medo", 0.5, 0.5, "mao", "close", "direita"), close(ALAN, "surpresa", "triste", 0.4, camera="push", luz="esquerda"), texto("“O QUE VOCÊ FEZ COM O MEU MARIDO?”"), grade="noite")},
 {"texto": "Os médicos orientam: não discuta. Não tente provar. Saia da sala, volte alguns minutos depois, às vezes de outra roupa, falando pelo telefone antes de entrar. Porque, pela voz, o fio pode estar inteiro. E o marido volta. Por um tempo.",
  "animacao": CINE(close(RAMA, "serio", 0.4, camera="push", luz="esquerda"), lugar("vila-puritana", "dourado", camera="pull", figuras=[fig("anos30", 900, "andando", "preocupado", seed=1008), fig("anos30mulher", 1200, "sentado", "neutro", seed=1009)]), grade="dourado")},

 {"texto": "A síndrome também aparece, de forma passageira, em quem usa certas drogas, em quem tem enxaqueca grave, e até em pessoas saudáveis muito privadas de sono. Por algumas horas, o fio falha. E a pessoa mais amada do mundo vira uma estranha com o rosto certo.",
  "animacao": CINE(sm("anima/quarto", 0.5, cenario="quarto", luz="apagada", pose="deitado", olhos="abertos", efeito="alerta", camera="rosto"), close(ESPOSA, "sorriso", camera="push", luz="direita"), grade="noite")},
 CAP(6, "E a sua cabeça?"),
 {"texto": "Agora pensa na sua. Toda vez que você olha para alguém que ama, duas coisas acontecem: você reconhece, e você sente. Você nunca percebeu que são duas, porque nunca falharam separadas. Capgras mostra que a certeza de que a sua mãe é a sua mãe não vem dos olhos. Vem do calor.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="visual", quando=0.2, cor="amarelo", rotulo="A CERTEZA VEM DO CALOR"), close(MAE, "sorriso", camera="push", luz="direita"), grade="dourado")},
 {"texto": "E mostra outra coisa, mais inquietante: quando os fatos e os sentimentos não batem, o seu cérebro não fica em dúvida. Ele inventa uma história. Rápido, com convicção, sem pedir licença. Isso acontece com David. E acontece, em escala menor, com você, todos os dias.",
  "animacao": CINE(c3("cabeca", ate=0.5), close(DAVID, "neutro", "determinado", 0.5, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Me conta nos comentários: você já teve a sensação estranha de que alguém próximo estava diferente, sem conseguir dizer o quê?", "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "E VOCÊ?", "texto": "Já sentiu que alguém estava “diferente”?", "a": "Já", "b": "Nunca"}},
 {"texto": "No próximo episódio: e se você começasse a dançar e não conseguisse parar, por dias, até cair? Aconteceu com uma cidade inteira. Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se Você Achasse Que Sua Família Foi Trocada por Impostores? (Síndrome de Capgras)",
 "descricao": "Depois de um acidente de carro, David passou a ter certeza de que os pais tinham sido trocados por sósias idênticos. Ao telefone, reconhecia o pai; pessoalmente, era um impostor. Neste episódio da série E se fosse a sua cabeça?, você vive a síndrome de Capgras e descobre que a certeza de que a sua mãe é a sua mãe não vem dos olhos, vem de um fio entre o rosto e a emoção.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Capgras, J. e Reboul-Lachaux, J. (1923). L'illusion des sosies dans un délire systématisé chronique. Bulletin de la Société Clinique de Médecine Mentale.\n- Hirstein, W. e Ramachandran, V. S. (1997). Capgras syndrome: a novel probe for understanding the neural representation of the identity and familiarity of persons. Proceedings of the Royal Society B.\n- Ellis, H. D., Young, A. W., Quayle, A. H. e De Pauw, K. W. (1997). Reduced autonomic responses to faces in Capgras delusion. Proceedings of the Royal Society B.\n- Ramachandran, V. S. e Blakeslee, S. (1998). Phantoms in the Brain.\n- Josephs, K. A. (2007). Capgras syndrome and its relationship to neurodegenerative disease. Archives of Neurology.\n- Harciarek, M. e Kertesz, A. (2008). The prevalence of misidentification syndromes in neurodegenerative diseases." + FIM_DESC,
 "tags": ["síndrome de Capgras", "impostores", "delírio de sósias", "Ramachandran", "reconhecimento de rostos", "Alzheimer", "neurociência", "casos reais", "e se você", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "Minha mãe foi", "destaque": "trocada por uma cópia", "selo": "CASO REAL"},
}
salvar("021", "E se a sua família fosse trocada por impostores?", cenas, "suspense4", meta)

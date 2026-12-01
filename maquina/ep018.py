import sys; sys.path.insert(0, "maquina")
from doc import *
FIM_DESC = "\n\nArte, animações e cenas 3D feitas pelo canal. Narração com voz sintética.\nDescifre e domine.\n#psicologia #neurociência #documentário"

CLIVE = {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.5, "seed": 701}
CLIVE_VELHO = dict(CLIVE, cabeloCor="#8A8A92", idade=0.85)
DEBORAH = {"cabelo": "longo", "mulher": True, "cabeloCor": "#C79A55", "pele": "#F7DCC8", "idade": 0.3, "seed": 702}
DEBORAH_VELHA = dict(DEBORAH, idade=0.65, cabeloCor="#8A8A92")
MEDICO = {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#C98E63", "idade": 0.45, "seed": 703}
SACKS = {"cabelo": "careca", "barba": "cheia", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.7, "seed": 704, "oculos": True}
ENF = {"cabelo": "coque", "mulher": True, "cabeloCor": "#2A1D16", "pele": "#9A6440", "idade": 0.4, "seed": 705, "chapeu": "touca"}
fc = lambda x, pose="parado", rosto="neutro", **k: fig("comum", x, pose, rosto, seed=701, **k)

cenas = [
 {"texto": "Você abre os olhos. É a primeira vez. Você acabou de acordar, de verdade, pela primeira vez na vida.", "capitulo": "Abertura",
  "animacao": CINE(close(CLIVE, "fechado", "surpresa", 0.3, camera="push", luz="esquerda"), grade="frio")},
 {"texto": "Você pega o caderno e escreve: oito e trinta e um, agora estou realmente acordado. Olha para cima. E a frase anterior diz: oito e vinte e sete, agora estou realmente acordado. Riscada. E a anterior. E a anterior.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(CLIVE, "surpresa", "raiva", 0.5, camera="mao", luz="esquerda", enquadra="extremo"), grade="frio")},
 {"texto": "A sua memória dura entre sete e trinta segundos. Você acorda pela primeira vez centenas de vezes por dia. Há quarenta anos.", "lofi": "forte",
  "animacao": CINE(detalhe("relogio", 0.5, "push", forca=1.6), sm("cabeca/regiao", regiao="hipocampo", acao="apagar", quando=0.1, cor="vermelho"), grade="sangue")},
 {"texto": "Esta é a história real de Clive Wearing, o homem com a pior amnésia já registrada. E da única coisa que ele nunca esqueceu.",
  "animacao": CINE(close(DEBORAH, "sorriso", 0.45, camera="push", luz="direita"), texto("E SE A SUA MEMÓRIA", "DURASSE 7 SEGUNDOS?"), grade="noite")},
 {"texto": "", "animacao": {"tipo": "vinheta"}},

 CAP(1, "O maestro"),
 {"texto": "Londres, mil novecentos e oitenta e cinco. Você se chama Clive Wearing. Tem quarenta e seis anos e é um dos músicos mais respeitados da Inglaterra: maestro, especialista em música antiga, produtor da rádio BBC. Em mil novecentos e oitenta e um, você organizou a música do casamento do príncipe Charles e da princesa Diana.", "local": {"texto": "Londres", "ano": 1985},
  "animacao": CINE(lugar("cidade", "noite", 0.4, "grua", luz=True), close(CLIVE, "determinado", "sorriso", 0.5, camera="push", luz="esquerda", marcas=[marca("nome", "CLIVE WEARING", 8, 36), marca("idade", "46 ANOS · MAESTRO", 8, 46)]), lugar("universidade", "dourado", camera="pull", multidao={"n": 9, "traje": "anos30", "pose": "sentado", "rosto": "feliz"}), grade="dourado")},
 {"texto": "Você casou há um ano e meio com Deborah, uma cantora do seu coro, vinte anos mais nova. Vocês são aquele casal que todo mundo acha exagerado de tão apaixonado.",
  "animacao": CINE(close(DEBORAH, "sorriso", 0.5, camera="push", luz="direita", marcas=[marca("nome", "DEBORAH WEARING", 8, 36), marca("livre", "CANTORA · A ESPOSA", 8, 46)]), lugar("cidade", "dourado", camera="push", figuras=[fc(880, "falando", "feliz"), fig("anos30mulher", 1080, "rindo", "riso", seed=702)]), grade="dourado")},
 {"texto": "A sua memória, naquela época, é o seu instrumento de trabalho. Você guarda partituras inteiras de cor, sabe de cabeça as datas de centenas de compositores do século dezesseis, reconhece uma peça pelos primeiros dois compassos. Os colegas brincam que você é um arquivo que anda.",
  "animacao": CINE(lugar("universidade", "noite", 0.45, "push", figuras=[fc(960, "apontando", "feliz")]), close(CLIVE, "sorriso", camera="push", luz="esquerda", enquadra="medio"), texto("“UM ARQUIVO QUE ANDA”", "os colegas, sobre a sua memória"), grade="noite")},
 {"texto": "Em março, você fica com dor de cabeça. Uma dor que não passa com nada. Febre. Você acha que é gripe. O médico também. Por três dias, você fica em casa, piorando.",
  "animacao": CINE(close(dict(CLIVE, suor=True), "dor", 0.5, camera="mao", luz="esquerda", enquadra="extremo"), lugar("quarto-hotel", "noite", camera="push"), grade="sangue")},
 {"texto": "No quarto dia, Deborah volta do trabalho e você não está em casa. Ela te encontra na rua, confuso, sem saber onde mora. Ela te leva ao hospital. O diagnóstico: encefalite por herpes. O vírus do herpes comum, o da ferida no lábio, entrou no seu cérebro.",
  "animacao": CINE(lugar("cidade", "noite", 0.35, "pan-dir", figuras=[fc(900, "andando", "assustado"), fig("anos30mulher", 1200, "andando", "assustado", seed=702)]), close(DEBORAH, "medo", 0.6, camera="mao", luz="direita"), close(MEDICO, "serio", camera="push", luz="esquerda", marcas=[marca("livre", "ENCEFALITE POR HERPES", 8, 36)]), grade="sangue")},
 {"texto": "Deixa eu explicar. É o mesmo vírus que quase todo mundo carrega. Em casos raríssimos, ele sobe pelos nervos e inflama o cérebro. E ele tem um lugar preferido: os lobos temporais, bem onde ficam o hipocampo e a porta de entrada da memória.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "hipocampo", "objeto": "raios", "fase": "raios", "quando": 0.2, "rotulo": "O VÍRUS NO HIPOCAMPO", "cor": "vermelho"}}},
 {"texto": "Você passa semanas entre a vida e a morte. Quando a febre baixa, os médicos dizem a Deborah que você sobreviveu. O que eles não sabem dizer é o que sobrou.",
  "animacao": CINE(lugar("hospital", "noite", 0.5, "push", figuras=[fc(900, "sentado", "fechado"), fig("anos30mulher", 1200, "parado", "preocupado", seed=702)]), close(DEBORAH, "triste", "medo", 0.5, camera="push", luz="direita"), grade="noite")},

 CAP(2, "Sete segundos"),
 {"texto": "Você acorda, e é como se tivesse acabado de nascer. Não lembra do que aconteceu há um minuto. Deborah sai para pegar um café e volta. Você levanta, abre os braços, grita o nome dela, chora de alegria. Como se não a visse há anos.",
  "animacao": CINE(close(CLIVE, "fechado", "surpresa", 0.3, 0.4, "push", "close", "esquerda"), lugar("hospital", "dia", 0.7, "push", figuras=[fc(880, "dancando", "riso"), fig("anos30mulher", 1150, "andando", "feliz", seed=702)]), close(CLIVE, "sorriso", camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Ela sai de novo. Dois minutos. Volta. E você faz tudo de novo: os braços, o grito, as lágrimas. Toda vez. Por décadas. Deborah conta que, no começo, chorava junto. Depois, aprendeu a sair pela porta e entrar de novo, só para ver você feliz.",
  "animacao": CINE(close(DEBORAH, "sorriso", "triste", 0.5, 0.5, "mao", "close", "direita"), close(CLIVE, "surpresa", "sorriso", 0.3, camera="push", luz="esquerda"), grade="dourado")},
 {"texto": "Os médicos medem: a sua memória dura entre sete e trinta segundos. É a amnésia mais grave que a literatura médica já registrou. Você não guarda nada novo. E o pior: também perdeu quase tudo de antes.",
  "animacao": CINE(detalhe("relogio", 0.4, "push"), close(MEDICO, "serio", 0.7, camera="push", luz="esquerda"), texto("7 A 30 SEGUNDOS", "a amnésia mais grave já registrada"), grade="frio")},
 {"texto": "Você não lembra do casamento. Não lembra que tem filhos do primeiro casamento. Não sabe quem é o primeiro-ministro, nem reconhece uma foto da rainha. Perguntam o que você comeu: você não sabe se comeu.",
  "animacao": CINE(close(CLIVE, "neutro", "triste", 0.5, 0.5, "push", "close", "esquerda"), texto("NÃO LEMBRA DO CASAMENTO", "nem dos filhos, nem da rainha"), grade="noite")},
 {"texto": "Henry Molaison, o H. M. do episódio anterior, tinha perdido só a capacidade de criar lembranças novas. Você perdeu as duas: a porta de entrada e boa parte do arquivo. O vírus levou o hipocampo e queimou os arredores.",
  "animacao": CINE(sm("cabeca/regiao", regiao="hipocampo", acao="apagar", quando=0.3, rotulo="ENTRADA E ARQUIVO"), grade="sangue")},

 {"texto": "O jornalista e cineasta Jonathan Miller filma você, um ano depois da doença, para um documentário chamado Prisioneiro da Consciência. Nas imagens, você joga paciência, e a cada carta virada reage como se o jogo tivesse acabado de começar. O programa choca a Inglaterra.",
  "animacao": CINE(lugar("hospital", "dia", 0.4, "push", figuras=[fc(900, "sentado", "neutro"), fig("anos30", 1200, "apontando", "neutro", seed=710)]), close(CLIVE, "neutro", "surpresa", 0.3, 0.7, "mao", "close", "esquerda"), texto("PRISIONEIRO DA CONSCIÊNCIA", "documentário, 1986"), grade="frio")},
 CAP(3, "O caderno"),
 {"texto": "Você começa a escrever um diário. Não porque alguém pediu. Porque você precisa provar para si mesmo que está vivo. A cada vez que a consciência começa, você anota: agora estou acordado. Pela primeira vez.",
  "animacao": CINE(detalhe("carta", 0.5, "push"), close(CLIVE, "determinado", camera="push", luz="esquerda", enquadra="medio"), grade="noite")},
 {"texto": "E aí você olha a página. Está cheia de frases iguais, com a sua letra, com horários de minutos atrás. Você não lembra de ter escrito nenhuma. Então você risca todas com raiva, porque só a última pode ser verdade. E escreve de novo: agora, sim, estou realmente acordado.",
  "animacao": CINE(close(CLIVE, "surpresa", "raiva", 0.4, 0.5, "mao", "close", "esquerda", forca=1.4), detalhe("carta", camera="push"), grade="noite")},
 {"texto": "Cadernos inteiros assim. Dezenas. Oito e trinta e um, acordado. Oito e trinta e quatro, agora sim acordado. Oito e trinta e nove, completamente acordado, pela primeira vez. Riscado. Riscado. Riscado.",
  "animacao": CINE(texto("8H31 · AGORA ESTOU ACORDADO", "riscado", 0.33), texto("8H34 · AGORA SIM, ACORDADO", "riscado", 0.66), texto("8H39 · PELA PRIMEIRA VEZ", "riscado"), grade="noite")},
 {"texto": "Você diz que a sua vida tem sido como a morte. Que nunca viu um ser humano, nunca ouviu uma palavra, nunca sonhou. Dia e noite, a mesma coisa. Uma frase que você repete: é como estar morto.",
  "animacao": CINE(close(CLIVE, "triste", 0.5, camera="push", luz="esquerda", enquadra="extremo"), texto("“É COMO ESTAR MORTO”", "Clive Wearing"), grade="noite")},
 {"texto": "Você fica agressivo com médicos e enfermeiras que, para você, são estranhos que aparecem do nada. Fica confuso em corredores. Deborah luta por anos para conseguir um lugar que te trate direito.",
  "animacao": CINE(lugar("corredor", "noite", 0.4, "mao", forca=1.3), close(ENF, "neutro", "medo", 0.5, 0.7, "push", "close", "direita"), close(DEBORAH, "determinado", camera="push", luz="direita"), grade="noite")},

 {"texto": "Ela também perde. Perde o marido com quem conversava de madrugada sobre música. Ganha um homem que a ama intensamente por trinta segundos de cada vez, e depois recomeça. Ela escreveu: eu estava de luto por alguém que estava vivo.",
  "animacao": CINE(close(DEBORAH, "triste", 0.5, camera="push", luz="direita", enquadra="extremo"), texto("“DE LUTO POR ALGUÉM QUE ESTAVA VIVO”", "Deborah Wearing"), grade="noite")},
 CAP(4, "A única coisa"),
 {"texto": "E então vem o milagre. Um dia, alguém te coloca na frente de um piano. Você não sabe o que é aquilo. Não sabe que foi músico. Senta. E toca.",
  "animacao": CINE(close(CLIVE, "neutro", 0.3, camera="push", luz="esquerda"), lugar("universidade", "dourado", 0.7, "push", figuras=[fc(960, "sentado", "neutro")]), close(CLIVE, "neutro", "sorriso", 0.4, camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Toca Bach de cor. Lê partitura. Rege o coro, com os gestos exatos de um maestro, dando a entrada certa para cada voz. Enquanto a música dura, você é inteiro. Quando ela para, em segundos, você volta ao nada.",
  "animacao": CINE(lugar("universidade", "dourado", 0.5, "grua", multidao={"n": 9, "traje": "anos30", "pose": "parado", "rosto": "feliz"}, figuras=[fc(960, "apontando", "feliz")]), close(CLIVE, "sorriso", "neutro", 0.5, 0.85, "push", "close", "esquerda"), preto(), grade="dourado")},
 {"texto": "O neurologista Oliver Sacks, que te visitou e escreveu sobre você, explicou: a música não é uma lembrança. É um fluxo. Cada nota puxa a próxima. Você não precisa lembrar: só precisa estar dentro dela. E a memória do corpo, a dos movimentos, o vírus não levou.",
  "animacao": CINE(close(SACKS, "determinado", 0.5, camera="push", luz="direita", marcas=[marca("nome", "OLIVER SACKS", 8, 36), marca("livre", "NEUROLOGISTA", 8, 46)]), c3("neuronios", "A MÚSICA É UM FLUXO"), grade="frio")},
 {"texto": "E tem a outra coisa que o vírus não levou. Deborah. Você não sabe dizer quando a conheceu, nem onde se casaram, nem o que fizeram ontem. Mas sabe quem ela é. E sabe que a ama. Toda vez que ela entra, é a mulher da sua vida chegando.",
  "animacao": CINE(close(DEBORAH_VELHA, "sorriso", 0.4, camera="push", luz="direita"), close(CLIVE_VELHO, "surpresa", "sorriso", 0.3, camera="mao", luz="esquerda"), grade="dourado")},
 {"texto": "Deborah tentou ir embora. Mudou para os Estados Unidos, pediu o divórcio, tentou recomeçar. Não conseguiu. Voltou, e em dois mil e dois vocês renovaram os votos de casamento. Você não lembra da cerimônia. Lembra dela.",
  "animacao": CINE(lugar("cidade", "dia", 0.3, "pan-esq", pessoa="andando"), close(DEBORAH_VELHA, "triste", "sorriso", 0.5, 0.7, "push", "close", "direita"), lugar("vila-puritana", "dourado", camera="pull", figuras=[fc(880, "parado", "feliz"), fig("anos30mulher", 1080, "parado", "feliz", seed=702)]), grade="dourado")},

 {"texto": "Com o tempo, aparece uma coisa que ninguém esperava. Você aprende, sem saber que aprende. Sabe o caminho até o refeitório, mesmo jurando que nunca esteve lá. Reconhece uma enfermeira como alguém bom, sem saber o nome dela. E, quando Deborah telefona, você diz que ela acabou de sair, mesmo que faça semanas.",
  "animacao": CINE(lugar("corredor", "dia", 0.4, "push"), close(ENF, "sorriso", 0.65, camera="push", luz="direita"), close(CLIVE_VELHO, "neutro", "sorriso", 0.5, camera="mao", luz="esquerda"), grade="frio")},
 CAP(5, "O que é uma pessoa?"),
 {"texto": "Aqui eu volto. Clive levanta uma pergunta que a filosofia faz há séculos: se você não lembra de nada, você ainda é você? A resposta dele, sem querer, foi: sim. O jeito de rir, o gosto pela música, o amor pela esposa, o humor, até a raiva. Tudo isso ficou. A pessoa não mora só na memória.", "quem": "cifrinho",
  "animacao": {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": {"regiao": "tudo", "quando": 0.2, "rotulo": "VOCÊ AINDA É VOCÊ?", "cor": "amarelo"}}},
 {"texto": "Os cientistas chamam isso de memória implícita: o que você sabe sem saber que sabe. Andar de bicicleta, tocar piano, gostar de alguém. Ela fica guardada em outras regiões, fora do hipocampo. É a parte de você que sobrevive quando o resto vai embora.",
  "animacao": CINE(c3("neuronios", "MEMÓRIA IMPLÍCITA", 0.5), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="FORA DO HIPOCAMPO"), grade="frio")},
 {"texto": "Deborah escreveu um livro sobre vocês, chamado Para Sempre Hoje. Numa das passagens, ela conta que te perguntou se você era feliz. Você respondeu: agora que você está aqui, sim. E perguntou há quanto tempo ela tinha chegado. Ela disse: cinco segundos.",
  "animacao": CINE(detalhe("carta", 0.4, "push"), close(CLIVE_VELHO, "sorriso", 0.7, camera="push", luz="esquerda"), texto("“AGORA QUE VOCÊ ESTÁ AQUI, SIM”", "Clive, sobre ser feliz"), grade="dourado")},
 {"texto": "Clive ainda está vivo, com mais de oitenta anos, numa casa de cuidados na Inglaterra. Ainda toca. Ainda escreve no caderno que acabou de acordar. E ainda abre os braços quando Deborah entra.",
  "animacao": CINE(lugar("vila-puritana", "dourado", 0.45, "grua"), close(CLIVE_VELHO, "neutro", "sorriso", 0.4, camera="push", luz="esquerda"), grade="dourado")},

 CAP(6, "E a sua cabeça?"),
 {"texto": "Agora pensa em você. Você passa o dia guardando coisas sem perceber: o caminho de volta, o nome de quem acabou de conhecer, o que falou no almoço. O seu hipocampo faz isso em silêncio, milhares de vezes por dia, e você só nota quando ele falha e esquece onde deixou a chave.",
  "animacao": CINE(sm("cabeca/regiao", 0.55, regiao="hipocampo", quando=0.2, cor="amarelo", rotulo="MILHARES DE VEZES POR DIA"), lugar("cidade", "dia", camera="pull", pessoa="andando"), grade="frio")},
 {"texto": "E pensa no que ficaria se tudo isso fosse embora. Não a lista de fatos. O jeito. O que você ama sem precisar explicar. Isso, Clive mostrou, é o que você é de verdade.",
  "animacao": CINE(close(CLIVE, "sorriso", 0.5, camera="push", luz="esquerda"), close(DEBORAH, "sorriso", camera="push", luz="direita"), grade="dourado")},
 {"texto": "Faz o teste: tenta lembrar o nome da última pessoa que te atendeu numa loja ou num telefone. Lembra?",
  "animacao": {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": "TESTE", "texto": "O nome de quem te atendeu hoje?", "a": "Lembro", "b": "Nem reparei"}},
 {"texto": "Pensa.", "animacao": {"tipo": "contagem"}},
 {"texto": "Me conta nos comentários: se você perdesse toda a memória, o que acha que ficaria de você?",
  "animacao": CINE(close(CLIVE_VELHO, "sorriso", 0.6, camera="push", luz="esquerda", marcas=[marca("livre", "O QUE FICARIA DE VOCÊ?", 56, 30)]), detalhe("carta", camera="pull"), grade="noite")},
 {"texto": "No próximo episódio: e se você não sentisse dor nenhuma? Parece um superpoder. É uma sentença. Se inscreve pra não perder a série. Eu sou o Cifrinho. Descifre e domine.", "animacao": {"tipo": "encerramento"}, "capitulo": "Próximo episódio"},
]
meta = {
 "titulo": "E Se a Sua Memória Durasse 7 Segundos? (Clive Wearing)",
 "descricao": "Em 1985, o maestro inglês Clive Wearing teve uma encefalite por herpes que destruiu o hipocampo. Desde então, a memória dele dura entre 7 e 30 segundos: ele acorda pela primeira vez centenas de vezes por dia, escreve isso num caderno e risca a frase anterior. Mas ainda toca piano, rege um coro e reconhece a esposa, Deborah, toda vez que ela entra. Neste episódio da série E se fosse a sua cabeça?, você vive a amnésia mais grave já registrada, e descobre o que sobra de uma pessoa quando a memória vai embora.\n\nCAPÍTULOS\n{capitulos}\n\nFONTES\n- Wearing, D. (2005). Forever Today: A Memoir of Love and Amnesia.\n- Sacks, O. (2007). The Abyss (The New Yorker) e Musicophilia: Tales of Music and the Brain.\n- Wilson, B. A., Baddeley, A. D. e Kapur, N. (1995). Dense amnesia in a professional musician following herpes simplex virus encephalitis. Journal of Clinical and Experimental Neuropsychology.\n- Wilson, B. A. e Wearing, D. (1995). Prisoner of consciousness: a state of just awakening following herpes simplex encephalitis. Em Broken Memories.\n- Documentário Prisoner of Consciousness (ITV, 1986) e The Man with the 7 Second Memory (ITV, 2005)." + FIM_DESC,
 "tags": ["Clive Wearing", "memória de 7 segundos", "amnésia", "hipocampo", "encefalite", "Deborah Wearing", "Oliver Sacks", "casos reais", "e se você", "neurociência", "documentário", "descifre"],
 "categoria": "27",
 "thumb": {"linha1": "Memória de", "destaque": "7 segundos", "selo": "CASO REAL"},
}
salvar("018", "E se a sua memória durasse 7 segundos?", cenas, "drama2", meta)

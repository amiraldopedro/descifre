"""Lote de Shorts de dezembro: slots 06/12 19:30 -> 31/12 (08:00, 13:00, 19:30 BRT).
Gera roteiros/sNN.json + sNN.meta.json e maquina/shorts_dez.json (id, slot UTC)."""
import sys, json, datetime as dt
sys.path.insert(0, "maquina")
from doc import CINE, close, lugar, texto, preto, sm, detalhe, fig

VOZ = "en-US-BrianMultilingualNeural"
HASH = "\n\n#psicologia #curiosidades #shorts"

# ---------- rostos (mesmos seeds dos episódios) ----------
R = {
 "gage": {"cabelo": "lateral", "barba": "costeleta", "cabeloCor": "#4A3324", "pele": "#E8C4A2", "idade": 0.35, "seed": 101, "tapaOlho": True},
 "tesla": {"cabelo": "repartido", "barba": "bigode", "cabeloCor": "#1C1612", "pele": "#F2D2B6", "idade": 0.4, "seed": 201},
 "moniz": {"cabelo": "careca", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.75, "seed": 301, "oculos": True},
 "hm": {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.3, "seed": 401},
 "einstein": {"cabelo": "baguncado", "barba": "bigode", "cabeloCor": "#D8D8DC", "pele": "#F2D2B6", "idade": 0.8, "seed": 501},
 "kaspar": {"cabelo": "baguncado", "barba": "nenhuma", "cabeloCor": "#7A5233", "pele": "#F7DCC8", "idade": 0.15, "seed": 601},
 "silvano": {"cabelo": "repartido", "barba": "nenhuma", "cabeloCor": "#1C1612", "pele": "#E8C4A2", "idade": 0.5, "seed": 701, "suor": True},
 "menina": {"cabelo": "longo", "mulher": True, "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.05, "seed": 801},
 "clive": {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#8A8A92", "pele": "#F2D2B6", "idade": 0.65, "seed": 901},
 "ashlyn": {"cabelo": "longo", "mulher": True, "cabeloCor": "#C79A55", "pele": "#F7DCC8", "idade": 0.1, "seed": 1001},
 "oliver": {"cabelo": "careca", "barba": "cheia", "cabeloCor": "#D8D8DC", "pele": "#F2D2B6", "idade": 0.75, "seed": 1101},
 "capgras": {"cabelo": "coque", "mulher": True, "cabeloCor": "#7A5233", "pele": "#F7DCC8", "idade": 0.45, "seed": 1201},
 "frau": {"cabelo": "coque", "mulher": True, "cabeloCor": "#4A3324", "pele": "#E8C4A2", "idade": 0.4, "seed": 1221, "chapeu": "touca"},
 "mao": {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#9A6440", "idade": 0.5, "seed": 1251},
 "joel": {"cabelo": "curto", "barba": "cavanhaque", "cabeloCor": "#4A3324", "pele": "#F2D2B6", "idade": 0.4, "seed": 1301, "oculos": True},
 "voce": {"cabelo": "curto", "barba": "nenhuma", "cabeloCor": "#2A1D16", "pele": "#C98B5E", "idade": 0.3, "seed": 1999},
}

def CAB(regiao="frontal", rotulo=None, cor="vermelho", **k):
    p = {"regiao": regiao, "quando": 0.3, "cor": cor, **k}
    if rotulo: p["rotulo"] = rotulo
    return {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": p}

def CTA(t): return {"tipo": "cta", "texto": t}
def TW(curt, rep, reacao="surpreso", titulo="A CIÊNCIA DIZ"):
    return {"tipo": "tweet", "curtidas": curt, "reposts": rep, "reacao": reacao, "titulo": titulo}
def CON(nome, frase, rotulo=None):
    a = {"tipo": "conceito", "nome": nome, "frase": frase}
    if rotulo: a["rotulo"] = rotulo
    return a
def Q(cenario="quarto", **k): return {"tipo": "sobmedida", "nome": "anima/quarto", "props": {"cenario": cenario, **k}}
def C3(nome, t=None):
    a = {"tipo": "cena3d", "nome": nome}
    if t: a["texto"] = t
    return a
def ILU(nome, t=None):
    a = {"tipo": "ilustracao", "nome": nome}
    if t: a["texto"] = t
    return a
def PERG(texto_, a, b, rotulo="TESTE"): return {"tipo": "pergunta", "numero": 1, "total": 1, "rotulo": rotulo, "texto": texto_, "a": a, "b": b}

def S(t, a, **k): return {"texto": t, "animacao": a, **k}

# ---------- documentários (para call-shorts) ----------
DOCS = {
 "010": ("E Se Uma Barra de Ferro Atravessasse a Sua Cabeça? (Phineas Gage)", "02"),
 "011": ("E Se Você Fosse Nikola Tesla? Como Funcionaria a Sua Cabeça", "04"),
 "012": ("E Se Fizessem Uma Lobotomia em Você? A Cirurgia Que Ganhou o Nobel", "06"),
 "013": ("E Se Você Nunca Mais Guardasse Uma Lembrança? (O Caso H.M.)", "08"),
 "014": ("E Se Roubassem o Seu Cérebro Depois de Morto? (O Cérebro de Einstein)", "10"),
 "015": ("E Se Você Fosse Criado no Escuro Até os 16 Anos? (Kaspar Hauser)", "12"),
 "016": ("E Se Você Nunca Mais Conseguisse Dormir? (Insônia Familiar Fatal)", "14"),
 "017": ("E Se Tirassem Metade do Seu Cérebro? (Hemisferectomia)", "16"),
 "018": ("E Se a Sua Memória Durasse 7 Segundos? (Clive Wearing)", "18"),
 "019": ("E Se Você Não Sentisse Dor Nenhuma? (Insensibilidade Congênita à Dor)", "20"),
 "020": ("E Se Você Não Reconhecesse Nenhum Rosto, Nem o da Sua Mãe? (Prosopagnosia)", "22"),
 "021": ("E Se Você Achasse Que Sua Família Foi Trocada por Impostores? (Síndrome de Capgras)", "24"),
 "022": ("E Se Você Dançasse Sem Conseguir Parar? (A Praga da Dança de 1518)", "26"),
 "023": ("E Se a Sua Mão Tivesse Vontade Própria? (Síndrome da Mão Alheia)", "28"),
 "024": ("E Se Você Sentisse a Dor dos Outros no Seu Corpo? (Sinestesia de Toque Espelhado)", "30"),
}

# cada entrada: (id_doc, titulo_curto, trilha, cenas, meta_titulo, descricao, tags)
CALLS = [
 ("010", "Gage: a barra", "misterio", [
   S("Em 1848, uma barra de ferro de um metro atravessou a cabeça deste homem. E ele levantou falando.",
     CINE(lugar("ferrovia", "dia", 0.4, "push", figuras=[fig("operario", 960, "apontando", "neutro", seed=101)]), close(R["gage"], "neutro", "dor", 0.3, camera="mao", flash=True), grade="dourado")),
   S("A barra levou embora o lóbulo frontal esquerdo. A parte que segura o que você sente antes de virar o que você faz.", CAB("frontal-esq", "O FREIO", objeto="barra")),
   S("Phineas Gage sobreviveu doze anos. Mas os amigos diziam: ele não é mais o Gage.", CINE(close(R["gage"], "serio", "triste", 0.5, camera="pull", enquadra="medio"), texto("“ELE NÃO É MAIS O GAGE”"), grade="noite")),
   S("A história inteira, do que ele virou e do que isso diz sobre você, está no documentário do canal.", CTA("A BARRA NA CABEÇA")),
  ], "A Barra de Ferro Que Atravessou a Cabeça Dele #shorts", "Phineas Gage (1848): barra de ferro atravessa o lóbulo frontal esquerdo; sobreviveu com a personalidade mudada (Harlow, 1868; Damasio et al., Science, 1994).", ["phineas gage", "lóbulo frontal", "cérebro", "caso real"]),
 ("010", "Gage: o que mudou", "tenso", [
   S("Teste rápido: você já fez algo que, um segundo depois, pensou: por que eu fiz isso?", CINE(close(R["voce"], "neutro", "surpresa", 0.4, camera="push"), grade="frio")),
   S("Esse segundo de atraso é o seu lóbulo frontal pedindo a palavra. Phineas Gage perdeu esse segundo para sempre.", CAB("frontal", "O SEGUNDO DE ATRASO", cor="amarelo")),
   S("Ele xingava, prometia e não cumpria, mudava de plano a cada hora. Mesma memória, mesma inteligência, outra pessoa.", CINE(close(R["gage"], "raiva", "cansado", 0.5, camera="mao"), lugar("vila-puritana", "noite", camera="pull", figuras=[fig("operario", 960, "andando", "fechado", seed=101)]), grade="noite")),
   S("No documentário do canal, você vive os doze anos dele. Link no comentário fixado.", CTA("O QUE VOCÊ PERDERIA?")),
  ], "Ele Perdeu o Freio do Cérebro e Virou Outra Pessoa #shorts", "Mudança de personalidade após lesão frontal (Harlow, 1868; Macmillan, An Odd Kind of Fame, 2000).", ["phineas gage", "personalidade", "lóbulo frontal", "neurociência"]),

 ("011", "Tesla: o laboratório na cabeça", "misterio", [
   S("Nikola Tesla construía máquinas inteiras dentro da cabeça. E deixava rodando por semanas para ver onde quebravam.",
     CINE(close(R["tesla"], "determinado", 0.45, camera="push"), sm("cabeca/regiao", regiao="visual", quando=0.2, cor="ciano", rotulo="O LABORATÓRIO MENTAL"), grade="frio")),
   S("Ele via as peças com o mesmo detalhe de um objeto real. Hoje chamamos isso de imagem mental extrema. A maioria das pessoas tem um pouco. Ele tinha tudo.", C3("cristais", "IMAGEM MENTAL")),
   S("O mesmo cérebro que fazia isso também o obrigava a contar os passos e a odiar pérolas. Era um pacote só.", CINE(close(R["tesla"], "serio", "medo", 0.5, camera="mao", enquadra="extremo"), grade="noite")),
   S("Como funcionaria a sua cabeça se fosse a dele? Documentário completo no canal.", CTA("E SE FOSSE VOCÊ?")),
  ], "Tesla Construía Máquinas Dentro da Cabeça #shorts", "Tesla descreve em My Inventions (1919) a visualização detalhada de invenções; hiperfantasia (Zeman et al., 2015).", ["nikola tesla", "imagem mental", "hiperfantasia", "gênio"]),
 ("011", "Tesla: teste de imagem mental", "leve", [
   S("Fecha o olho e imagina uma maçã vermelha. Consegue ver? Nítida ou só a ideia dela?", PERG("Você vê a maçã?", "Nítida, quase real", "Só sei que é uma maçã")),
   S("Pensa.", {"tipo": "contagem"}),
   S("Se você viu nítida, tem hiperfantasia leve. Se não viu nada, afantasia. Tesla estava no extremo: via máquinas inteiras funcionando.", CINE(close(R["tesla"], "neutro", "sorriso", 0.5, camera="push"), grade="dourado")),
   S("E ele usava isso para inventar sem desenhar. A cabeça dele inteira está no documentário do canal.", CTA("VOCÊ VIU A MAÇÃ?")),
  ], "Teste: Você Consegue Ver a Maçã na Sua Cabeça? #shorts", "Teste de vividez da imagem mental (VVIQ, Marks 1973); afantasia e hiperfantasia (Zeman et al., 2015).", ["afantasia", "hiperfantasia", "teste", "tesla", "imagem mental"]),

 ("012", "Lobotomia: o picador", "tenso", [
   S("Em 1949, um médico ganhou o Nobel por enfiar um instrumento no cérebro das pessoas e girar.",
     CINE(close(R["moniz"], "serio", 0.4, camera="push"), detalhe("picador", camera="push"), grade="noite")),
   S("A lobotomia cortava as ligações do lóbulo frontal. A agitação sumia. E, junto, sumia a pessoa.", CAB("frontal", "CORTADO", objeto="picador", acao="apagar")),
   S("Nos Estados Unidos, fizeram isso em mais de quarenta mil pessoas. Algumas em dez minutos, no consultório, com um picador de gelo.", CINE(lugar("sala-cirurgia", "noite", 0.5, "grua", figuras=[fig("medico", 960, "apontando", "neutro", seed=302)]), close(R["voce"], "medo", 0.5, camera="mao", enquadra="extremo"), grade="sangue")),
   S("Como isso aconteceu, e por que parou, está no documentário do canal.", CTA("O NOBEL DO PICADOR")),
  ], "O Nobel Que Foi Dado Para Uma Lobotomia #shorts", "Egas Moniz, Nobel 1949; cerca de 40 mil lobotomias nos EUA (El-Hai, The Lobotomist, 2005).", ["lobotomia", "nobel", "egas moniz", "história da medicina"]),
 ("012", "Lobotomia: quem sobrava", "misterio", [
   S("Depois da lobotomia, a pessoa voltava para casa calma. Obediente. E vazia.", CINE(close(R["capgras"], "neutro", "fechado", 0.6, camera="pull", enquadra="medio"), grade="frio")),
   S("As famílias diziam: parece que trocaram ela. Porque o lóbulo frontal é onde mora a vontade de querer alguma coisa.", CAB("frontal", "A VONTADE", cor="amarelo", acao="apagar")),
   S("Essa cirurgia foi feita em crianças. Em donas de casa. Numa irmã de presidente. Tudo com aplausos da ciência.", CINE(lugar("hospital", "dia", 0.5, "push", multidao={"n": 6, "traje": "comum", "pose": "parado", "rosto": "neutro"}), close(R["moniz"], "sorriso", "serio", 0.5, camera="push"), grade="dourado")),
   S("E se fizessem em você? É o documentário desta semana no canal.", CTA("E SE FOSSE EM VOCÊ?")),
  ], "Eles Voltavam Calmos. E Vazios. #shorts", "Efeitos da lobotomia frontal: apatia e perda de iniciativa (Valenstein, Great and Desperate Cures, 1986).", ["lobotomia", "lóbulo frontal", "casos reais", "psicologia"]),

 ("013", "H.M.: 1953", "misterio", [
   S("Em 1953, um cirurgião tirou um pedaço do cérebro deste rapaz para curar as convulsões. Curou. E ele nunca mais guardou uma lembrança nova.",
     CINE(lugar("sala-cirurgia", "noite", 0.45, "push", figuras=[fig("medico", 960, "falando", "neutro", seed=402)]), close(R["hm"], "neutro", "surpresa", 0.5, camera="push"), grade="frio")),
   S("O pedaço era o hipocampo. A parte que pega o que está acontecendo agora e grava. Sem ele, cada minuto apaga o anterior.", CAB("hipocampo", "O GRAVADOR", cor="ciano", acao="apagar")),
   S("Henry viveu até os oitenta e dois anos. Para ele, cada dia foi o primeiro dia depois da cirurgia.", CINE(close(dict(R["hm"], idade=0.8, cabeloCor="#D8D8DC"), "sorriso", "neutro", 0.5, camera="pull"), texto("55 ANOS", "sem uma lembrança nova"), grade="noite")),
   S("O caso que ensinou tudo o que sabemos sobre memória está no documentário do canal.", CTA("E SE FOSSE VOCÊ?")),
  ], "O Homem Que Não Guardou Uma Lembrança em 55 Anos #shorts", "Paciente H.M. (Henry Molaison), Scoville & Milner, 1957; Corkin, Permanent Present Tense, 2013.", ["paciente hm", "hipocampo", "memória", "caso real"]),
 ("013", "H.M.: a estrela", "leve", [
   S("Todo dia pediam a Henry para desenhar uma estrela olhando só pelo espelho. E todo dia ele dizia: nunca fiz isso.", CINE(close(R["hm"], "neutro", "surpresa", 0.4, camera="push"), detalhe("carta", camera="push"), grade="dourado")),
   S("Mas a mão dele melhorava. Cada dia um pouco. Sem ele saber que tinha treinado.", ILU("engrenagens", "A MÃO LEMBRA")),
   S("Foi assim que descobrimos: você tem mais de uma memória. A que conta histórias e a que anda de bicicleta. Elas moram em lugares diferentes.", CAB("tudo", "DUAS MEMÓRIAS", cor="ciano")),
   S("O documentário sobre o homem sem memória está no canal. Vai, antes que você esqueça.", CTA("VOCÊ TEM DUAS MEMÓRIAS")),
  ], "Ele Nunca Lembrava de Treinar, Mas Melhorava #shorts", "Aprendizado motor preservado em H.M. (Milner, 1962): memória procedural x declarativa.", ["memória procedural", "paciente hm", "neurociência", "curiosidades"]),

 ("014", "Einstein: o roubo", "tenso", [
   S("Em 1955, Einstein morreu. Sete horas depois, o cérebro dele estava num pote, na casa de um patologista. Ninguém tinha autorizado.",
     CINE(lugar("hospital", "noite", 0.4, "push"), detalhe("cranio", 0.7, "push"), close(R["einstein"], "fechado", camera="pull"), grade="noite")),
   S("Thomas Harvey levou o cérebro para casa, cortou em duzentos e quarenta pedaços e guardou por quarenta anos. Em potes de maionese.", CINE(close(dict(R["moniz"], seed=502, idade=0.5, cabelo="curto"), "determinado", "medo", 0.5, camera="mao"), grade="sangue")),
   S("Quando finalmente estudaram, acharam diferenças. Mais células de apoio. Um lobo parietal maior. Mas será que isso explica alguma coisa?", CAB("tudo", "O QUE ACHARAM", cor="amarelo")),
   S("A história completa do cérebro roubado está no documentário do canal.", CTA("O CÉREBRO ROUBADO")),
  ], "Roubaram o Cérebro de Einstein #shorts", "Thomas Harvey remove o cérebro de Einstein em 1955 sem autorização prévia (Paterniti, Driving Mr. Albert, 2000; Diamond et al., 1985).", ["einstein", "cérebro de einstein", "história real", "neurociência"]),
 ("014", "Einstein: a genialidade pesa?", "misterio", [
   S("O cérebro de Einstein pesava um quilo e duzentos e trinta gramas. Menos que a média.", TW(61200, 4800, "pensativo")),
   S("Então o que fazia dele um gênio? Talvez a forma. Talvez as conexões. Talvez nada que dê para ver num pote. O documentário do canal mostra o que acharam.", CTA("PESA MENOS QUE O SEU")),
  ], "O Cérebro de Einstein Era Menor Que a Média #shorts", "Massa de 1.230 g (Witelson et al., Lancet, 1999); diferenças no lobo parietal.", ["einstein", "cérebro", "gênio", "curiosidades"]),

 ("015", "Kaspar: o escuro", "misterio", [
   S("Em 1828, um garoto apareceu numa praça da Alemanha. Mal andava. Só sabia dizer uma frase. Tinha passado a vida inteira num porão escuro.",
     CINE(lugar("vila-puritana", "dia", 0.45, "grua", figuras=[fig("comum", 960, "parado", "assustado", seed=601, escala=0.8)]), close(R["kaspar"], "medo", "surpresa", 0.5, camera="push"), grade="dourado")),
   S("Kaspar Hauser enxergava no escuro e não suportava a luz do dia. O cérebro dele tinha se construído para o porão.", CAB("visual", "FEITO PARA O ESCURO", cor="ciano")),
   S("Em poucos anos, aprendeu a ler, escrever e tocar piano. E aí foi assassinado. O caso nunca foi resolvido.", CINE(close(R["kaspar"], "sorriso", "medo", 0.5, 0.7, "mao", "close"), preto(), grade="noite")),
   S("O documentário conta o que o cérebro dele revelou sobre o seu. Está no canal.", CTA("O MENINO DO PORÃO")),
  ], "O Menino Que Cresceu no Escuro #shorts", "Kaspar Hauser (Nuremberg, 1828); plasticidade e períodos críticos (Feuerbach, 1832; Kitchen, 2001).", ["kaspar hauser", "plasticidade", "caso real", "mistério"]),
 ("015", "Kaspar: janela fechada", "leve", [
   S("Existe uma idade depois da qual algumas coisas o seu cérebro não aprende mais direito. Chama janela crítica.", CINE(close(R["voce"], "neutro", "surpresa", 0.4, camera="push"), grade="frio")),
   S("Quem não ouve uma língua até os sete anos quase nunca fala sem sotaque. Quem não vê nos primeiros meses pode nunca enxergar direito, mesmo com o olho perfeito.", C3("neuronios", "JANELA CRÍTICA")),
   S("Kaspar Hauser passou dessa janela num porão. E, ainda assim, aprendeu quase tudo. Quase.", CINE(close(R["kaspar"], "triste", "determinado", 0.5, camera="push"), grade="dourado")),
   S("O que ele conseguiu e o que nunca recuperou está no documentário do canal.", CTA("JANELA CRÍTICA")),
  ], "A Idade Depois da Qual o Cérebro Não Aprende Igual #shorts", "Períodos críticos: Hubel & Wiesel (1963); aquisição de linguagem (Lenneberg, 1967; Johnson & Newport, 1989).", ["período crítico", "aprendizado", "cérebro", "kaspar hauser"]),

 ("016", "Insônia fatal: a família", "tenso", [
   S("Existe uma família na Itália em que as pessoas, por volta dos cinquenta anos, param de dormir. E nunca mais dormem. Até morrer.",
     CINE(close(R["silvano"], "cansado", "medo", 0.5, camera="push", luz="direita"), texto("INSÔNIA FAMILIAR FATAL"), grade="noite")),
   S("É uma doença genética. Uma proteína dobra errado e destrói o tálamo, o interruptor do sono.", CAB("tudo", "O INTERRUPTOR", cor="vermelho", acao="apagar")),
   S("Silvano, em 1984, sabia o que vinha. Viu o pai e as irmãs. Filmou a si mesmo até o fim para a ciência.", CINE(lugar("casa", "noite", 0.5, "push", luz=True, figuras=[fig("comum", 960, "sentado", "cansado", seed=701)]), close(R["silvano"], "serio", 0.5, camera="pull", enquadra="medio"), grade="frio")),
   S("E se fosse na sua família? É o documentário desta semana no canal.", CTA("E SE FOSSE VOCÊ?")),
  ], "A Família Que Para de Dormir e Morre #shorts", "Insônia familiar fatal (Lugaresi et al., NEJM, 1986); Max, The Family That Couldn't Sleep (2006).", ["insônia familiar fatal", "sono", "doença rara", "caso real"]),
 ("016", "Insônia: o que o sono faz", "misterio", [
   S("Quantos dias você aguenta sem dormir? O recorde é onze. E a pessoa já tinha alucinações no terceiro.", TW(88400, 7100, "surpreso")),
   S("Sem sono, o cérebro não limpa o lixo que produz durante o dia. O documentário sobre a família que nunca mais dormiu está no canal.", CTA("11 DIAS")),
  ], "Quantos Dias Dá Para Ficar Sem Dormir? #shorts", "Randy Gardner (1964), 11 dias; sistema glinfático (Xie et al., Science, 2013).", ["sem dormir", "sono", "recorde", "cérebro"]),

 ("017", "Metade do cérebro: a menina", "misterio", [
   S("Esta menina teve metade do cérebro removida aos seis anos. Hoje ela fala, anda, estuda e faz piada.",
     CINE(close(R["menina"], "sorriso", 0.45, camera="push"), sm("cabeca/regiao", regiao="hemisferio-esq", quando=0.2, cor="vermelho", acao="apagar", rotulo="METADE"), grade="dourado")),
   S("A cirurgia se chama hemisferectomia. É feita quando as convulsões vêm de um lado só e não param com nada.", CINE(lugar("sala-cirurgia", "noite", 0.5, "grua", figuras=[fig("medico", 960, "falando", "neutro", seed=1702)]), grade="frio")),
   S("A metade que sobra aprende a fazer o trabalho das duas. Quanto mais nova a criança, melhor. O cérebro se reorganiza.", C3("cerebro", "REORGANIZA")),
   S("Como é viver com meio cérebro? Documentário completo no canal.", CTA("MEIO CÉREBRO")),
  ], "Ela Vive Com Metade do Cérebro #shorts", "Hemisferectomia em crianças (Pulsifer et al., 2004; Kliemann et al., Cell Reports, 2019).", ["hemisferectomia", "plasticidade", "cérebro", "caso real"]),
 ("017", "Metade: lado esquerdo e direito", "leve", [
   S("Mentira que te contaram: você não é lado esquerdo ou lado direito do cérebro. Os dois trabalham em tudo.", CINE(close(R["voce"], "neutro", "surpresa", 0.4, camera="push"), grade="frio")),
   S("A prova são as pessoas que vivem com uma metade só. Elas fazem matemática e arte. Falam e sentem. Com a metade que sobrou.", CAB("hemisferio-esq", "AS DUAS FAZEM TUDO", cor="ciano")),
   S("O que muda é como a metade que fica se reorganiza. E isso é o assunto do documentário do canal.", CTA("MENTIRA QUE TE CONTARAM")),
  ], "Você Não É 'Lado Direito do Cérebro' #shorts", "O mito da lateralização de personalidade (Nielsen et al., PLOS ONE, 2013).", ["mito", "cérebro", "lado direito", "psicologia"]),

 ("018", "Clive: 7 segundos", "misterio", [
   S("Clive Wearing tem a memória mais curta já registrada. Sete segundos. Ele cumprimenta a esposa como se não a visse há anos. Toda vez que ela sai da sala.",
     CINE(close(R["clive"], "sorriso", "surpresa", 0.4, camera="push"), lugar("casa", "dia", camera="pull", figuras=[fig("comum", 960, "sentado", "feliz", seed=901)]), grade="dourado")),
   S("Um vírus destruiu o hipocampo dele em 1985. Desde então, ele acorda o tempo inteiro. Escreve no diário: agora sim, estou acordado. E risca a linha de cima.", detalhe("carta", camera="push") if False else CINE(detalhe("carta", 0.5, "push"), close(R["clive"], "determinado", "raiva", 0.5, camera="mao"), grade="frio")),
   S("Mas ele ainda toca piano. E ainda ama a esposa. Tem coisas que o cérebro guarda em outro lugar.", CAB("hipocampo", "O QUE SOBRA", cor="amarelo", acao="apagar")),
   S("Documentário completo no canal. E se a sua memória durasse sete segundos?", CTA("7 SEGUNDOS")),
  ], "O Homem Com Memória de 7 Segundos #shorts", "Clive Wearing, encefalite por herpes (1985); Wearing, Forever Today (2005); Sacks, Musicophilia (2007).", ["clive wearing", "memória", "amnésia", "caso real"]),
 ("018", "Clive: o diário", "tenso", [
   S("Ele escreve no diário: 8h31, acordei pela primeira vez. Depois risca. 8h34, agora sim, acordei de verdade. Risca. 8h40, agora, finalmente. São milhares de páginas assim.", TW(132000, 15400, "triste", "CASO REAL")),
   S("A vida de Clive Wearing está no documentário do canal. Vê antes de esquecer.", CTA("MILHARES DE PÁGINAS")),
  ], "O Diário Mais Triste do Mundo #shorts", "Diário de Clive Wearing descrito em Wearing, Forever Today (2005).", ["clive wearing", "diário", "amnésia", "história real"]),

 ("019", "Dor: a menina que não sente", "tenso", [
   S("Ashlyn nasceu sem sentir dor. Parece superpoder. Aos dois anos, mastigou a própria língua. Aos cinco, queimou a mão e não tirou do fogão.",
     CINE(close(R["ashlyn"], "sorriso", "neutro", 0.4, camera="push"), lugar("casa", "dia", camera="push", figuras=[fig("comum", 960, "parado", "feliz", seed=1001, escala=0.7)]), grade="dourado")),
   S("É um gene. Um canal de sódio que não funciona. O sinal de dor nasce no corpo e nunca chega ao cérebro.", CAB("tudo", "O SINAL NÃO CHEGA", cor="ciano", acao="apagar")),
   S("A dor é o alarme mais antigo do seu corpo. Quem não tem, precisa olhar o corpo inteiro toda noite para ver o que quebrou.", CINE(close(R["ashlyn"], "serio", 0.5, camera="pull", enquadra="medio"), texto("A DOR É UM ALARME"), grade="frio")),
   S("E se você não sentisse dor nenhuma? Documentário no canal.", CTA("SEM DOR")),
  ], "Ela Nasceu Sem Sentir Dor (Não É Superpoder) #shorts", "Insensibilidade congênita à dor, gene SCN9A (Cox et al., Nature, 2006); caso de Ashlyn Blocker (NYT, 2012).", ["insensibilidade à dor", "scn9a", "dor", "caso real"]),
 ("019", "Dor: por que dói", "leve", [
   S("A dor não está no seu dedo. Está na sua cabeça. O dedo manda o sinal, mas quem decide se dói, e quanto, é o cérebro.", CINE(close(R["voce"], "dor", "neutro", 0.4, camera="push", flash=True), grade="sangue")),
   S("É por isso que um soldado ferido às vezes não sente nada até sair da batalha. E por que um arranhão à noite dói mais do que de dia.", CAB("tudo", "QUEM DECIDE", cor="vermelho")),
   S("Quem nasce sem esse sistema não vive mais tranquilo. Vive em perigo. A história está no documentário do canal.", CTA("A DOR É NA CABEÇA")),
  ], "A Dor Não Está no Seu Dedo #shorts", "Dor como construção cerebral; analgesia de estresse (Beecher, 1946; Melzack & Wall, 1965).", ["dor", "cérebro", "neurociência", "curiosidades"]),

 ("020", "Rostos: o neurologista", "misterio", [
   S("Este homem não reconhece o próprio rosto no espelho. Nem o da esposa. Nem o seu, se te visse dez vezes.",
     CINE(close(R["oliver"], "neutro", "surpresa", 0.4, camera="push"), grade="frio")),
   S("Prosopagnosia. Uma região específica do cérebro, que só serve para rostos, não funciona. Ele vê olhos, nariz, boca. Mas não junta.", CAB("visual", "A ÁREA DOS ROSTOS", cor="ciano", acao="apagar")),
   S("Ele reconhece as pessoas pela voz, pelo andar, por um brinco. E uma em cada cinquenta pessoas tem um pouco disso. Talvez você.", CINE(lugar("cidade", "dia", 0.5, "grua", multidao={"n": 10, "traje": "comum", "pose": "andando", "rosto": "neutro"}), close(R["oliver"], "sorriso", camera="push"), grade="dourado")),
   S("Faz o teste no documentário do canal.", CTA("VOCÊ RECONHECE ROSTOS?")),
  ], "Ele Não Reconhece o Próprio Rosto no Espelho #shorts", "Prosopagnosia; prevalência ~2% (Kennerknecht et al., 2006); Sacks, The Mind's Eye (2010).", ["prosopagnosia", "rostos", "cérebro", "caso real"]),
 ("020", "Rostos: teste", "leve", [
   S("Teste: você já cumprimentou alguém e só depois percebeu que não conhecia? Ou passou reto por um amigo de cabelo novo?", PERG("Já confundiu gente parecida?", "Direto", "Quase nunca")),
   S("Pensa.", {"tipo": "contagem"}),
   S("Se é direto, você pode estar na faixa leve da prosopagnosia. Uma em cada cinquenta pessoas está, e a maioria não sabe.", CAB("visual", "1 EM 50", cor="amarelo")),
   S("O documentário sobre quem não reconhece nenhum rosto está no canal.", CTA("1 EM CADA 50")),
  ], "Teste: Você Tem Cegueira Para Rostos? #shorts", "Prosopagnosia do desenvolvimento, ~2% (Kennerknecht et al., 2006).", ["teste", "prosopagnosia", "rostos", "psicologia"]),

 ("021", "Capgras: impostores", "tenso", [
   S("Ela olha para o marido e tem certeza: esse homem é idêntico, mas não é ele. É um impostor. Um sósia perfeito.",
     CINE(close(R["capgras"], "neutro", "medo", 0.4, camera="push", luz="direita"), close(R["mao"], "neutro", 0.5, camera="fixa"), grade="noite")),
   S("Síndrome de Capgras. O cérebro reconhece o rosto, mas o fio que liga o rosto à emoção está cortado. Vê o marido, não sente nada. Conclui: não é ele.", CAB("visual", "ROSTO SEM EMOÇÃO", cor="vermelho", acao="apagar")),
   S("Alguns pacientes aceitam o marido pelo telefone. Porque a voz vai por outro caminho, que está inteiro.", CINE(close(R["capgras"], "surpresa", "sorriso", 0.5, camera="push"), texto("PELO TELEFONE, É ELE"), grade="frio")),
   S("E se você achasse que trocaram a sua família? Documentário no canal.", CTA("IMPOSTORES")),
  ], "Ela Acha Que Trocaram o Marido Por Um Sósia #shorts", "Síndrome de Capgras; hipótese da desconexão afetiva (Ellis & Young, 1990; Hirstein & Ramachandran, 1997).", ["síndrome de capgras", "impostor", "cérebro", "caso real"]),
 ("021", "Capgras: o fio da emoção", "misterio", [
   S("Você reconhece sua mãe por dois caminhos: um diz 'é o rosto dela', o outro diz 'é ela', com calor. Se o segundo quebrar, você vê um estranho perfeito.", TW(74300, 6200, "pensativo")),
   S("É real, tem nome, e está no documentário do canal.", CTA("DOIS CAMINHOS")),
  ], "Por Que Alguém Acha Que a Mãe É Uma Impostora #shorts", "Capgras e via emocional de reconhecimento (Hirstein & Ramachandran, 1997).", ["capgras", "reconhecimento", "psicologia", "curiosidades"]),

 ("022", "Dança: 1518", "tenso", [
   S("Em julho de 1518, uma mulher começou a dançar no meio da rua, em Estrasburgo. Não parou. Uma semana depois, eram trinta e quatro. Um mês depois, quatrocentas.",
     CINE(lugar("vila-puritana", "dia", 0.45, "grua", multidao={"n": 10, "traje": "camponesa", "pose": "dancando", "rosto": "assustado"}), close(R["frau"], "cansado", "medo", 0.5, camera="mao"), grade="dourado")),
   S("Dançavam até cair. Alguns morreram. E as autoridades decidiram que a cura era dançar mais: contrataram músicos.", CINE(lugar("vila-puritana", "noite", 0.5, "pan-dir", multidao={"n": 12, "traje": "camponesa", "pose": "dancando", "rosto": "grito"}), preto(), grade="sangue")),
   S("A melhor explicação hoje: histeria coletiva. Medo, fome e crença se espalhando de corpo em corpo. O seu cérebro também faz isso.", CAB("tudo", "CONTÁGIO", cor="vermelho")),
   S("A praga da dança está no documentário do canal.", CTA("DANÇARAM ATÉ MORRER")),
  ], "A Cidade Que Dançou Até Morrer (1518) #shorts", "Praga da dança de Estrasburgo, 1518 (Waller, A Time to Dance, a Time to Die, 2008).", ["praga da dança", "1518", "histeria coletiva", "história"]),
 ("022", "Dança: contágio hoje", "leve", [
   S("Isso ainda acontece. Em 1962, numa escola na Tanzânia, três meninas começaram a rir e não conseguiam parar. Espalhou para mil pessoas. Durou meses.", TW(95100, 8800, "surpreso", "ACONTECEU")),
   S("Histeria coletiva não acabou em 1518. Só mudou de roupa. O documentário está no canal.", CTA("A RISADA QUE NÃO PARAVA")),
  ], "A Epidemia de Risada de 1962 #shorts", "Epidemia de riso de Tanganica (Rankin & Philip, 1963).", ["epidemia de riso", "histeria coletiva", "psicologia", "curiosidades"]),

 ("023", "Mão alheia", "tenso", [
   S("A mão esquerda dele desabotoa a camisa que a direita acabou de abotoar. Ele não manda. Ela faz.",
     CINE(close(R["mao"], "neutro", "raiva", 0.4, camera="push"), grade="noite")),
   S("Síndrome da mão alheia. A ponte entre os dois lados do cérebro foi cortada. Cada lado tem vontade. Só um fala.", CAB("hemisferio-esq", "DOIS LADOS, UMA VOZ", cor="amarelo")),
   S("Alguns pacientes falam com a mão. Gritam com ela. Sentam em cima dela para dormir.", CINE(close(R["mao"], "raiva", "cansado", 0.5, camera="mao", enquadra="extremo"), texto("ELE SENTA EM CIMA DELA"), grade="frio")),
   S("E se a sua mão tivesse vontade própria? Documentário no canal.", CTA("A MÃO QUE DESOBEDECE")),
  ], "A Mão Dele Tem Vontade Própria #shorts", "Síndrome da mão alheia após calosotomia e lesões frontais (Scepkowski & Cronin-Golomb, 2003).", ["mão alheia", "cérebro dividido", "neurociência", "caso real"]),
 ("023", "Cérebro dividido", "misterio", [
   S("Se cortarem a ponte entre as duas metades do seu cérebro, você vira duas pessoas numa só. Uma fala. A outra só aponta. E às vezes discordam.", TW(118000, 12300, "surpreso")),
   S("Isso foi feito em gente. O documentário conta no canal.", CTA("DUAS PESSOAS")),
  ], "Duas Pessoas Dentro de Uma Cabeça #shorts", "Pacientes de cérebro dividido (Sperry, 1968; Gazzaniga, 2005).", ["cérebro dividido", "split brain", "neurociência", "curiosidades"]),

 ("024", "Dor dos outros", "misterio", [
   S("Este médico sente no próprio corpo cada agulha que vê entrar num paciente. Cada tapa que vê na rua. Cada abraço.",
     CINE(close(R["joel"], "neutro", "dor", 0.4, camera="mao", flash=True), grade="sangue")),
   S("Sinestesia de toque espelhado. Os neurônios que simulam o toque dos outros, em você baixinho, nele estão no volume máximo.", CAB("visual", "O ESPELHO NO MÁXIMO", cor="vermelho")),
   S("Uma em cada sessenta pessoas tem um pouco disso. E a maioria nunca contou a ninguém, porque achava que era normal.", CINE(lugar("cidade", "dia", 0.5, "grua", multidao={"n": 10, "traje": "comum", "pose": "andando", "rosto": "neutro"}), close(R["joel"], "sorriso", camera="push"), grade="dourado")),
   S("E se você sentisse a dor dos outros? Documentário no canal.", CTA("1 EM 60")),
  ], "Ele Sente a Dor Dos Pacientes no Próprio Corpo #shorts", "Sinestesia de toque espelhado (Blakemore et al., 2005; Banissy & Ward, 2007); Salinas, Mirror Touch (2017).", ["sinestesia", "toque espelhado", "empatia", "caso real"]),
 ("024", "Espelho: teste da topada", "leve", [
   S("Pensa em alguém que você ama batendo o dedinho do pé na quina da mesa.", PERG("Sentiu alguma coisa?", "Encolhi o pé", "Nada")),
   S("Pensa.", {"tipo": "contagem"}),
   S("Se encolheu, é o seu espelho. Os mesmos neurônios que, em algumas pessoas, fazem sentir a dor do outro de verdade.", CAB("visual", "O SEU ESPELHO", cor="ciano")),
   S("O documentário sobre quem sente a dor dos outros está no canal.", CTA("VOCÊ ENCOLHEU O PÉ?")),
  ], "Teste: Você Sente a Dor Dos Outros? #shorts", "Neurônios-espelho (Rizzolatti et al., 1992); empatia e simulação (Keysers, 2011).", ["teste", "empatia", "neurônios-espelho", "psicologia"]),
]

# ---------- temas livres (banco + novos) ----------
TEMAS = [
 ("Treme antes de dormir", "leve", [
   S("Você tá quase dormindo e, do nada, o corpo dá um tranco. Como se tivesse caído.", Q(luz="apagada", pose="deitado", olhos="fechados", efeito="raio", camera="aproxima", entra=0.5)),
   S("Isso tem nome: abalo hípnico. Os músculos relaxam rápido demais e o cérebro entende que você está caindo. E te puxa.", CON("ABALO HÍPNICO", "o cérebro acha que você caiu")),
   S("Piora com café, cansaço e estresse. Setenta por cento das pessoas sentem.", Q(luz="apagada", pose="deitado", olhos="abertos", rotulo="70%", cor_rotulo="amarelo", camera="rosto")),
   S("Comenta se já sentiu. E o que o sono faz com o seu cérebro está no canal.", CTA("JÁ SENTIU?")),
  ], "Por Que Você Treme Quando Tá Quase Dormindo #shorts", "Abalo hípnico (hypnic jerk): ~70% da população; piora com cafeína e privação de sono (AASM).", ["abalo hípnico", "sono", "curiosidades"]),
 ("Sonho esquecido", "misterio", [
   S("Você acorda lembrando do sonho inteirinho. Cinco minutos depois, sumiu. Por quê?", Q(luz="apagada", pose="deitado", olhos="abertos", camera="rosto", entra=0.3)),
   S("Durante o sonho, o hipocampo, que grava memórias, está quase desligado. E falta um químico que fixa lembranças: a noradrenalina.", CAB("hipocampo", "GRAVADOR DESLIGADO", cor="ciano", acao="apagar")),
   S("O sonho não foi gravado. Foi só exibido. Se quer lembrar, anota antes de levantar da cama.", Q(luz="celular", pose="sentado", olhos="abertos", rotulo="ANOTA ANTES", cor_rotulo="ciano", camera="aproxima")),
   S("Mais sobre o que acontece quando você dorme está no canal.", CTA("ANOTA ANTES DE LEVANTAR")),
  ], "Por Que Você Esquece o Sonho em 5 Minutos #shorts", "Baixa noradrenalina e hipocampo menos ativo durante o REM (Hobson, 2009; Eichenlaub et al., 2014).", ["sonho", "memória", "sono", "curiosidades"]),
 ("TV ligada", "tenso", [
   S("Dormir com a TV ligada faz isso com você.", Q(luz="celular", pose="deitado", olhos="fechados", camera="aproxima", entra=0.4)),
   S("Uma noite só com luz no quarto: coração mais acelerado a noite inteira e mais resistência à insulina no dia seguinte. Mesmo de olho fechado.", CON("LUZ NO SONO", "coração ↑ · insulina ↓", "ESTUDO 2022")),
   S("A pálpebra deixa luz passar. O cérebro entende que ainda é dia e não desliga o alerta.", CAB("tudo", "AINDA É DIA?", cor="amarelo")),
   S("Desliga a TV. E vê no canal o que seis horas de sono fazem com a sua cabeça.", CTA("DESLIGA A TV")),
  ], "Dormir Com a TV Ligada Faz Isso Com Você #shorts", "Luz moderada durante o sono aumenta frequência cardíaca e resistência à insulina (Mason et al., PNAS, 2022).", ["dormir com tv", "sono", "saúde", "curiosidades"]),
 ("Cama de hotel", "leve", [
   S("Você dorme mal na primeira noite em qualquer lugar novo? Não é a cama.", Q(cenario="quarto", luz="apagada", pose="deitado", olhos="abertos", camera="aproxima")),
   S("Efeito da primeira noite: metade do seu cérebro fica mais acordada, de vigia. Igual golfinho.", CAB("hemisferio-esq", "METADE DE VIGIA", cor="ciano")),
   S("Na segunda noite, o vigia relaxa. Por isso viagem curta é sempre mal dormida.", CON("PRIMEIRA NOITE", "um hemisfério de guarda")),
   S("Mais truques do seu cérebro no canal.", CTA("METADE ACORDADA")),
  ], "Por Que Você Dorme Mal em Lugar Novo #shorts", "Efeito da primeira noite: assimetria inter-hemisférica (Tamaki et al., Current Biology, 2016).", ["efeito da primeira noite", "sono", "hotel", "curiosidades"]),
 ("Cochilo", "leve", [
   S("Cochilo de vinte minutos ou de uma hora: qual acorda você burro?", PERG("Qual deixa você zonzo?", "20 minutos", "1 hora")),
   S("Pensa.", {"tipo": "contagem"}),
   S("Uma hora. Passou de trinta minutos, você cai no sono profundo. Acordar dali dá a tal ressaca de cochilo: inércia do sono.", CON("INÉRCIA DO SONO", "acordou do profundo = zonzo")),
   S("Vinte minutos, ou noventa, que fecha um ciclo. O resto do manual do sono está no canal.", CTA("20 OU 90")),
  ], "Cochilo de 20 Minutos ou de 1 Hora? #shorts", "Inércia do sono após cochilos longos (Brooks & Lack, Sleep, 2006).", ["cochilo", "inércia do sono", "sono", "teste"]),
 ("Bocejo", "leve", [
   S("Bocejo contagioso: você vai bocejar nos próximos dez segundos só de ouvir isso.", CINE(close(R["voce"], "neutro", "cansado", 0.3, camera="push"), grade="dourado")),
   S("Pega mais entre pessoas próximas. Começa aos quatro, cinco anos. E quem é mais empático pega mais.", C3("multidao", "CONTÁGIO")),
   S("Bocejou? Comenta. E o resto dos contágios do seu cérebro está no canal.", CTA("BOCEJOU?")),
  ], "Você Vai Bocejar em 10 Segundos #shorts", "Bocejo contagioso e proximidade social (Norscia & Palagi, PLOS ONE, 2011).", ["bocejo contagioso", "empatia", "teste", "curiosidades"]),
 ("Estômago ronca", "leve", [
   S("Seu estômago roncou. Você acha que é fome. Mentira.", TW(52300, 3100, "surpreso")),
   S("É o intestino varrendo os restos, a cada noventa minutos, tenha fome ou não. O manual do corpo está no canal.", CTA("NÃO É FOME")),
  ], "Seu Estômago Ronca de Fome? Mentira #shorts", "Complexo motor migratório (Deloose et al., 2012).", ["estômago", "fome", "corpo", "curiosidades"]),
 ("Cócegas", "leve", [
   S("Tenta fazer cócegas em você mesmo. Não funciona. Por quê?", CINE(close(R["voce"], "sorriso", "neutro", 0.4, camera="push"), grade="dourado")),
   S("O cerebelo prevê exatamente onde a sua mão vai tocar e cancela a surpresa. Sem surpresa, sem cócegas.", CAB("tudo", "SEM SURPRESA, SEM CÓCEGAS", cor="ciano")),
   S("Quem consegue fazer cócegas em si mesmo tem algo diferente nessa previsão. Mais sobre isso no canal.", CTA("TENTA")),
  ], "Por Que Você Não Faz Cócegas em Si Mesmo #shorts", "Previsão cerebelar cancela a sensação autoproduzida (Blakemore et al., 1998).", ["cócegas", "cerebelo", "cérebro", "curiosidades"]),
 ("Voz gravada", "leve", [
   S("Sua voz gravada parece estranha? É porque você nunca ouviu a sua voz de verdade.", TW(69800, 5200, "surpreso")),
   S("Você se ouve por dentro, pelo osso, mais grave. Os outros ouvem a gravação. Eles sempre ouviram assim. O canal explica mais.", CTA("É ASSIM QUE TE OUVEM")),
  ], "Por Que Sua Voz Gravada Parece Estranha #shorts", "Condução óssea x aérea (Békésy, 1949).", ["voz gravada", "corpo", "curiosidades"]),
 ("Earworm", "leve", [
   S("Aquela música que gruda na cabeça e não sai. Tem nome: verme de ouvido.", CINE(close(R["voce"], "neutro", "raiva", 0.4, camera="push"), grade="frio")),
   S("É um pedaço de memória que fica girando em loop numa parte do cérebro que repete sons. Noventa por cento das pessoas têm pelo menos uma vez por semana.", CAB("tudo", "LOOP", cor="amarelo")),
   S("Truque testado: mascar chiclete. Ocupa o mesmo circuito e corta o loop. Mais truques no canal.", CTA("MASCA CHICLETE")),
  ], "A Música Que Não Sai da Cabeça #shorts", "Earworms e loop fonológico; chiclete reduz (Beaman & Williams, 2010; Beaman et al., 2015).", ["earworm", "música na cabeça", "cérebro", "curiosidades"]),
 ("Stroop", "leve", [
   S("Teste: diga a cor, não a palavra. Vai.", {"tipo": "sobmedida", "nome": "ilusao/stroop", "props": {}} if False else CON("DIGA A COR", "não a palavra", "TESTE")),
   S("VERMELHO. AZUL. AMARELO. VERDE.", {"tipo": "lista", "itens": ["VERMELHO", "AZUL", "AMARELO", "VERDE"]}),
   S("Travou? Ler é automático. Nomear a cor exige esforço. O seu cérebro lê antes que você mande. Efeito Stroop.", CAB("frontal", "EFEITO STROOP", cor="amarelo")),
   S("Mais testes que enganam o seu cérebro no canal.", CTA("TRAVOU?")),
  ], "Diga a Cor, Não a Palavra (Você Vai Travar) #shorts", "Efeito Stroop (Stroop, 1935).", ["efeito stroop", "teste", "cérebro", "psicologia"]),
 ("Tempo passa rápido", "misterio", [
   S("Por que o ano passa cada vez mais rápido quanto mais velho você fica?", CINE(close(R["oliver"], "neutro", "triste", 0.4, camera="push"), grade="noite")),
   S("Não é o relógio. É a memória. Quando tudo é novo, você grava muita coisa, e o tempo parece longo. Rotina grava pouco. O ano fica curto na lembrança.", CAB("hipocampo", "POUCO GRAVADO = ANO CURTO", cor="ciano")),
   S("Quer um ano longo? Faça coisas novas. O cérebro grava e estica. Mais no canal.", CTA("FAÇA COISAS NOVAS")),
  ], "Por Que o Tempo Passa Mais Rápido Com a Idade #shorts", "Memória e percepção retrospectiva de duração (Draaisma, Why Life Speeds Up, 2004).", ["tempo passa rápido", "memória", "psicologia", "curiosidades"]),
 ("Rolar o feed", "tenso", [
   S("Você não consegue parar de rolar o feed. E não é falta de força de vontade.", Q(cenario="sala", luz="celular", pose="sentado", olhos="abertos", camera="aproxima", entra=0.4)),
   S("É recompensa variável. O cérebro solta mais dopamina para o imprevisível do que para o certo. Cada rolada é uma alavanca de caça-níquel.", CON("RECOMPENSA VARIÁVEL", "o imprevisível vicia mais", "O TRUQUE")),
   S("O aplicativo foi desenhado assim de propósito. Não é você. Mais sobre isso no canal.", CTA("NÃO É VOCÊ")),
  ], "Por Que Você Não Consegue Parar de Rolar o Feed #shorts", "Reforço intermitente e dopamina (Skinner, 1957; Schultz, 1997).", ["rolar o feed", "dopamina", "celular", "psicologia"]),
 ("Demora pra responder", "leve", [
   S("Você lê a mensagem e demora dias pra responder? Não é preguiça.", TW(81000, 6900, "pensativo")),
   S("A mensagem lida vira uma tarefa aberta na cabeça. Quanto mais importante, mais pesa, mais adia. Tem nome: Zeigarnik. Mais no canal.", CTA("NÃO É PREGUIÇA")),
  ], "Por Que Você Demora Pra Responder Mensagem #shorts", "Efeito Zeigarnik (1927) e custo de resposta.", ["responder mensagem", "zeigarnik", "psicologia", "curiosidades"]),
 ("Chora em filme", "leve", [
   S("Você chora em filme, mas segura na vida real. Por quê?", CINE(close(R["voce"], "neutro", "triste", 0.4, camera="push"), grade="noite")),
   S("No filme, a emoção vem sem custo social. Ninguém te julga, ninguém precisa de você. O corpo libera o que segurou a semana inteira.", CON("DISTÂNCIA SEGURA", "emoção sem conta a pagar")),
   S("Lágrima emocional tem até composição diferente da de cebola. Mais no canal.", CTA("QUAL FILME TE FEZ CHORAR?")),
  ], "Por Que Você Chora em Filme e Não na Vida Real #shorts", "Lágrimas emocionais (Frey, 1985); distanciamento e catarse.", ["chorar em filme", "emoção", "psicologia", "curiosidades"]),
 ("Conta os F", "leve", [
   S("Conta quantos F tem nesta frase. Noventa por cento erram.", {"tipo": "titulo", "texto": "FINISHED FILES ARE THE RESULT OF YEARS OF SCIENTIFIC STUDY"}),
   S("Pensa.", {"tipo": "contagem"}),
   S("São seis. A maioria conta três. O cérebro lê 'of' como 'ov' e pula o F. Você não lê letras. Lê sons.", CAB("visual", "VOCÊ LÊ SONS", cor="amarelo")),
   S("Quantos você contou? Comenta. Mais testes no canal.", CTA("QUANTOS VOCÊ CONTOU?")),
  ], "Conta Quantos F Tem Nesta Frase (90% Erram) #shorts", "Teste clássico de leitura fonológica.", ["teste", "quantos f", "cérebro", "psicologia"]),
 ("Número de 1 a 10", "leve", [
   S("Em três segundos: pensa num número de um a dez.", PERG("Pensou?", "Já", "Espera")),
   S("Pensa.", {"tipo": "contagem"}),
   S("Foi sete? A maioria escolhe sete. Depois três. Ninguém escolhe um ou dez, porque parecem 'pouco aleatórios'. O seu acaso tem padrão.", CON("O ACASO TEM PADRÃO", "7 e 3 ganham sempre")),
   S("Foi sete? Comenta. Mais sobre as mentiras do seu cérebro no canal.", CTA("FOI 7?")),
  ], "Pensa num Número de 1 a 10 (Vou Adivinhar) #shorts", "Viés de escolha 'aleatória' (Kubovy & Psotka, 1976).", ["teste", "número de 1 a 10", "psicologia", "curiosidades"]),
 ("Arrepio ao lembrar", "misterio", [
   S("Você já ficou arrepiado lembrando de algo que nem estava acontecendo?", CINE(close(R["voce"], "neutro", "surpresa", 0.4, camera="push"), grade="frio")),
   S("A memória emocional reativa o mesmo circuito do momento original. Para o corpo, está acontecendo de novo.", CAB("tudo", "DE NOVO", cor="vermelho")),
   S("É por isso que uma música velha devolve um cheiro, um lugar, uma pessoa. Mais sobre memória no canal.", CTA("QUAL MÚSICA TE LEVA DE VOLTA?")),
  ], "Por Que Você Se Arrepia Lembrando de Algo #shorts", "Reativação de memória emocional (LeDoux, 1996; Salimpoor et al., 2011).", ["arrepio", "memória", "emoção", "curiosidades"]),
 ("Esquece o nome", "leve", [
   S("A pessoa fala o nome, você responde 'prazer', e dois segundos depois já esqueceu. Por quê?", TW(103000, 9400, "surpreso")),
   S("Você não ouviu. Estava ocupado pensando no que ia dizer. Nome só entra se você repete. Mais truques de memória no canal.", CTA("REPETE O NOME")),
  ], "Por Que Você Esquece o Nome na Hora #shorts", "Atenção dividida na codificação (Craik et al., 1996).", ["esquecer nome", "memória", "atenção", "curiosidades"]),
 ("Déjà vu", "misterio", [
   S("Déjà vu: a sensação de que você já viveu exatamente isso. O que é?", CINE(close(R["voce"], "neutro", "surpresa", 0.4, camera="push", flash=True), grade="frio")),
   S("A explicação mais aceita: um pequeno atraso. Uma parte do cérebro grava a cena um instante antes da outra perceber. Quando percebe, já parece lembrança.", CAB("hipocampo", "GRAVOU ANTES DE VER", cor="ciano")),
   S("Acontece mais quando você está cansado. E em quem tem entre quinze e vinte e cinco anos. Mais no canal.", CTA("JÁ SENTIU?")),
  ], "O Que É o Déjà Vu, de Verdade #shorts", "Hipóteses de déjà vu (Brown, 2003; Cleary, 2008).", ["déjà vu", "memória", "cérebro", "curiosidades"]),
 ("Rir sozinho", "leve", [
   S("Você ri sozinho lembrando de algo? Isso diz uma coisa boa sobre você.", CINE(close(R["voce"], "sorriso", 0.4, camera="push"), grade="dourado")),
   S("O riso é social: você ri trinta vezes mais com gente por perto. Rir sozinho significa que a sua cabeça simula a pessoa. Ela está ali.", C3("multidao", "30X MAIS")),
   S("Mais sobre a cabeça social no canal.", CTA("RIU SOZINHO HOJE?")),
  ], "Por Que Você Ri Sozinho Lembrando de Algo #shorts", "Riso como comportamento social (Provine, Laughter, 2000).", ["rir sozinho", "riso", "psicologia", "curiosidades"]),
 ("Mão dormente", "leve", [
   S("Dormiu em cima do braço e acordou com a mão morta? Isso não é falta de sangue.", Q(luz="apagada", pose="deitado", olhos="abertos", efeito="alerta", camera="rosto")),
   S("É o nervo comprimido. Ele para de mandar sinal, e o cérebro preenche o silêncio com formigamento. Quando solta, volta tudo de uma vez.", CAB("tudo", "SINAL CORTADO", cor="amarelo")),
   S("Mais sobre as mentiras do corpo no canal.", CTA("MÃO MORTA")),
  ], "Por Que a Mão 'Morre' Quando Você Dorme em Cima #shorts", "Parestesia por compressão nervosa.", ["mão dormente", "corpo", "curiosidades"]),
 ("Esquece na porta", "leve", [
   S("Você entra no quarto e esquece o que ia pegar. Isso tem nome e tem culpado: a porta.", Q(cenario="sala", luz="acesa", pose="em-pe", olhos="abertos", camera="aproxima")),
   S("Passar por uma porta avisa o cérebro: capítulo encerrado. Ele arquiva o que você estava pensando. Efeito da porta.", CON("EFEITO DA PORTA", "a passagem fecha o capítulo")),
   S("Truque: fala em voz alta o que vai buscar. Mais no canal.", CTA("FALA EM VOZ ALTA")),
  ], "Por Que Você Esquece o Que Ia Pegar #shorts", "Efeito da porta / fronteira de evento (Radvansky et al., 2011).", ["efeito da porta", "memória", "curiosidades"]),
 ("Olhar o relógio às 3h", "tenso", [
   S("Acordou de madrugada? A pior coisa que você pode fazer é olhar as horas.", Q(luz="celular", pose="deitado", olhos="abertos", camera="rosto", entra=0.3)),
   S("Olhar aciona a conta: faltam tantas horas. A conta aciona o alerta. O alerta derruba o sono. Ciclo.", CON("A CONTA DESPERTA", "relógio → conta → alerta")),
   S("Vira o relógio pra parede. Mais sobre o sono no canal.", CTA("VIRA O RELÓGIO")),
  ], "Acordou de Madrugada? Não Olhe as Horas #shorts", "Vigilância e monitoramento do relógio na insônia (Tang et al., 2007).", ["madrugada", "insônia", "sono", "curiosidades"]),
 ("Lembrança falsa", "misterio", [
   S("Pelo menos uma lembrança da sua infância nunca aconteceu. E você jura que sim.", TW(144000, 18700, "surpreso")),
   S("Memória não é gravação. É reconstrução. Cada vez que lembra, você reescreve. Pesquisadores já plantaram lembranças inteiras em adultos. Mais no canal.", CTA("NUNCA ACONTECEU")),
  ], "Uma Lembrança Sua Nunca Aconteceu #shorts", "Memórias falsas implantadas (Loftus & Pickrell, 1995).", ["memória falsa", "loftus", "memória", "psicologia"]),
 ("Perfume de alguém", "leve", [
   S("Sentiu um cheiro e, de repente, estava em outro ano, com outra pessoa. Por que cheiro faz isso?", CINE(close(R["voce"], "neutro", "triste", 0.5, camera="push"), grade="dourado")),
   S("O olfato é o único sentido com linha direta para a emoção e a memória. Sem passar pela central. Por isso chega inteiro, sem aviso.", CAB("hipocampo", "LINHA DIRETA", cor="ciano")),
   S("Qual cheiro te leva de volta? Comenta. Mais no canal.", CTA("QUAL CHEIRO?")),
  ], "Por Que um Cheiro Te Leva de Volta no Tempo #shorts", "Via olfativa direta para amígdala e hipocampo (Herz, 2004).", ["cheiro", "memória", "olfato", "curiosidades"]),
 ("Mão no fogo", "leve", [
   S("Você puxa a mão do fogo antes de sentir a dor. Como?", CINE(close(R["voce"], "neutro", "dor", 0.5, camera="push", flash=True), grade="sangue")),
   S("O sinal nem sobe ao cérebro. A medula decide sozinha e manda puxar. A dor chega depois, só para você aprender.", CAB("tudo", "A MEDULA DECIDE", cor="vermelho")),
   S("Quem nasce sem esse alarme está no documentário do canal.", CTA("ANTES DE DOER")),
  ], "Você Puxa a Mão Antes de Sentir Dor #shorts", "Arco reflexo medular.", ["reflexo", "dor", "corpo", "curiosidades"]),
 ("Multidão olha pra cima", "leve", [
   S("Se uma pessoa para na rua e olha pra cima, quase ninguém liga. Se forem cinco, oitenta por cento param também.", CINE(lugar("cidade", "dia", 0.5, "grua", multidao={"n": 10, "traje": "comum", "pose": "andando", "rosto": "neutro"}), close(R["voce"], "neutro", "surpresa", 0.5, camera="push"), grade="dourado")),
   S("Prova social. O seu cérebro usa os outros como atalho para saber o que é importante.", C3("multidao", "PROVA SOCIAL")),
   S("O experimento foi feito em Nova York. Mais sobre o efeito manada no canal.", CTA("OLHA PRA CIMA")),
  ], "O Experimento da Multidão Olhando Pra Cima #shorts", "Milgram, Bickman & Berkowitz (1969).", ["prova social", "efeito manada", "experimento", "psicologia"]),
 ("Ansiedade de domingo", "leve", [
   S("Domingo à noite bate aquela angústia? Tem nome.", Q(cenario="sala", luz="acesa", pose="sentado", olhos="abertos", camera="aproxima")),
   S("Ansiedade antecipatória. O cérebro ensaia a semana e gasta a energia dela antes de começar.", CON("ANSIEDADE ANTECIPATÓRIA", "a semana começa na cabeça no domingo")),
   S("Truque: deixa a segunda-feira planejada no sábado. O cérebro para de ensaiar. Mais no canal.", CTA("DOMINGO À NOITE")),
  ], "Por Que Domingo à Noite Dá Angústia #shorts", "Ansiedade antecipatória e ruminação (Nolen-Hoeksema, 2000).", ["domingo à noite", "ansiedade", "psicologia", "curiosidades"]),
 ("Fala interna", "leve", [
   S("Você ensaia conversas no chuveiro? Isso é normal. E é útil.", Q(cenario="quarto", luz="acesa", pose="em-pe", olhos="abertos", camera="aproxima")),
   S("Simular a conversa ativa as mesmas áreas de uma conversa real. É treino. E ajuda a regular a emoção antes da hora.", CAB("frontal", "TREINO", cor="ciano")),
   S("Só vira problema quando a conversa imaginada nunca acontece de verdade. Mais no canal.", CTA("ENSAIOU HOJE?")),
  ], "Por Que Você Ensaia Conversa no Chuveiro #shorts", "Fala interna e simulação social (Alderson-Day & Fernyhough, 2015).", ["fala interna", "conversa imaginária", "psicologia", "curiosidades"]),
 ("Piscar", "leve", [
   S("Você pisca quinze vezes por minuto. E não percebe que o mundo some.", TW(57600, 4100, "surpreso")),
   S("O cérebro apaga o escuro da piscada e emenda as imagens. Você vive meia hora por dia no escuro sem saber. Mais no canal.", CTA("MEIA HORA NO ESCURO")),
  ], "Você Passa Meia Hora Por Dia no Escuro #shorts", "Supressão visual durante a piscada (Volkmann, 1980).", ["piscar", "visão", "cérebro", "curiosidades"]),
 ("Nariz na visão", "leve", [
   S("Você está vendo o seu nariz agora. E não vê. Como?", CINE(close(R["voce"], "neutro", "surpresa", 0.4, camera="push", enquadra="extremo"), grade="frio")),
   S("O cérebro apaga o que não muda nunca. Nariz, óculos, o ponto cego de cada olho. Você vê um mundo editado.", CAB("visual", "EDITADO", cor="amarelo")),
   S("Agora você vai ver o nariz o dia todo. De nada. Mais no canal.", CTA("DE NADA")),
  ], "Você Está Vendo o Seu Nariz Agora #shorts", "Supressão de estímulo constante e preenchimento perceptivo.", ["nariz", "visão", "cérebro", "curiosidades"]),
 ("Vergonha alheia", "leve", [
   S("Alguém passa vergonha e você sente na pele, como se fosse você. Por quê?", CINE(close(R["voce"], "neutro", "medo", 0.4, camera="push"), grade="noite")),
   S("As mesmas áreas de dor social acendem. O seu cérebro simula o constrangimento. É o espelho da empatia funcionando.", CAB("frontal", "DOR SOCIAL", cor="vermelho")),
   S("Quem sente isso ao extremo está no documentário do canal.", CTA("VERGONHA ALHEIA")),
  ], "Por Que Você Sente Vergonha Alheia #shorts", "Empatia e constrangimento vicário (Krach et al., PLOS ONE, 2011).", ["vergonha alheia", "empatia", "psicologia", "curiosidades"]),
 ("Celular no bolso", "leve", [
   S("Sentiu o celular vibrar no bolso. Pegou. Nada. Isso acontece com nove em cada dez pessoas.", Q(cenario="rua", luz="apagada", pose="em-pe", olhos="abertos", efeito="raio", camera="aproxima")),
   S("Vibração fantasma. O cérebro aprendeu que qualquer roçar na perna pode ser mensagem. E passou a avisar antes de ter certeza.", CON("VIBRAÇÃO FANTASMA", "o cérebro avisa antes de ter certeza")),
   S("Quanto mais você espera mensagem, mais acontece. Mais sobre o celular e a sua cabeça no canal.", CTA("SENTIU HOJE?")),
  ], "O Celular Vibrou no Bolso. Não Vibrou. #shorts", "Vibração fantasma (Drouin et al., 2012).", ["vibração fantasma", "celular", "cérebro", "curiosidades"]),
 ("Holofote em cena", "leve", [
   S("Você entrou na sala com mancha na camisa e jurou que todo mundo viu. Numa pesquisa, menos da metade percebeu.", CINE(lugar("universidade", "dia", 0.4, "push", multidao={"n": 8, "traje": "estudante", "pose": "sentado", "rosto": "neutro"}), close(R["voce"], "medo", "surpresa", 0.5, camera="push"), grade="dourado")),
   S("Efeito holofote. Você é o centro do seu mundo, então acha que é do mundo dos outros. Não é. Todo mundo está ocupado com a própria mancha.", CAB("frontal", "EFEITO HOLOFOTE", cor="amarelo")),
   S("Mais sobre as mentiras do seu cérebro no canal.", CTA("NINGUÉM VIU")),
  ], "Ninguém Reparou na Sua Camisa (Efeito Holofote) #shorts", "Efeito holofote (Gilovich et al., 2000).", ["efeito holofote", "ansiedade social", "psicologia", "curiosidades"]),
 ("Música triste", "leve", [
   S("Por que você gosta de música triste quando está triste? Não é para piorar.", CINE(close(R["voce"], "triste", "neutro", 0.5, camera="push"), grade="noite")),
   S("A música triste libera prolactina, o mesmo hormônio do consolo. O cérebro recebe a tristeza sem a perda. É um abraço químico.", CAB("tudo", "ABRAÇO QUÍMICO", cor="ciano")),
   S("Qual música te consola? Comenta. Mais no canal.", CTA("QUAL MÚSICA?")),
  ], "Por Que Música Triste Faz Bem Quando Você Está Mal #shorts", "Prolactina e música triste (Huron, 2011).", ["música triste", "emoção", "psicologia", "curiosidades"]),
 ("Dedos enrugados", "leve", [
   S("Seus dedos enrugam na água. Não é porque encharcaram.", TW(47900, 2800, "surpreso")),
   S("É o sistema nervoso encolhendo os vasos de propósito, para dar pegada em superfície molhada. Pneu de chuva. Mais no canal.", CTA("PNEU DE CHUVA")),
  ], "Por Que os Dedos Enrugam na Água #shorts", "Vasoconstrição mediada pelo sistema nervoso (Kareklas et al., 2013).", ["dedos enrugados", "corpo", "curiosidades"]),
 ("Dizer o próprio nome", "leve", [
   S("Numa festa barulhenta, você não ouve nada. Aí alguém fala o seu nome do outro lado. Você ouve.", CINE(lugar("cidade", "noite", 0.5, "push", luz=True, multidao={"n": 10, "traje": "comum", "pose": "dancando", "rosto": "riso"}), close(R["voce"], "neutro", "surpresa", 0.5, camera="push", flash=True), grade="dourado")),
   S("Efeito coquetel. O cérebro filtra tudo, mas mantém um vigia para o seu nome. Sempre ligado.", CAB("tudo", "O VIGIA DO NOME", cor="amarelo")),
   S("Mais sobre o que o seu cérebro faz sem te avisar no canal.", CTA("OUVIU SEU NOME?")),
  ], "Por Que Você Ouve Seu Nome no Meio do Barulho #shorts", "Efeito coquetel (Cherry, 1953; Moray, 1959).", ["efeito coquetel", "atenção", "cérebro", "curiosidades"]),
 ("Mentir pra si mesmo", "misterio", [
   S("Você mente pra você mesmo todo dia. E acredita.", CINE(close(R["voce"], "neutro", "serio", 0.4, camera="push"), grade="frio")),
   S("Chama dissonância cognitiva. Quando o que você faz briga com o que você acha, o cérebro muda o que você acha. É mais barato.", CON("DISSONÂNCIA", "mudar a opinião é mais barato que mudar o ato")),
   S("Por isso quem compra caro defende a compra. Mais no canal.", CTA("VOCÊ FAZ ISSO")),
  ], "Você Mente Pra Si Mesmo Todo Dia #shorts", "Dissonância cognitiva (Festinger, 1957).", ["dissonância cognitiva", "psicologia", "curiosidades"]),
 ("Esquece o que ia dizer", "leve", [
   S("Você ia falar algo, alguém interrompeu, e sumiu. Pra onde foi?", TW(66300, 4600, "pensativo")),
   S("Memória de trabalho segura pouca coisa por poucos segundos. Entrou outra, caiu a sua. Volta se você refaz o caminho. Mais no canal.", CTA("REFAZ O CAMINHO")),
  ], "Pra Onde Vai o Que Você Ia Dizer #shorts", "Memória de trabalho e interferência (Baddeley, 2003).", ["memória de trabalho", "esquecer", "curiosidades"]),
 ("Procrastinar", "tenso", [
   S("Procrastinar não é preguiça. É medo com outro nome.", Q(cenario="escritorio", luz="acesa", pose="sentado", olhos="abertos", camera="aproxima")),
   S("O cérebro evita a tarefa porque ela ameaça: falhar, parecer burro, não dar conta. Adiar alivia na hora. E cobra depois.", CAB("frontal", "ALÍVIO AGORA, CONTA DEPOIS", cor="vermelho")),
   S("Truque: começa com dois minutos. O medo não aguenta dois minutos. Mais no canal.", CTA("2 MINUTOS")),
  ], "Procrastinar Não É Preguiça #shorts", "Procrastinação como regulação emocional (Sirois & Pychyl, 2013).", ["procrastinação", "psicologia", "produtividade"]),
 ("Beliscar antes de dormir", "leve", [
   S("Você já ouviu alguém te chamar bem na hora de dormir? E não tinha ninguém?", Q(luz="apagada", pose="deitado", olhos="abertos", efeito="alerta", camera="rosto")),
   S("Alucinação hipnagógica. Na fronteira do sono, o cérebro começa a sonhar antes de você apagar. Vaza som, imagem, toque. É comum. É normal.", CON("HIPNAGÓGICA", "o sonho começa antes de você dormir")),
   S("Mais sobre o que acontece quando você apaga no canal.", CTA("JÁ OUVIU?")),
  ], "Ouviu Alguém Te Chamar na Hora de Dormir? #shorts", "Alucinações hipnagógicas (Ohayon et al., 1996).", ["alucinação hipnagógica", "sono", "curiosidades"]),
 ("Comer sem fome", "leve", [
   S("Você abre a geladeira sem fome. Olha. Fecha. Dez minutos depois, abre de novo.", Q(cenario="sala", luz="acesa", pose="em-pe", olhos="abertos", camera="aproxima")),
   S("Não é fome. É tédio ou ansiedade procurando dopamina. A geladeira é a alavanca mais perto.", CAB("tudo", "DOPAMINA MAIS PERTO", cor="amarelo")),
   S("Pergunta antes de abrir: eu comeria uma maçã agora? Se não, não é fome. Mais no canal.", CTA("COMERIA UMA MAÇÃ?")),
  ], "Por Que Você Abre a Geladeira Sem Fome #shorts", "Comer emocional e por tédio (Macht, 2008).", ["comer sem fome", "geladeira", "psicologia", "curiosidades"]),
 ("Pé balança", "leve", [
   S("Você balança o pé sem perceber? Isso não é ansiedade. Nem sempre.", TW(39800, 2200, "pensativo")),
   S("Muitas vezes é o cérebro buscando estímulo para manter a atenção. Movimento ajuda a pensar. Mais no canal.", CTA("BALANÇA O PÉ?")),
  ], "Por Que Você Balança o Pé Sem Perceber #shorts", "Movimento e regulação da atenção (Farley et al., 2013).", ["balançar o pé", "atenção", "curiosidades"]),
 ("Choro do bebê", "leve", [
   S("Por que o choro de bebê incomoda tanto, mesmo quando não é o seu?", CINE(close(R["voce"], "neutro", "raiva", 0.4, camera="push"), grade="frio")),
   S("A frequência do choro cai exatamente na faixa que o ouvido humano mais percebe. E ativa uma região de alarme em menos de cem milissegundos. Antes de você pensar.", CAB("tudo", "ALARME EM 100 MS", cor="vermelho")),
   S("Foi feito para ser impossível de ignorar. Deu certo. Mais sobre os alarmes do seu cérebro no canal.", CTA("IMPOSSÍVEL IGNORAR")),
  ], "Por Que Choro de Bebê Incomoda Tanto #shorts", "Resposta rápida do cérebro ao choro infantil (Young et al., 2016).", ["choro de bebê", "cérebro", "curiosidades"]),
 ("Lembra onde estava", "misterio", [
   S("Você lembra exatamente onde estava quando soube de uma notícia enorme. E provavelmente lembra errado.", TW(121000, 13900, "surpreso")),
   S("Memória de flash: parece foto, mas muda a cada ano. Pesquisadores compararam relatos do mesmo dia e viram metade mudar. Mais no canal.", CTA("LEMBRA ERRADO")),
  ], "Você Lembra Onde Estava? Lembra Errado. #shorts", "Memórias de flash e distorção (Neisser & Harsch, 1992; Talarico & Rubin, 2003).", ["memória de flash", "memória", "psicologia", "curiosidades"]),
 ("Frio dá gripe?", "leve", [
   S("Sair no frio dá gripe? Sua mãe diz que sim. A ciência diz: mais ou menos.", CINE(close(R["voce"], "neutro", "surpresa", 0.4, camera="push"), grade="frio")),
   S("O vírus não vem do frio. Mas o nariz frio defende pior: as células de defesa trabalham menos abaixo de trinta e três graus.", CAB("tudo", "NARIZ FRIO DEFENDE PIOR", cor="ciano")),
   S("Então a mãe estava meio certa. Mais mitos que são meio verdade no canal.", CTA("SUA MÃE ESTAVA CERTA?")),
  ], "Sair no Frio Dá Gripe? #shorts", "Resposta imune reduzida em temperatura nasal baixa (Foxman et al., PNAS, 2015).", ["frio dá gripe", "mito", "corpo", "curiosidades"]),
 ("Sorriso falso", "leve", [
   S("Dá para saber se um sorriso é falso em meio segundo. Olha os olhos.", CINE(close(R["capgras"], "sorriso", "neutro", 0.5, camera="push", enquadra="extremo"), grade="dourado")),
   S("Sorriso verdadeiro aperta os olhos e faz pé de galinha. O músculo que faz isso quase ninguém controla de propósito.", CON("SORRISO DE DUCHENNE", "o olho não mente")),
   S("A boca mente. O olho não. Mais sobre ler pessoas no canal.", CTA("OLHA OS OLHOS")),
  ], "Como Saber Se um Sorriso É Falso #shorts", "Sorriso de Duchenne (Ekman, Davidson & Friesen, 1990).", ["sorriso falso", "linguagem corporal", "psicologia", "curiosidades"]),
 ("Cair em golpe", "tenso", [
   S("Gente inteligente cai em golpe. Às vezes mais do que gente comum.", CINE(close(R["voce"], "determinado", "medo", 0.5, camera="push"), grade="sangue")),
   S("Golpe não ataca a inteligência. Ataca a pressa e o medo. 'Última chance.' 'Sua conta será bloqueada.' O lóbulo frontal, que pensa, desliga sob pressão.", CAB("frontal", "PRESSA DESLIGA O FREIO", cor="vermelho", acao="apagar")),
   S("Regra: quem apressa, mente. Mais sobre manipulação no canal.", CTA("QUEM APRESSA, MENTE")),
  ], "Por Que Gente Inteligente Cai em Golpe #shorts", "Urgência e tomada de decisão sob estresse (Starcke & Brand, 2012).", ["golpe", "manipulação", "psicologia", "curiosidades"]),
 ("Dormir com barulho", "leve", [
   S("Você dorme melhor com ventilador ligado? Tem explicação.", Q(luz="apagada", pose="deitado", olhos="fechados", camera="aproxima")),
   S("O ruído constante tapa os barulhos que acordariam você: um carro, uma porta. O cérebro para de ficar de guarda.", CON("RUÍDO QUE PROTEGE", "o constante esconde o súbito")),
   S("Mais truques para dormir no canal.", CTA("VENTILADOR LIGADO?")),
  ], "Por Que Você Dorme Melhor Com Ventilador #shorts", "Mascaramento sonoro e sono (Stanchina et al., 2005).", ["ventilador", "ruído branco", "sono", "curiosidades"]),
 ("Primeira impressão", "leve", [
   S("Você decide se confia em alguém em um décimo de segundo. Antes de ouvir uma palavra.", TW(97400, 8100, "surpreso")),
   S("Depois disso, o cérebro só procura provas de que acertou. Por isso a primeira impressão parece sempre certa. Mais no canal.", CTA("1 DÉCIMO DE SEGUNDO")),
  ], "Você Julga Alguém em 0,1 Segundo #shorts", "Julgamentos de rosto em 100 ms (Willis & Todorov, 2006).", ["primeira impressão", "confiança", "psicologia", "curiosidades"]),
 ("Nostalgia de Natal", "leve", [
   S("Por que o Natal da infância parece melhor que qualquer Natal de hoje?", CINE(lugar("casa", "noite", 0.5, "push", luz=True, figuras=[fig("comum", 960, "sentado", "feliz", seed=2501)]), close(R["voce"], "sorriso", "triste", 0.5, camera="push"), grade="dourado")),
   S("A memória guarda emoção, não detalhe. E apaga o chato. Sobra só o brilho. Isso tem nome: viés da nostalgia.", CAB("hipocampo", "SÓ O BRILHO", cor="amarelo")),
   S("Não era melhor. Você era menor. Mais sobre memória no canal.", CTA("VOCÊ ERA MENOR")),
  ], "Por Que o Natal da Infância Parece Melhor #shorts", "Viés de positividade na memória autobiográfica (Walker et al., 2003).", ["natal", "nostalgia", "memória", "curiosidades"]),
 ("Ano novo", "leve", [
   S("Amanhã é primeiro de janeiro. E o seu cérebro vai acreditar que você virou outra pessoa.", CINE(close(R["voce"], "sorriso", "determinado", 0.5, camera="push"), grade="dourado")),
   S("Efeito do recomeço. Datas marcantes criam uma 'nova versão' de você na cabeça. E a nova versão se acha capaz de tudo. Por dez dias.", CON("EFEITO DO RECOMEÇO", "a data cria uma nova versão de você")),
   S("Truque: não espere a data. Qualquer segunda-feira serve. Feliz ano novo. Mais no canal.", CTA("FELIZ ANO NOVO")),
  ], "O Que o Ano Novo Faz Com o Seu Cérebro #shorts", "Efeito do recomeço (Dai, Milkman & Riis, 2014).", ["ano novo", "resolução", "psicologia", "curiosidades"]),
]

# ---------- slots ----------
def slots():
    out = []
    d = dt.date(2026, 12, 6)
    horas = [(8, 0), (13, 0), (19, 30)]
    while d <= dt.date(2026, 12, 31):
        for h, m in horas:
            if d == dt.date(2026, 12, 6) and h != 19: continue
            brt = dt.datetime(d.year, d.month, d.day, h, m)
            out.append(brt + dt.timedelta(hours=3))
        d += dt.timedelta(days=1)
    return out

def main():
    sl = slots()
    # ordem: call-shorts do doc N no dia do doc (13:00) e no dia seguinte (08:00); temas preenchem o resto
    por_slot = {}
    for i, (doc, *_r) in enumerate(CALLS):
        dia = int(DOCS[doc][1])
        if i % 2 == 0: brt = dt.datetime(2026, 12, dia, 13, 0)
        else: brt = dt.datetime(2026, 12, dia + 1, 8, 0) if dia < 31 else dt.datetime(2026, 12, 31, 19, 30)
        utc = brt + dt.timedelta(hours=3)
        if utc in sl: por_slot[utc] = ("call", i)
    nomes = [t[0] for t in TEMAS]
    fixos = {dt.datetime(2026, 12, 31, 22, 30): nomes.index("Ano novo"), dt.datetime(2026, 12, 24, 22, 30): nomes.index("Nostalgia de Natal")}
    for s, i in fixos.items(): por_slot[s] = ("tema", i)
    temas = iter(i for i in range(len(TEMAS)) if i not in fixos.values())
    plano = []
    for s in sl:
        if s in por_slot: plano.append((s, *por_slot[s]))
        else:
            try: plano.append((s, "tema", next(temas)))
            except StopIteration: break
    # ids
    n = 59
    saida = []
    for s, tipo, idx in plano:
        if tipo == "call":
            doc, tit, trilha, cenas, mt, desc, tags = CALLS[idx]
            rel = DOCS[doc][0]
        else:
            tit, trilha, cenas, mt, desc, tags = TEMAS[idx]
            rel = "E Se Uma Barra de Ferro Atravessasse a Sua Cabeça? (Phineas Gage)"
            doc = None
        sid = f"s{n}"; n += 1
        cs = []
        for i, c in enumerate(cenas):
            c = dict(c); c["id"] = i + 1
            if i == 0 and c["animacao"].get("tipo") != "tweet": c.setdefault("pausa", 0.3)
            cs.append(c)
        r = {"id": sid, "titulo": tit, "voz": VOZ, "taxa": "+8%", "formato": "short", "layout": "animado", "trilha_inicio": 0, "trilha": trilha, "cenas": cs}
        json.dump(r, open(f"roteiros/{sid}.json", "w"), ensure_ascii=False, indent=1)
        meta = {"titulo": mt, "descricao": desc + "\n\nVídeo completo: [LINK DO VÍDEO]" + HASH, "tags": tags + ["psicologia", "curiosidades", "shorts", "descifre"], "categoria": "27", "video_relacionado": rel}
        json.dump(meta, open(f"roteiros/{sid}.meta.json", "w"), ensure_ascii=False, indent=1)
        saida.append({"id": sid, "titulo": tit, "slot_utc": s.strftime("%Y-%m-%dT%H:%M:%SZ"), "slot_brt": (s - dt.timedelta(hours=3)).strftime("%d/%m %H:%M"), "doc": doc})
    json.dump(saida, open("maquina/shorts_dez.json", "w"), ensure_ascii=False, indent=1)
    print(len(saida), "shorts", saida[0]["id"], "->", saida[-1]["id"], "| slots", len(sl), "| calls", len(CALLS), "temas", len(TEMAS))
    for x in saida: print(x["id"], x["slot_brt"], x["titulo"], x["doc"] or "")

if __name__ == "__main__":
    main()

"""Ajudantes para escrever os roteiros da série 'E se fosse a sua cabeça?' (documentários longos)."""
import json

def L(lugar, hora="noite", **kw):
    return {"tipo": "sobmedida", "nome": "cenario/lugar", "props": {"lugar": lugar, "hora": hora, **kw}}

def CAB(regiao="frontal", **kw):
    p = {"regiao": regiao, **kw}
    if "objeto" in p: p["fase"] = p["objeto"]
    return {"tipo": "sobmedida", "nome": "cabeca/regiao", "props": p}

def fig(traje, x, pose="parado", rosto="neutro", **kw):
    return {"traje": traje, "x": x, "pose": pose, "rosto": rosto, **kw}

CAP = lambda n, t: {"texto": "", "animacao": {"tipo": "capitulo", "numero": n, "titulo": t}, "capitulo": t}
CONC = lambda nome, frase, rot: {"tipo": "conceito", "nome": nome, "frase": frase, "rotulo": rot}
CIT = lambda t, a: {"tipo": "citacao", "texto": t, "autor": a}
CAR = lambda t: {"tipo": "carimbo", "texto": t}
ILU = lambda n, t=None: {"tipo": "ilustracao", "nome": n, **({"texto": t} if t else {})}
C3 = lambda n, t=None: {"tipo": "cena3d", "nome": n, **({"texto": t} if t else {})}
LIS = lambda *i: {"tipo": "lista", "itens": list(i)}
MAS = lambda t: {"tipo": "mascote", "texto": t}

def salvar(id, titulo, cenas, trilha="misterio", meta=None):
    """cenas: lista de dicts. Use "chave" para nomear uma cena e "previa_de" para reaproveitar o visual dela no gancho."""
    ids = {}
    for i, c in enumerate(cenas):
        c["id"] = i + 1
        if "chave" in c: ids[c["chave"]] = i + 1
    for c in cenas:
        if "previa_de" in c: c["previa"] = ids[c.pop("previa_de")]
        c.pop("chave", None)
        c.setdefault("animacao", {"tipo": "nenhuma"})
    r = {"id": id, "titulo": titulo, "trilha": trilha, "voz": "pt-BR-AntonioNeural", "taxa": "+4%", "ritmo": "cinema", "serie": "E se fosse a sua cabeça?", "cenas": cenas}
    json.dump(r, open(f"roteiros/{id}.json", "w"), ensure_ascii=False, indent=1)
    if meta: json.dump(meta, open(f"roteiros/{id}.meta.json", "w"), ensure_ascii=False, indent=1)
    palavras = sum(len(c.get("texto", "").split()) for c in cenas)
    print(id, len(cenas), "cenas", palavras, "palavras", f"~{palavras/150:.1f} min")

# ---------- cinema (documentário cinematográfico) ----------
def CINE(*planos, grade="noite"):
    return {"tipo": "cinema", "grade": grade, "planos": list(planos)}
def lugar(nome, hora="noite", ate=None, camera="push", **k):
    p = {"tiro": "lugar", "lugar": nome, "hora": hora, "camera": camera, **k}
    if ate is not None: p["ate"] = ate
    return p
def close(rosto, expressao="neutro", para=None, quando=0.5, ate=None, camera="push", enquadra="close", luz="esquerda", **k):
    if isinstance(para, (int, float)):  # close(ROSTO, "expr", 0.5, ...) -> o número é o "ate"
        para, quando, ate = None, 0.5, para
    p = {"tiro": "close", "rosto": rosto, "expressao": expressao, "camera": camera, "enquadra": enquadra, "luz": luz, **k}
    if para: p["para"] = para; p["quando"] = quando
    if ate is not None: p["ate"] = ate
    return p
def medio(figura, nome, hora="noite", ate=None, camera="push", lado="centro", **k):
    p = {"tiro": "medio", "figura": figura, "lugar": nome, "hora": hora, "camera": camera, "lado": lado, **k}
    if ate is not None: p["ate"] = ate
    return p
def detalhe(objeto, ate=None, camera="push", **k):
    p = {"tiro": "detalhe", "objeto": objeto, "camera": camera, **k}
    if ate is not None: p["ate"] = ate
    return p
def texto(t, sub=None, ate=None, **k):
    p = {"tiro": "texto", "texto": t, **k}
    if sub: p["sub"] = sub
    if ate is not None: p["ate"] = ate
    return p
def preto(t=None, ate=None):
    p = {"tiro": "preto"}
    if t: p["texto"] = t
    if ate is not None: p["ate"] = ate
    return p
def sm(nome, ate=None, **props):
    p = {"tiro": "sobmedida", "nome": nome, "props": props}
    if "objeto" in props: p["props"]["fase"] = props["objeto"]
    if ate is not None: p["ate"] = ate
    return p
def c3(nome, t=None, ate=None):
    p = {"tiro": "cena3d", "nome": nome}
    if t: p["texto"] = t
    if ate is not None: p["ate"] = ate
    return p
def marca(tipo, txt, x, y): return {"tipo": tipo, "txt": txt, "x": x, "y": y}

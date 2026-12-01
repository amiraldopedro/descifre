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
    r = {"id": id, "titulo": titulo, "trilha": trilha, "voz": "pt-BR-AntonioNeural", "serie": "E se fosse a sua cabeça?", "cenas": cenas}
    json.dump(r, open(f"roteiros/{id}.json", "w"), ensure_ascii=False, indent=1)
    if meta: json.dump(meta, open(f"roteiros/{id}.meta.json", "w"), ensure_ascii=False, indent=1)
    palavras = sum(len(c.get("texto", "").split()) for c in cenas)
    print(id, len(cenas), "cenas", palavras, "palavras", f"~{palavras/150:.1f} min")

#!/usr/bin/env python3
"""Cria o pedido de render final no PC (P1) para uma entrega da Parte 1, só se os portões passarem (P2).
Uso: python3 ferramentas/pedir_render_pc.py <pasta> [QUALIDADE=pc ...]
Grava render_fila/pendente/<data>_<pasta>.json. Depois: commit + push e espere render_fila/pronto/<id>.json
com ferramentas/vigiar_render.py."""
import json, os, re, subprocess, sys, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from conferir_portoes import conferir

def main():
    if len(sys.argv) < 2: print(__doc__); return 2
    pasta = os.path.relpath(os.path.abspath(sys.argv[1]), RAIZ).replace(os.sep, "/")
    faltas = conferir(os.path.join(RAIZ, pasta), "render_final")
    if faltas:
        print("BLOQUEADO: portões do render final:"); [print("  -", f) for f in faltas]; return 1
    env = {"QUALIDADE": "pc"}
    for a in sys.argv[2:]: k, v = a.split("=", 1); env[k] = v
    cena = f"{pasta}/cena.py"
    out = subprocess.run(["blender", "-b", "-P", os.path.join(RAIZ, cena), "--", "quadros"], capture_output=True, text=True).stdout
    m = re.search(r"FRAMES (\d+)", out)
    if not m: print("a cena não informou FRAMES (modo 'quadros' no cena.py)"); return 1
    agora = datetime.datetime.now(datetime.timezone.utc)
    job_id = agora.strftime("%Y-%m-%d") + "_" + os.path.basename(pasta)
    job = {"tipo": "parte1", "pasta": pasta, "cena": cena, "env": env, "quadros": int(m.group(1)),
           "sessao": "negocio-automacao", "criado": agora.strftime("%Y-%m-%dT%H:%M:%SZ")}
    dst = os.path.join(RAIZ, "render_fila", "pendente", job_id + ".json")
    json.dump(job, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok:", os.path.relpath(dst, RAIZ), job["quadros"], "quadros"); return 0

if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Lista os clipes de GTA dos canais da Kick (API pública de clipes) e escolhe os do próximo longo.
Uso: python3 ferramentas/kick_clipes.py <min_alvo> [canal ...]   (padrão: canais de produto/youtube/cortes/canais.json)
Não repete clipe: guarda os já usados em produto/youtube/cortes/usados.json. Imprime JSON com a seleção."""
import json, os, sys, time, urllib.request
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CD = os.path.join(RAIZ, "produto", "youtube", "cortes")
def get(u):
    for _ in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
        except Exception: time.sleep(3)
    return {}
def clipes(ch, paginas=8):
    cur, out = "", []
    for _ in range(paginas):
        d = get(f"https://kick.com/api/v2/channels/{ch}/clips?sort=view&time=all" + (f"&cursor={cur}" if cur else ""))
        cl = d.get("clips", []); out += cl; cur = d.get("nextCursor") or ""
        if not cur or not cl: break
        time.sleep(1)
    return [c for c in out if "GTA" in ((c.get("category") or {}).get("name", "")) and "VI" in ((c.get("category") or {}).get("name", ""))]
def main():
    alvo = float(sys.argv[1]) * 60 if len(sys.argv) > 1 else 540
    canais = sys.argv[2:] or json.load(open(os.path.join(CD, "canais.json")))["canais"]
    usados = set(json.load(open(os.path.join(CD, "usados.json")))) if os.path.exists(os.path.join(CD, "usados.json")) else set()
    todos = []
    for ch in canais:
        for c in clipes(ch):
            if c["id"] in usados or c["duration"] < 20: continue
            todos.append({"id": c["id"], "canal": ch, "url": c["clip_url"], "dur": round(c["duration"], 1),
                          "views": c["view_count"], "titulo_clipe": c.get("title", ""), "criado": c.get("created_at", "")})
    todos.sort(key=lambda c: -c["views"]); sel, t = [], 0
    for c in todos:
        if t >= alvo: break
        sel.append(c); t += c["dur"]
    print(json.dumps({"total_disponivel_min": round(sum(c["dur"] for c in todos) / 60, 1), "selecionados_min": round(t / 60, 1), "clipes": sel}, ensure_ascii=False, indent=1))
if __name__ == "__main__": main()

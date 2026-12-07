#!/usr/bin/env python3
"""Cortes de lives da Kick para os longos do YouTube (dono 04/12: canais escolhidos sozinhos, em português,
sem +18, de qualquer game; GTA 6 na frente).
  python3 ferramentas/kick_clipes.py descobrir        → acha canais BR jogando agora e soma em produto/youtube/cortes/canais.json
  python3 ferramentas/kick_clipes.py escolher <min>   → escolhe os clipes do próximo longo (sem repetir; imprime JSON)
Regras: só language Portuguese; fora is_mature, "+18" no título e categorias que não são jogo (Just Chatting, IRL,
Slots & Casino, Special Events…). Cena de sexo ou nudez é barrada olhando a folha de contato antes de montar."""
import json, os, sys, time, urllib.request
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CD = os.path.join(RAIZ, "produto", "youtube", "cortes"); CAN = os.path.join(CD, "canais.json"); USA = os.path.join(CD, "usados.json")
MIN_DUR = 60   # dono 07/12: o estoque de 90 s acabou → clipes de 60 s ou mais (era 90 desde 04/12; o máximo da Kick é 180 s)
NAO_JOGO = {"Just Chatting", "IRL", "Slots & Casino", "Special Events", "Pools, Hot Tubs & Bikinis", "Kings League",
            "Music", "Sports", "Talk Shows & Podcasts", "Casino", "Crypto", "Food & Drink", "Travel & Outdoors"}
def get(u):
    for _ in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
        except Exception: time.sleep(3)
    return {}
def cat(o):
    c = o.get("category") or (o.get("categories") or [{}])[0]
    return (c or {}).get("name", "")
def ok_jogo(nome): return nome and nome not in NAO_JOGO
def descobrir():
    base = json.load(open(CAN)) if os.path.exists(CAN) else {"canais": []}
    novos = set()
    urls = [f"https://kick.com/stream/livestreams/pt?page={p}&limit=50&sort=desc" for p in range(1, 9)]
    urls += [f"https://kick.com/stream/livestreams/pt?page={p}&limit=50&subcategory=grand-theft-auto-vi&sort=desc" for p in range(1, 4)]
    for u in urls:
        for s in get(u).get("data", []):
            if s.get("language") != "Portuguese" or s.get("is_mature") or "+18" in s.get("session_title", ""): continue
            if not ok_jogo(cat(s)) or s.get("viewer_count", 0) < 300: continue
            novos.add(s["channel"]["slug"])
        time.sleep(1)
    base["canais"] = sorted(set(base["canais"]) | novos)
    base["atualizado"] = time.strftime("%Y-%m-%d")
    json.dump(base, open(CAN, "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"novos_hoje": sorted(novos), "total": len(base["canais"])}, ensure_ascii=False))
def escolher(minutos):
    canais = json.load(open(CAN))["canais"]; usados = set(json.load(open(USA))) if os.path.exists(USA) else set()
    todos = []
    for ch in canais:
        d = get(f"https://kick.com/api/v2/channels/{ch}/clips?sort=view&time=month")
        for c in d.get("clips", []):
            if c["id"] in usados or c["duration"] < MIN_DUR or c.get("is_mature") or not ok_jogo(cat(c)): continue
            todos.append({"id": c["id"], "canal": ch, "url": c["clip_url"], "dur": round(c["duration"], 1), "views": c["view_count"],
                          "jogo": cat(c), "titulo_clipe": c.get("title", ""), "criado": c.get("created_at", "")})
        time.sleep(0.7)
    todos.sort(key=lambda c: (-("GTA" in c["jogo"] and "VI" in c["jogo"]), -c["views"]))
    sel, t, por_canal = [], 0, {}
    for c in todos:                       # no máximo 3 clipes por canal, para variar
        if t >= minutos * 60: break
        if por_canal.get(c["canal"], 0) >= 3: continue
        sel.append(c); t += c["dur"]; por_canal[c["canal"]] = por_canal.get(c["canal"], 0) + 1
    print(json.dumps({"disponivel_min": round(sum(c["dur"] for c in todos) / 60, 1), "selecionados_min": round(t / 60, 1), "clipes": sel}, ensure_ascii=False, indent=1))
if __name__ == "__main__":
    descobrir() if sys.argv[1] == "descobrir" else escolher(float(sys.argv[2]) if len(sys.argv) > 2 else 12)

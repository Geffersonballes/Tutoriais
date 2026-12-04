#!/usr/bin/env python3
"""Radar viral: busca no YouTube (página pública de resultados) os vídeos da SEMANA com mais views
nos temas do canal e salva radar_viral/AAAA-MM-DD.json + .md. Só lê dados públicos (título, canal,
views, duração, data); não baixa vídeo nenhum.
Uso: python3 ferramentas/radar_viral.py [--min 1000000] [--periodo semana|mes]"""
import json, re, sys, datetime, urllib.request, urllib.parse, os, argparse

TEMAS = {
    "games": ["gta 6", "gta 6 shorts", "games curiosidades", "curiosidades de jogos", "gta 6 explained", "video game facts"],
    # V34 (dono, 04/12): só games; guerra pausada (não apagada). Para voltar, descomente:
    # "guerra": ["guerra explicada", "geopolítica", "irã estados unidos", "ucrânia rússia guerra", "war explained", "geopolitics explained"],
    "tecnologia": ["como funciona", "tecnologia curiosidades", "how it works", "inteligência artificial"],
}
# sp = ordenar por views + data de envio (semana=08 03 / mês=08 04) + tipo vídeo
MIN_TEMA = {"games": 1_000_000, "guerra": 300_000, "tecnologia": 500_000}  # guerra tem menos views
SP = {"semana": "CAMSBAgDEAE%3D", "mes": "CAMSBAgEEAE%3D"}

def views_num(t):
    if not t: return 0
    d = re.sub(r"\D", "", t)
    return int(d) if d else 0

def buscar(q, periodo):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q) + "&sp=" + SP[periodo]
    req = urllib.request.Request(url, headers={"Accept-Language": "pt-BR,pt;q=0.9", "User-Agent": "Mozilla/5.0"})
    h = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", h)
    if not m: return []
    out = []
    def walk(o):
        if isinstance(o, dict):
            v = o.get("videoRenderer")
            if v:
                pub = v.get("publishedTimeText", {}).get("simpleText", "")
                out.append({
                    "id": v.get("videoId"), "titulo": "".join(r["text"] for r in v["title"]["runs"]),
                    "canal": (v.get("ownerText", {}).get("runs") or [{}])[0].get("text", ""),
                    "views": views_num(v.get("viewCountText", {}).get("simpleText")),
                    "duracao": v.get("lengthText", {}).get("simpleText", ""),
                    "publicado": pub, "live": ("Transmitido" in pub or "Streamed" in pub or not v.get("lengthText")),
                    "url": "https://www.youtube.com/watch?v=" + v.get("videoId", ""),
                })
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(json.loads(m.group(1)))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--min", type=int, default=0, help="0 = usar MIN_TEMA"); ap.add_argument("--periodo", default="semana")
    a = ap.parse_args()
    hoje = datetime.date.today().isoformat(); res = {}
    for tema, qs in TEMAS.items():
        vistos = {}
        for q in qs:
            try:
                for v in buscar(q, a.periodo):
                    if v["live"] or v["views"] < (a.min or MIN_TEMA[tema]): continue
                    v["busca"] = q; vistos.setdefault(v["id"], v)
            except Exception as e:
                print("falhou:", q, e, file=sys.stderr)
        res[tema] = sorted(vistos.values(), key=lambda v: -v["views"])[:15]
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "radar_viral")
    os.makedirs(base, exist_ok=True)
    json.dump(res, open(os.path.join(base, hoje + ".json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(base, hoje + ".md"), "w") as f:
        f.write(f"# Radar viral — {hoje} (YouTube, {a.periodo}; mínimo de views por tema: {MIN_TEMA if not a.min else a.min})\n\n".replace(",", "."))
        for tema, vs in res.items():
            f.write(f"## {tema}\n| Views | Título | Canal | Duração | Publicado |\n|---|---|---|---|---|\n")
            for v in vs:
                f.write(f"| {v['views']:,} | [{v['titulo'][:70]}]({v['url']}) | {v['canal']} | {v['duracao']} | {v['publicado']} |\n".replace(",", "."))
            f.write("\n")
    print(json.dumps({t: len(v) for t, v in res.items()}))

if __name__ == "__main__":
    main()

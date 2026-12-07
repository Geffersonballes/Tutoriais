"""Baixa para a pasta de trabalho os cortes que o PC do dono mandou (render_fila/cortes_live/*.json, dono 05/12).
uso: python3 -I baixar_cortes_pc.py <pasta_de_trabalho>   → imprime quantos baixou e há quantas horas chegou o último."""
import glob, json, os, subprocess, sys, time, calendar
W = os.path.abspath(sys.argv[1]); RAW = os.path.join(W, "raw"); os.makedirs(RAW, exist_ok=True)
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
n, ultimo = 0, None
st = os.path.join(RAIZ, "render_fila", "cortes_live", "status_gaules.json")
if os.path.exists(st):
    b = json.load(open(st, encoding="utf-8"))
    idade = (time.time() - calendar.timegm(time.strptime(b["agora"], "%Y-%m-%dT%H:%M:%SZ"))) / 3600
    print(f"batimento do PC há {idade:.1f} h: picos {b['picos']}, PGL descartados {b['pgl']}, enviados {b['enviados']}, erros {b['erros']}, segmentos gravados {b['segmentos']}")
else:
    print("PC sem batimento ainda (vigia do PC sem a versão com batimento, ou parado)")
for j in sorted(glob.glob(os.path.join(RAIZ, "render_fila", "cortes_live", "*.json"))):
    if os.path.basename(j).startswith("status_"): continue
    c = json.load(open(j, encoding="utf-8"))
    t = calendar.timegm(time.strptime(c["criado"], "%Y-%m-%dT%H:%M:%SZ")); ultimo = max(ultimo or 0, t)
    base = os.path.join(RAW, c["nome"])
    if os.path.exists(base + ".mp4") or os.path.exists(base + ".visto"): continue
    if subprocess.run(["curl", "-sS", "--fail", "-o", base + ".mp4", c["url"]]).returncode != 0:
        print("ERRO ao baixar", c["nome"], "(link do Picsart expirou?)"); continue
    json.dump({"score": c["score"], "chat": c["chat"]}, open(base + ".meta.json", "w"), ensure_ascii=False)
    n += 1
print(f"baixados do PC: {n}", f"| último corte do PC há {(time.time()-ultimo)/3600:.1f} h" if ultimo else "| o PC ainda não mandou nenhum corte")

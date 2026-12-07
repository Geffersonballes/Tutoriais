#!/usr/bin/env python3
"""Fecha o status.md de um vídeo depois do agendamento no Metricool (G11, dono 07/12).

Por quê: na semana de 30/11 a 06/12, 28 de 28 status.md de games ficaram com o QC e o agendamento em "[ ]"
depois de agendados, sem hora nem post. Agora o status fecha sozinho.

O que faz no status.md da pasta:
  - marca "[x]" nas linhas "- [ ]" que falam de agendar (o QC é portão antes de agendar: se agendou, passou);
  - troca "NÃO agendado nesta sessão" por "agendado (post <id>)";
  - acrescenta (ou atualiza, se o mesmo post já estiver lá) a seção "## Agendamento (fechar_status.py)" com:
    post, data do post (Cuiabá), quando foi agendado (UTC), marca, redes e flags de IA.

Dois jeitos de usar:
  1) à mão ou pelo publicador/skill:
       python3 ferramentas/fechar_status.py <pasta> <post_id> <data_do_post> [--redes youtube,tiktok,...]
                                            [--flags isAigc,isAiGeneratedContent,...] [--marca 8356514]
     <data_do_post> = AAAA-MM-DDTHH:MM no horário de Cuiabá.
  2) hook PostToolUse do Claude Code (sem argumentos, JSON na entrada padrão), depois de
     createScheduledPost/updateScheduledPost: acha a pasta pelo texto do post (= legenda_post.txt) ou pelo
     título do YouTube citado no status.md, e fecha. Não achou: avisa e deixa passar. Nunca bloqueia (exit 0).
"""
import json, os, re, sys, unicodedata
from datetime import datetime, timezone, timedelta

RAIZ = os.environ.get("FECHAR_STATUS_RAIZ") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # env: testes
PRODUCOES = ("serie-games/producao", "tiktok-geopolitica/producao")
MARCA = "8356514"
SECAO = "## Agendamento (fechar_status.py)"
CUIABA = timezone(timedelta(hours=-4))


def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s or "") if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "", s)


def fechar(pasta, post_id, data_post, redes=(), flags=(), marca=MARCA, agora=None):
    """Atualiza <pasta>/status.md. Devolve o caminho."""
    pasta = pasta if os.path.isabs(pasta) else os.path.join(RAIZ, pasta)
    caminho = os.path.join(pasta, "status.md")
    agora = agora or datetime.now(timezone.utc)
    texto = open(caminho, encoding="utf-8").read() if os.path.exists(caminho) else \
        f"# Status — {os.path.basename(pasta.rstrip('/'))}\n\n(criado por fechar_status.py: não havia status.md)\n"

    linhas = []
    for l in texto.splitlines():
        if re.match(r"\s*- \[ \]", l) and re.search(r"agend", l, re.I):
            l = l.replace("- [ ]", "- [x]", 1)
        l = re.sub(r"N[ÃA]O agendado nesta sess[ãa]o", f"agendado (post {post_id})", l)
        linhas.append(l)
    texto = "\n".join(linhas).rstrip("\n") + "\n"

    entrada = (f"- post {post_id} | data do post {data_post} (Cuiabá) | agendado em "
               f"{agora.astimezone(timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC | marca {marca} | "
               f"redes: {', '.join(redes) or 'sem registro'} | flags de IA: {', '.join(flags) or 'nenhuma'}")
    if SECAO not in texto:
        texto += f"\n{SECAO}\n{entrada}\n"
    else:
        antes, depois = texto.split(SECAO, 1)
        bloco, _, resto = depois.partition("\n## ")
        itens = [l for l in bloco.strip("\n").splitlines() if l.strip()]
        itens = [l for l in itens if not l.startswith(f"- post {post_id} ")] + [entrada]
        texto = antes + SECAO + "\n" + "\n".join(itens) + "\n" + (("\n## " + resto) if resto else "")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(texto)
    return caminho


def achar_pasta(info):
    """Pasta da produção cujo legenda_post.txt (ou título do YouTube no status.md) bate com o post."""
    texto = norm(info.get("text") or "")[:120]
    titulo = norm((info.get("youtubeData") or {}).get("title") or "")
    achadas = []
    for base in PRODUCOES:
        dir_base = os.path.join(RAIZ, base)
        if not os.path.isdir(dir_base):
            continue
        for nome in sorted(os.listdir(dir_base)):
            p = os.path.join(dir_base, nome)
            leg = os.path.join(p, "legenda_post.txt")
            if texto and len(texto) >= 30 and os.path.exists(leg):
                if norm(open(leg, encoding="utf-8").read())[:120] == texto:
                    achadas.append(p); continue
            st = os.path.join(p, "status.md")
            if titulo and len(titulo) >= 15 and os.path.exists(st):
                for m in re.finditer(r'YouTube:\s*"([^"]+)"', open(st, encoding="utf-8").read()):
                    if norm(m.group(1)) == titulo:
                        achadas.append(p); break
    return achadas


def dados_do_post(ti, resp):
    info = ti.get("info")
    if isinstance(info, str):
        try: info = json.loads(info)
        except ValueError: info = {}
    info = info if isinstance(info, dict) else {}
    bruto = resp if isinstance(resp, str) else json.dumps(resp, ensure_ascii=False)
    m = re.search(r'\\?"id\\?"\s*:\s*\\?"?(\d{5,})', bruto or "")
    post_id = m.group(1) if m else str(ti.get("id") or ti.get("postId") or "sem-id")
    pd = info.get("publicationDate") or {}
    data = ((pd.get("dateTime") if isinstance(pd, dict) else None) or str(ti.get("date") or ""))[:16] or "sem registro"
    redes = [str((p or {}).get("network", "")).lower() for p in info.get("providers") or [] if isinstance(p, dict)]
    if info.get("youtubeData") and "youtube" not in redes:
        redes.append("youtube")
    flags = [f"{c}" for b, c in (("tiktokData", "isAigc"), ("youtubeData", "isAiGeneratedContent"),
                                 ("instagramData", "isAiGenerated")) if (info.get(b) or {}).get(c) is True]
    return info, post_id, data, redes, flags


def responder(msg):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}},
                     ensure_ascii=False))


def modo_hook():
    try:
        dados = json.load(sys.stdin)
        ti = dados.get("tool_input") or {}
        if str(ti.get("blogId", "")).strip() != MARCA:
            return 0  # outra marca (projeto 3 etc.): não é da Parte 2
        info, post_id, data, redes, flags = dados_do_post(ti, dados.get("tool_response"))
        pastas = achar_pasta(info)
        if len(pastas) == 1:
            c = fechar(pastas[0], post_id, data, redes, flags)
            responder(f"fechar_status (G11): {os.path.relpath(c, RAIZ)} fechado com o post {post_id} "
                      f"({data}, {', '.join(redes)}). Faça commit junto com o historico.md.")
        elif not pastas:
            responder("fechar_status (G11): não achei a pasta deste post (texto diferente do legenda_post.txt e "
                      "título fora do status.md). Se for vídeo de série, rode: python3 ferramentas/fechar_status.py "
                      f"<pasta> {post_id} {data} --redes {','.join(redes)} --flags {','.join(flags)}")
        else:
            responder("fechar_status (G11): mais de uma pasta bate com o post (" +
                      ", ".join(os.path.relpath(p, RAIZ) for p in pastas) + "); feche à mão com fechar_status.py.")
    except Exception as e:  # nunca trava a sessão
        print(f"aviso (fechar_status): não consegui fechar o status ({e!r})", file=sys.stderr)
    return 0


def main():
    args = sys.argv[1:]
    if not args:
        return modo_hook()
    import argparse
    ap = argparse.ArgumentParser(description="Fecha o status.md depois do agendamento (G11).")
    ap.add_argument("pasta"); ap.add_argument("post_id"); ap.add_argument("data_post")
    ap.add_argument("--redes", default=""); ap.add_argument("--flags", default="")
    ap.add_argument("--marca", default=MARCA)
    a = ap.parse_args(args)
    if not os.path.isdir(a.pasta if os.path.isabs(a.pasta) else os.path.join(RAIZ, a.pasta)):
        print(f"erro: pasta {a.pasta} não existe"); return 1
    c = fechar(a.pasta, a.post_id, a.data_post, [r for r in a.redes.split(",") if r],
               [f for f in a.flags.split(",") if f], a.marca)
    print(f"ok: {os.path.relpath(c, RAIZ)} fechado (post {a.post_id}, {a.data_post})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

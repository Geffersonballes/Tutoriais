#!/usr/bin/env python3
"""Trava do post no Metricool (G2, hook PreToolUse da Parte 2).

Roda antes de createScheduledPost e updateScheduledPost. Lê o JSON do hook na entrada padrão
e as regras em ferramentas/regras_post.json. BLOQUEIA (exit 2, motivo no stderr) quando:
  - o blogId não é a marca da Parte 2 (8356514);
  - falta a declaração de IA de uma rede usada (tiktokData.isAigc, youtubeData.isAiGeneratedContent,
    instagramData.isAiGenerated);
  - há TikTok num post de guerra (YouTube NEWS_POLITICS, texto/hashtags #geopolitica #guerra ou palavras de
    guerra; e, se nada disso disser a série, YouTube EDUCATION, que só a guerra usa no teste T2 da V32);
  - até 06/12, há TikTok num post de games fora das 13:00 e 21:30 (horário de Cuiabá);
  - há post de guerra em qualquer rede (V34, dono 04/12: só games; regra com "rede": "*");
  - (G11, dono 07/12) o título do YouTube (youtubeData.title) passa de 100 caracteres (o YouTube recusa: o longo
    de cortes 01 falhou com 114 em 04/12);
  - (G11) o post tem YouTube (em providers OU só com o bloco youtubeData, como nos Shorts de cortes) sem
    youtubeData.isAiGeneratedContent true, quando a marca exige o rótulo de IA (regras_post.json →
    "ia_obrigatoria": true na marca 8356514 e no projeto 3).
  - (V44, dono 08/12, de 09/12 a 29/12; regras_post.json → "grade_youtube") post com YouTube fora da grade:
    Short (youtubeData.type diferente de "video") fora das 12:00/18:00 ou junto com outra rede (o Short do YouTube é
    post separado, só de YouTube); longo (type "video") fora das 19:00 de quarta e domingo; e qualquer post com
    YouTube cujo texto, título ou 1º comentário tenha "kick.com" (cortes da Kick fora do YouTube).
  - (V45, dono 09/12; regras_post.json → "cortes_lives") post com marca de corte de live (kick.com, twitch.tv,
    "corte da live", linha de crédito dos streamers...): SEMPRE barrado com Instagram ou Facebook; e, de 09/12 a
    29/12 (V44), barrado em qualquer rede.
Projeto 3 (Crônicas da Varinha): blogIds em regras_post.json → projeto3.marcas passam com só 2 conferências:
  declaração de IA das redes usadas e nenhum post de games/guerra da Parte 2 nessas marcas.
Se não der para classificar o post (games ou guerra), deixa passar e avisa no stderr.
Erro inesperado na própria trava: avisa e deixa passar (nunca trava por bug).

Teste à mão:  echo '{"tool_input": {...}}' | python3 ferramentas/conferir_post.py ; echo $?
"""
import json, os, re, sys, unicodedata
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s or "") if unicodedata.category(c) != "Mn").lower()


def fuso(regras):
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(regras.get("fuso", "America/Cuiaba"))
    except Exception:  # Windows sem tzdata: Cuiabá é UTC-4 o ano todo (sem horário de verão desde 2019)
        sinal, hh, mm = re.match(r"([+-])(\d\d):(\d\d)", regras.get("fuso_offset_reserva", "-04:00")).groups()
        d = timedelta(hours=int(hh), minutes=int(mm))
        return timezone(-d if sinal == "-" else d)


def data_do_post(ti, info, tz):
    """datetime do post no fuso de Cuiabá, ou None."""
    pd = info.get("publicationDate") or {}
    bruto = pd.get("dateTime") if isinstance(pd, dict) else None
    if bruto:
        try:
            dt = datetime.fromisoformat(bruto.replace("Z", "+00:00"))
            if dt.tzinfo is None:
                tzp = tz
                nome = pd.get("timezone")
                if nome and nome != "America/Cuiaba":
                    try:
                        from zoneinfo import ZoneInfo
                        tzp = ZoneInfo(nome)
                    except Exception:
                        pass
                dt = dt.replace(tzinfo=tzp)
            return dt.astimezone(tz)
        except ValueError:
            pass
    if ti.get("date"):
        try:
            dt = datetime.fromisoformat(str(ti["date"]).replace("Z", "+00:00"))
            return (dt if dt.tzinfo else dt.replace(tzinfo=tz)).astimezone(tz)
        except ValueError:
            pass
    return None


def classificar(info, regras):
    """'guerra', 'games' ou None (+ explicação)."""
    det = regras["deteccao"]
    yt = info.get("youtubeData") or {}
    cat = str(yt.get("category") or "").upper()
    for serie in ("guerra", "games"):
        if cat and cat in det[serie]["categorias_youtube"]:
            return serie, f"categoria do YouTube {cat}"
    textos = [info.get("text") or "", info.get("firstCommentText") or "", yt.get("title") or "",
              (info.get("tiktokData") or {}).get("title") or "", (info.get("facebookData") or {}).get("title") or ""]
    texto = sem_acento(" ".join(str(t) for t in textos))
    tags = set(re.findall(r"#([\w-]+)", texto))
    achou = {s: sorted(tags & set(det[s]["hashtags"])) for s in ("guerra", "games")}
    if achou["guerra"] and not achou["games"]:
        return "guerra", "hashtags " + " ".join("#" + t for t in achou["guerra"])
    if achou["games"] and not achou["guerra"]:
        return "games", "hashtags " + " ".join("#" + t for t in achou["games"])
    if achou["guerra"] and achou["games"]:
        return None, "hashtags de games e de guerra ao mesmo tempo"
    palavras = {s: [p for p in det[s]["palavras"] if re.search(r"\b" + re.escape(p) + r"\b", texto)]
                for s in ("guerra", "games")}
    if palavras["guerra"] and not palavras["games"]:
        return "guerra", "palavras no texto: " + ", ".join(palavras["guerra"])
    if palavras["games"] and not palavras["guerra"]:
        return "games", "palavras no texto: " + ", ".join(palavras["games"])
    for serie in ("guerra", "games"):  # V32/T2: EDUCATION só decide quando o texto não diz nada
        if cat and cat in det[serie].get("categorias_youtube_reserva", []):
            return serie, f"categoria do YouTube {cat} (reserva: só a {serie} usa)"
    return None, "sem categoria do YouTube, hashtag ou palavra que diga a série"


def redes_do_post(info):
    """Redes do post: providers + blocos de rede presentes (G11: post só de YouTube às vezes vem sem providers)."""
    redes = [str((p or {}).get("network", "")).lower() for p in info.get("providers") or [] if isinstance(p, dict)]
    if isinstance(info.get("youtubeData"), dict) and info["youtubeData"] and "youtube" not in redes:
        redes.append("youtube")
    return redes


def conferir_youtube(info, redes, regras, onde=""):
    """G11: título do YouTube <= limite e rótulo de IA do YouTube. Devolve a lista de bloqueios."""
    bloqueios = []
    if "youtube" not in redes:
        return bloqueios
    yt = info.get("youtubeData") or {}
    limite = int(regras.get("youtube_titulo_max", 100))
    titulo = str(yt.get("title") or "")
    if len(titulo) > limite:
        bloqueios.append(f"{onde}título do YouTube com {len(titulo)} caracteres (máximo {limite}; o YouTube recusa o "
                         f"post, G11). Encurte: \"{titulo[:60]}...\"")
    if regras.get("ia_obrigatoria", True) and yt.get("isAiGeneratedContent") is not True:
        bloqueios.append(f"{onde}post com YouTube sem \"youtubeData\": {{\"isAiGeneratedContent\": true}} (V8/T2, G11: "
                         f"vale também para post só de YouTube, Shorts e longos de cortes).")
    return bloqueios


DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def conferir_grade_youtube(info, redes, dt, regras):
    """V44: grade do YouTube entre grade_youtube.de e .ate. Devolve (bloqueios, avisos)."""
    g = regras.get("grade_youtube") or {}
    if not g or "youtube" not in redes:
        return [], []
    if dt is None:
        return [], ["sem data do post: a grade do YouTube (V44) não foi conferida"]
    dia = dt.date()
    if not (datetime.strptime(g["de"], "%Y-%m-%d").date() <= dia <= datetime.strptime(g["ate"], "%Y-%m-%d").date()):
        return [], []
    bloqueios = []
    yt = info.get("youtubeData") or {}
    hora = dt.strftime("%H:%M")
    quando = dt.strftime("%d/%m %H:%M")
    if str(yt.get("type") or "").lower() == "video":
        dias = g.get("longos_dias", [2, 6])
        if dt.weekday() not in dias or hora not in g.get("longos_horarios", ["19:00"]):
            bloqueios.append(f"longo do YouTube em {DIAS[dt.weekday()]} {quando} (Cuiabá): até {g['ate']} o longo só sai "
                             f"às {' / '.join(g.get('longos_horarios', ['19:00']))} de "
                             f"{' e '.join(DIAS[d] for d in dias)} (V44). Corrija a data ou fale com o dono.")
    else:
        if hora not in g.get("shorts_horarios", ["12:00", "18:00"]):
            bloqueios.append(f"Short do YouTube às {quando} (Cuiabá): até {g['ate']} os Shorts do YouTube só saem às "
                             f"{' e '.join(g.get('shorts_horarios', []))} (V44). Tire o YouTube deste post e agende o "
                             f"Short num post só de YouTube às 12:00 ou 18:00.")
        outras = sorted(set(r for r in redes if r and r != "youtube"))
        if outras:
            bloqueios.append(f"Short do YouTube no mesmo post de {', '.join(outras)} ({quando}): até {g['ate']} o Short "
                             f"do YouTube é um post SÓ de YouTube (V44). Separe em dois posts.")
    textos = " ".join(str(t) for t in (info.get("text"), info.get("firstCommentText"), yt.get("title"),
                                         yt.get("description")) if t).lower()
    for proib in g.get("proibir_texto", []):
        if proib.lower() in textos:
            bloqueios.append(f"post com YouTube com \"{proib}\" no texto ({quando}): nenhum corte da Kick no YouTube "
                             f"até {g['ate']} (V44, nem longo nem Short).")
    return bloqueios, []


def conferir_cortes(info, redes, dt, regras):
    """V45: cortes de lives nunca no Instagram/Facebook; nenhum corte em lugar nenhum durante a V44."""
    c = regras.get("cortes_lives") or {}
    if not c:
        return []
    yt = info.get("youtubeData") or {}
    textos = [info.get("text"), info.get("firstCommentText"), yt.get("title"), yt.get("description"),
              (info.get("tiktokData") or {}).get("title"), (info.get("facebookData") or {}).get("title")]
    texto = sem_acento(" ".join(str(t) for t in textos if t))
    achou = [m for m in c.get("marcadores", []) if sem_acento(m) in texto]
    if not achou:
        return []
    bloqueios = []
    quando = dt.strftime("%d/%m %H:%M") if dt else "sem data"
    meta = sorted(set(redes) & set(c.get("redes_proibidas", [])))
    if meta:
        bloqueios.append(f"corte de live (\"{achou[0]}\") com {', '.join(meta)} ({quando}): cortes de lives NUNCA vão ao "
                         f"Instagram nem ao Facebook (V45, dono 09/12, permanente). Tire essas redes do post.")
    de, ate = c.get("nenhum_de"), c.get("nenhum_ate")
    if de and ate:
        dia = dt.date() if dt else None
        if dia is None or datetime.strptime(de, "%Y-%m-%d").date() <= dia <= datetime.strptime(ate, "%Y-%m-%d").date():
            bloqueios.append(f"corte de live (\"{achou[0]}\") em {quando}: até {ate} nenhum corte sai em rede nenhuma "
                             f"(V44/V45). Depois disso, só se o dono religar: teste de 7 dias só no TikTok.")
    return bloqueios


def vale(regra, dt):
    ate = regra.get("ate")
    if not ate:
        return True
    if dt is None:
        return True  # sem data do post: na dúvida, a regra vale
    return dt.date() <= datetime.strptime(ate, "%Y-%m-%d").date()


def conferir(ti, regras):
    """Devolve (lista de bloqueios, lista de avisos)."""
    bloqueios, avisos = [], []
    blog = str(ti.get("blogId", "")).strip()
    info = ti.get("info")
    if isinstance(info, str):
        try:
            info = json.loads(info)
        except ValueError:
            avisos.append("o campo info não é JSON válido; não deu para conferir redes nem flags de IA")
            info = {}
    info = info if isinstance(info, dict) else {}

    if blog in regras.get("marcas_liberadas_sem_conferencia", []):
        return [], [f"marca {blog} liberada em regras_post.json; nada conferido"]

    # Projeto 3 (Crônicas da Varinha): marcas próprias, liberadas SÓ para os posts desse projeto.
    # Nunca valem as marcas da Parte 2 nem as marcas proibidas, mesmo se alguém as puser na lista.
    p3 = regras.get("projeto3") or {}
    proibidas = {str(regras["marca"])} | {str(m) for m in regras.get("marcas_conhecidas", {})}
    if blog and blog in {str(m) for m in p3.get("marcas", [])} and blog not in proibidas:
        redes = redes_do_post(info)
        bloqueios += conferir_youtube(info, redes, {**regras, "ia_obrigatoria": p3.get("ia_obrigatoria", True)},
                                      "projeto 3: ")
        for rede, (bloco, campo) in regras["declaracao_ia"].items():
            if rede == "youtube":
                continue  # já conferido acima
            if rede in redes and (info.get(bloco) or {}).get(campo) is not True:
                bloqueios.append(f"projeto 3: falta a declaração de IA do {rede}: \"{bloco}\": {{\"{campo}\": true}} "
                                 f"(selo de IA sempre).")
        serie, porque = classificar(info, regras)
        if serie is not None:
            bloqueios.append(f"post de {serie} da Parte 2 ({porque}) na marca {blog} do projeto 3: a marca é só do "
                             f"Crônicas da Varinha. Use a marca da Parte 2 ou tire as hashtags/categoria de {serie}.")
        return bloqueios, avisos
    if blog != regras["marca"]:
        nome = regras.get("marcas_conhecidas", {}).get(blog, "marca fora da regra")
        bloqueios.append(f"blogId {blog or '(vazio)'} = {nome}. A Parte 2 publica SÓ na marca geffersonballes1, "
                         f"blogId {regras['marca']} (V1). Troque o blogId para \"{regras['marca']}\".")
        return bloqueios, avisos  # o resto é regra da marca 8356514

    redes = redes_do_post(info)
    bloqueios += conferir_youtube(info, redes, regras)
    for rede, (bloco, campo) in regras["declaracao_ia"].items():
        if rede == "youtube":
            continue  # G11: conferido em conferir_youtube (também sem providers)
        if rede in redes and (info.get(bloco) or {}).get(campo) is not True:
            bloqueios.append(f"falta a declaração de IA do {rede}: \"{bloco}\": {{\"{campo}\": true}} (V8).")

    tz = fuso(regras)
    dt = data_do_post(ti, info, tz)
    b, a = conferir_grade_youtube(info, redes, dt, regras)
    bloqueios += b
    avisos += a
    bloqueios += conferir_cortes(info, redes, dt, regras)
    serie, porque = classificar(info, regras)
    if serie is None:
        if "tiktok" in redes:
            avisos.append(f"não deu para saber se o post é de games ou de guerra ({porque}); as regras de TikTok "
                          f"por série NÃO foram conferidas. Ponha a categoria do YouTube (GAMING/NEWS_POLITICS) "
                          f"ou as hashtags da série.")
        return bloqueios, avisos

    for r in regras["regras"]:
        todas = r.get("rede") == "*"  # "*" = qualquer rede (a série inteira está fora)
        if r.get("serie") != serie or (not todas and r.get("rede") not in redes) or not vale(r, dt):
            continue
        if r.get("proibir"):
            onde = "em qualquer rede" if todas else f"com {r['rede']}"
            bloqueios.append(f"post de {serie} ({porque}) {onde}: proibido ({r['origem']}). "
                             f"Corrija: {r['corrigir']}.")
        elif r.get("horarios"):
            if dt is None:
                avisos.append(f"sem data do post: a regra {r['id']} não foi conferida")
            elif dt.strftime("%H:%M") not in r["horarios"]:
                bloqueios.append(f"post de {serie} ({porque}) com {r['rede']} às {dt.strftime('%d/%m %H:%M')} "
                                 f"(Cuiabá): até {r['ate']} o {r['rede']} dos games só aceita "
                                 f"{' e '.join(r['horarios'])} ({r['origem']}). Corrija: {r['corrigir']}.")
    return bloqueios, avisos


def main():
    try:
        dados = json.load(sys.stdin)
        with open(os.path.join(AQUI, "regras_post.json"), encoding="utf-8") as f:
            regras = json.load(f)
        bloqueios, avisos = conferir(dados.get("tool_input") or {}, regras)
    except Exception as e:  # bug ou JSON estranho: não trava a sessão
        print(f"aviso (conferir_post): a trava não conseguiu conferir o post ({e!r}); deixei passar.", file=sys.stderr)
        return 0
    for a in avisos:
        print("aviso (conferir_post): " + a, file=sys.stderr)
    if bloqueios:
        print("BLOQUEADO pela trava do post (ferramentas/conferir_post.py, regras em ferramentas/regras_post.json):",
              file=sys.stderr)
        for b in bloqueios:
            print(" - " + b, file=sys.stderr)
        print("Corrija o post e chame de novo. Se a regra mudou, o gestor-de-processos atualiza "
              "ferramentas/regras_post.json (e docs/processos.md + mural).", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

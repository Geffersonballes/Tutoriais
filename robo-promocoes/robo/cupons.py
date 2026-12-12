"""Cupons de desconto das redes de afiliados, pelas APIs oficiais (sem raspar site).

- Awin: POST /publisher/{id}/promotions (type=voucher, membership=joined, BR). Só lojas LIBERADAS pelo dono (regra 41).
- Lomadee: GET /affiliate/campaigns (cupons GenericCoupon vigentes). Só marcas que o dono pôs em CUPOM_LOMADEE_MARCAS.
Cada cupom é postado uma vez (id cupom:<rede>:<id>), só com código real e, se houver, a validade real da loja.
"""
import re
import time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import requests

from . import config

# Texto da loja com urgência ou escassez (regra 8 do guia da marca): o cupom não entra.
_URGENCIA = re.compile(r"corre|corra|últimas unidades|ultimas unidades|só hoje|so hoje|acaba em|não dura|nao dura|"
                       r"some rápido|pode acabar|esgota|tempo limitado|últimos dias|ultimos dias|enquanto durar|amig[ao]s?\b", re.I)


# Recado da rede para o afiliado, não para o cliente ("cupom perfeito para você divulgar"): o cupom não entra.
_INTERNO = re.compile(r"divulg|afiliad|publisher|parceir", re.I)


def _data(txt) -> datetime | None:
    if not txt:
        return None
    """Data das APIs (UTC) no fuso do grupo, sem fuso: nunca mostra validade maior que a real."""
    try:
        d = datetime.fromisoformat(str(txt).replace("Z", "")[:19]).replace(tzinfo=timezone.utc)
    except ValueError:
        return None
    return d.astimezone(ZoneInfo(config.FUSO)).replace(tzinfo=None)


def _limpo(t) -> str:
    return " ".join(re.sub(r"<[^>]+>", " ", str(t or "")).split())


def _cupom(rede, id_, loja, titulo, codigo, link, fim) -> dict | None:
    titulo, codigo = _limpo(titulo)[:160], _limpo(codigo)[:40]
    if not (codigo and link and loja) or _URGENCIA.search(titulo) or _INTERNO.search(titulo):
        return None
    if fim and fim < datetime.now():
        return None
    return {"id": f"cupom:{rede}:{id_}", "loja": loja.replace(" BR", "").strip(), "nome": f"Cupom {loja}: {titulo}"[:200],
            "titulo": titulo, "codigo": codigo, "link": link, "fim": fim, "preco": 0}


AWIN_VISTOS: dict[str, int] = {}  # loja -> cupons com código que a API devolveu (para o ./robo.sh cupons)
AWIN_FORA: dict[str, dict[str, int]] = {}  # loja liberada -> motivo -> cupons que não foram para o grupo


def _motivo_fora(p: dict) -> str:
    v = p.get("voucher") or {}
    if not v.get("code"):
        return "sem código"
    if not _link_awin(p):
        return "sem link de afiliado"
    if _URGENCIA.search(_limpo(p.get("title") or p.get("description"))):
        return "texto com urgência"
    fim = _data(p.get("endDate"))
    if fim and fim < datetime.now():
        return "vencido"
    return "outro"


def _link_awin(p: dict) -> str:
    """Link de afiliado do cupom: o da API ou, se vier vazio, o link oficial da Awin (cread.php) com o seu ID."""
    if p.get("urlTracking"):
        return p["urlTracking"]
    mid, url = (p.get("advertiser") or {}).get("id"), p.get("url") or ""
    if not (mid and url.startswith("http")):
        return ""
    from urllib.parse import quote
    return f"https://www.awin1.com/cread.php?awinmid={mid}&awinaffid={config.AWIN_PUBLISHER_ID}&ued={quote(url, safe='')}"


def awin() -> list[dict]:
    if not (config.AWIN_API_TOKEN and config.AWIN_PUBLISHER_ID):
        return []
    from . import awin as aw
    saida, pagina = [], 1
    while pagina <= 10:
        r = requests.post(f"https://api.awin.com/publisher/{config.AWIN_PUBLISHER_ID}/promotions", timeout=40,
                          headers={"Authorization": f"Bearer {config.AWIN_API_TOKEN}"},
                          json={"filters": {"membership": "joined", "regionCodes": ["BR"], "status": "active",
                                            "type": "voucher"},
                                "pagination": {"page": pagina, "pageSize": 200}})
        r.raise_for_status()
        j = r.json()
        itens = j if isinstance(j, list) else (j.get("data") or j.get("promotions") or [])
        for p in itens:
            loja = ((p.get("advertiser") or {}).get("name") or "").strip()
            if (p.get("voucher") or {}).get("code"):
                AWIN_VISTOS[loja] = AWIN_VISTOS.get(loja, 0) + 1
            if aw.situacao(loja) != "liberada":
                continue
            c = _cupom("awin", p.get("promotionId"), loja, p.get("title") or p.get("description"),
                       (p.get("voucher") or {}).get("code"), _link_awin(p), _data(p.get("endDate")))
            if c:
                saida.append(c)
            else:  # motivo vai para o diagnóstico do ./robo.sh cupons
                m = AWIN_FORA.setdefault(loja, {})
                m[_motivo_fora(p)] = m.get(_motivo_fora(p), 0) + 1
        if len(itens) < 200:
            break
        pagina += 1
    return saida


def lomadee() -> list[dict]:
    if not (config.LOMADEE_API_KEY and config.CUPOM_LOMADEE_MARCAS):
        return []
    from . import lomadee as lm
    quero = [x.strip().lower() for x in config.CUPOM_LOMADEE_MARCAS.split(",") if x.strip()]
    marcas = {m["id"]: m["nome"] for m in lm.todas_marcas() if any(q in m["nome"].lower() for q in quero)}
    if not marcas:
        return []
    saida, pagina = [], 1
    while pagina <= 30:  # só as marcas escolhidas: menos páginas, menos chance de a API demorar
        j = lm._get("/affiliate/campaigns", {"types": "GenericCoupon", "status": "onTime", "page": pagina, "limit": 20,
                                             "organizationIds": ",".join(marcas)})
        itens = j.get("data") or []
        for c in itens if isinstance(itens, list) else []:
            loja = marcas.get(c.get("organizationId", ""), "")
            if not loja or not any(q in loja.lower() for q in quero):
                continue
            alvo = config.LOMADEE_CANAL.lower()
            canal = next((x for x in c.get("channels") or [] if alvo in (x.get("name") or "").lower()), {})
            link = (canal.get("shortUrls") or [""])[0]  # só o link do canal do WhatsApp (comissão certa)
            cp = _cupom("lomadee", c.get("id"), loja, c.get("name") or c.get("description"), c.get("code"), link,
                        _data((c.get("period") or {}).get("endAt")))
            if cp:
                saida.append(cp)
        if pagina >= int((j.get("meta") or {}).get("totalPages") or 1):
            break
        pagina += 1
        time.sleep(1.1)
    return saida


def todos() -> list[dict]:
    saida = []
    for nome, f in (("awin", awin), ("lomadee", lomadee)):
        try:
            saida += f()
        except Exception as e:  # noqa: BLE001  rede fora do ar não para o robô
            print(f"[cupons] {nome}: problema ({type(e).__name__}: {str(e)[:80]})")
    return saida


def validade(fim: datetime) -> str:
    """dd/mm no ano corrente; dd/mm/aaaa quando vence em outro ano (para ninguém achar que já venceu)."""
    return f"{fim:%d/%m}" if fim.year == datetime.now().year else f"{fim:%d/%m/%Y}"


def mensagem(c: dict) -> str:
    linhas = [f"🎟️ *CUPOM {c['loja'].upper()}*", "", c["titulo"], "", f"🔑 Código: *{c['codigo']}*"]
    if c.get("fim") and (c["fim"] - datetime.now()).days <= 60:  # validade longa demais (loja põe data "infinita"): não mostra
        linhas.append(f"📅 Válido até {validade(c['fim'])}")
    linhas += ["", f"👉 {c['link']}", "", "_Cupom sujeito às regras e ao estoque da loja._"]
    return "\n".join(linhas)


def proximo() -> dict | None:
    """Um cupom ainda não postado, de loja diferente do último cupom (para variar)."""
    from . import historico
    novos = [c for c in todos() if not historico.ja_postado(c["id"])]
    ultimo = next((p["nome"] for p in historico.recentes(48) if p["id"].startswith("cupom:")), "")
    novos.sort(key=lambda c: (f"Cupom {c['loja']}" in ultimo, c["fim"] is None, c["fim"] or datetime.max))
    return novos[0] if novos else None

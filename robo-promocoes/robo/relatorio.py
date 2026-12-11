"""Relatório diário para o WhatsApp do dono (proposta P2; inclui o lembrete da Shopee, P4)."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from . import config, fila, historico, whatsapp

ERROS: list[str] = []  # erros desde o último relatório (preenchido pelo loop do robô)


def montar() -> str:
    tz = ZoneInfo(config.FUSO)
    agora = datetime.now(tz)
    hoje0 = agora.replace(hour=0, minute=0, second=0, microsecond=0)
    ontem = historico.postados_periodo((hoje0 - timedelta(days=1)).timestamp(), hoje0.timestamp())
    posts = [p for p in ontem if not p["id"].startswith(("top:", "relatorio:", "boasvindas:"))]
    motivos: list = []
    try:
        hoje = fila.ler(motivos=motivos)
        hoje = [o for o in hoje if not historico.ja_postado(o["id"])]
        erro_fila = ""
    except Exception as e:  # noqa: BLE001
        hoje, erro_fila = [], f"não consegui ler a planilha ({e})"
    velhos = [n for n, m in motivos if m.startswith("conferido_em")]
    linhas = [f"🤖 *Relatório do robô*, {agora:%d/%m}", "", "✅ Robô ligado e WhatsApp conectado",
              f"📤 Posts ontem: *{len(posts)}*"]
    linhas += [f"   • {p['nome'][:45]}" for p in posts[:5]]
    if config.FILA_CSV_URL:
        linhas.append(f"📋 Fila para hoje: *{len(hoje)}* produto(s) pronto(s)")
        linhas += [f"   • {o['nome'][:45]}" for o in hoje[:5]]
        if velhos:
            linhas.append(f"⚠️ {len(velhos)} produto(s) com preço não conferido hoje: atualize *conferido_em* na planilha")
        if erro_fila:
            linhas.append(f"⚠️ Fila: {erro_fila}")
    try:
        from . import mineracao
        m = mineracao.resumo_de_hoje()
        if m:
            linhas.append(f"🔑 Palavras de hoje: {len(m['palavras'])}. Campeãs: {', '.join(m['top5'])}")
            if m.get("sairam"):
                linhas.append(f"   Saíram: {', '.join(m['sairam'][:8])}")
    except Exception:  # noqa: BLE001
        pass
    if config.AWIN_API_TOKEN:
        try:
            from . import awin
            novas = awin.checar_aprovacoes()
            if novas:
                linhas.append(f"🎉 Awin: {len(novas)} loja(s) aprovaram você desde ontem: " + ", ".join(novas[:15]))
                linhas.append("   Para entrarem no robô: incluir no Create-a-Feed (trocar o link) e liberar (regra 41)")
        except Exception:  # noqa: BLE001
            pass
    if config.AWIN_FEED_URL:
        try:
            from . import awin
            pend = awin.lojas_pendentes()
            if pend:
                linhas.append(f"🏬 Awin: {len(pend)} loja(s) aprovaram você e esperam SUA decisão (regra 41): "
                              + ", ".join(pend[:10]))
                linhas.append("   Para liberar: ./robo.sh redes liberar <nome>  |  bloquear: ./robo.sh redes bloquear <nome>")
        except Exception:  # noqa: BLE001
            pass
    if config.LOMADEE_API_KEY:
        try:
            from . import lomadee
            novas = lomadee.novidades_do_catalogo()
            if novas:
                linhas.append(f"🛍️ Lomadee: {len(novas)} marca(s) passaram a ter produtos na API: " + ", ".join(novas[:10]))
                linhas.append("   Para postar sozinho: pôr a marca em LOMADEE_MARCAS e LOMADEE_PROPORCAO no .env (sua decisão)")
        except Exception:  # noqa: BLE001
            pass
    if not config.SHOPEE_APP_ID and agora.toordinal() % 2 == 0:
        linhas.append("🔔 Lembrete: confira se a Shopee liberou a Open API (affiliate.shopee.com.br/open_api)")
    if ERROS:
        linhas.append(f"❗ Erros nas últimas 24 h: {len(ERROS)} (último: {ERROS[-1][:80]})")
    return "\n".join(linhas)


def enviar(forcar: bool = False) -> bool:
    if not config.DONO_NUMERO:
        return False
    tz = ZoneInfo(config.FUSO)
    agora = datetime.now(tz)
    chave = f"relatorio:{agora:%Y-%m-%d}"
    if not forcar and (agora.hour < config.HORA_RELATORIO or historico.ja_postado(chave)):
        return False
    whatsapp.enviar_texto(config.DONO_NUMERO, montar())
    historico.registrar({"id": chave, "nome": "Relatório diário", "preco": 0, "link": ""}, "dono", "relatorio")
    ERROS.clear()
    return True

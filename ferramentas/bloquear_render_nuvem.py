#!/usr/bin/env python3
"""Trava "render final só no PC" (V13/V27, hook PreToolUse em Bash).

BLOQUEIA (exit 2) um `blender ... range` (render completo de cena) das séries de games ou guerra
(scripts tiktok-geopolitica/motor/cena_*.py; pastas serie-games/producao ou tiktok-geopolitica/producao)
quando NÃO for prévia. Conta como prévia: `preview` ou PCT<=50 no comando (PASSO>=2 sozinho não conta).
Não mexe com a Parte 1 (empreendedorismo/, automacao-ia/) nem com nada fora dessas pastas.
No Windows (PC do dono) nunca bloqueia: lá o render final é o certo (o worker chama o Blender por
subprocess, não pelo Bash do Claude, mas o Claude do PC também não fica preso).

Teste à mão:  echo '{"tool_input":{"command":"..."}}' | python3 ferramentas/bloquear_render_nuvem.py ; echo $?
"""
import json, os, re, sys

PARTE2 = re.compile(r"tiktok-geopolitica/motor/cena_\w+\.py|\.\.\./cena_\w+\.py|serie-games/producao|"
                    r"tiktok-geopolitica/producao")
CENA_SOLTA = re.compile(r"(^|[\s/'\"])cena_\w+\.py")
PARTE1 = re.compile(r"empreendedorismo/|automacao-ia/")
BLENDER = re.compile(r"(^|[\s/'\"(])blender(\.exe)?(\s|$|['\"])", re.I)
RANGE = re.compile(r"(^|\s)range(\s|$)")


def eh_previa(trecho, antes):
    if re.search(r"(^|\s)preview(\s|$)", trecho):
        return True
    for m in re.finditer(r"\bPCT=['\"]?(\d+)", antes + " " + trecho):
        if int(m.group(1)) <= 50:
            return True
    # PASSO>=2 sozinho NÃO é prévia (dono, 29/11): era o antigo plano B na nuvem.
    return False


def avaliar(cmd, cwd=""):
    """Devolve o trecho bloqueado ou None."""
    cmd = cmd.replace("\\", "/")
    cwd = (cwd or "").replace("\\", "/")
    dentro_parte2 = bool(re.search(r"/(tiktok-geopolitica|serie-games)(/|$)", cwd)) or \
        bool(re.search(r"\bcd\s+\S*(tiktok-geopolitica|serie-games)", cmd))
    trechos = re.split(r"&&|\|\||;|\n|\|(?!\|)|&(?!&)", cmd)
    antes = ""
    for t in trechos:
        if BLENDER.search(t) and RANGE.search(t):
            parte2 = bool(PARTE2.search(t)) or (dentro_parte2 and bool(CENA_SOLTA.search(t)))
            if parte2 and not PARTE1.search(t) and not eh_previa(t, antes):
                return t.strip()
        if re.match(r"\s*export\s", t):  # só `export PCT=...` vale para os comandos seguintes
            antes += " " + t
    return None


def excecao_do_dono(trecho, cwd):
    """Exceção pontual autorizada pelo dono na conversa: ferramentas/excecao_render_nuvem.json
    = {"slugs": ["<parte do nome da cena/pasta>", ...], "ate": "AAAA-MM-DDTHH:MMZ", "motivo": "..."}.
    Libera só comandos com esse slug até a data; depois disso volta a barrar sozinho."""
    try:
        import datetime
        cam = os.path.join(os.path.dirname(os.path.abspath(__file__)), "excecao_render_nuvem.json")
        if not os.path.exists(cam):
            return False
        e = json.load(open(cam, encoding="utf-8"))
        ate = datetime.datetime.strptime(e["ate"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=datetime.timezone.utc)
        if datetime.datetime.now(datetime.timezone.utc) > ate:
            return False
        slugs = e.get("slugs") or [e.get("slug", "")]
        if any(sl and (sl in trecho or sl in cwd) for sl in slugs):
            print(f"aviso: render na nuvem LIBERADO pela exceção do dono ({e.get('motivo','')}), até {e['ate']}.",
                  file=sys.stderr)
            return True
    except Exception as ex:
        print(f"aviso (exceção de render): arquivo inválido ({ex!r}); sigo barrando.", file=sys.stderr)
    return False


def main():
    if os.name == "nt" or os.environ.get("RENDER_PC") == "1":
        return 0  # PC do dono: render final é lá mesmo
    try:
        dados = json.load(sys.stdin)
        ti = dados.get("tool_input") or {}
        trecho = avaliar(str(ti.get("command", "")), str(dados.get("cwd", "")))
    except Exception as e:
        print(f"aviso (bloquear_render_nuvem): não consegui conferir o comando ({e!r}); deixei passar.", file=sys.stderr)
        return 0
    if not trecho:
        return 0
    if excecao_do_dono(trecho, str(dados.get("cwd", ""))):
        return 0
    print("BLOQUEADO: render COMPLETO de games/guerra na nuvem (ferramentas/bloquear_render_nuvem.py).\n"
          f"  comando: {trecho[:200]}\n"
          "  Regra do dono (29/11, V13): o vídeo FINAL é renderizado SÓ no PC do dono. Crie o pedido em\n"
          "  render_fila/pendente/<id>.json (veja render_fila/LEIA.md), commit + push, e espere com\n"
          "  `python3 ferramentas/vigiar_render.py <id> --post <horário>`. Não existe plano B na nuvem.\n"
          "  Prévia/teste para o dono aprovar pode rodar aqui em qualidade baixa (V27): use `preview`,\n"
          "  ou PCT=50 (ou menos) no comando. PASSO=2 sozinho não conta como prévia.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())

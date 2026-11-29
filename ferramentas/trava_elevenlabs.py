#!/usr/bin/env python3
"""Trava "1 geração" no ElevenLabs (V6/V20, hook PreToolUse; vale para as duas partes: é crédito pago).

Roda antes de creative_generate_speech, creative_generate_image e creative_generate_video. BLOQUEIA (exit 2):
  - generations_count > 1 (atenção: sem o campo, o padrão da ferramenta é 2 na voz e 4 na imagem);
  - o MESMO prompt (hash) já gerado nas últimas 24 h nessa ferramenta, conforme o registro local
    ferramentas/.geracoes.json (fora do git).
A primeira geração de um texto novo com generations_count 1 passa e entra no registro.
estimate_only (só orçamento, não gasta) sempre passa.

Liberar UMA vez, depois do "ok" do dono na conversa: crie o arquivo-chave ferramentas/.liberar_geracao
(ex.: `echo ok > ferramentas/.liberar_geracao`) e repita a chamada. A trava apaga a chave ao usá-la.
"""
import hashlib, json, os, sys, time
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
REGISTRO = os.path.join(AQUI, ".geracoes.json")
CHAVE = os.path.join(AQUI, ".liberar_geracao")
JANELA_S = 24 * 3600
PADRAO_COUNT = {"creative_generate_speech": 2, "creative_generate_image": 4, "creative_generate_video": 1}


def ler_registro():
    try:
        with open(REGISTRO, encoding="utf-8") as f:
            r = json.load(f)
        return r if isinstance(r, list) else []
    except (OSError, ValueError):
        return []


def gravar_registro(reg):
    agora = time.time()
    reg = [g for g in reg if agora - g.get("t", 0) < 7 * 24 * 3600]  # guarda 7 dias
    tmp = REGISTRO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
    os.replace(tmp, REGISTRO)


def main():
    try:
        dados = json.load(sys.stdin)
        ferramenta = str(dados.get("tool_name", "")).split("__")[-1]
        ti = dados.get("tool_input") or {}
        if ti.get("estimate_only") is True:
            return 0
        prompt = " ".join(str(ti.get("prompt", "")).split())
        h = hashlib.sha256(f"{ferramenta}|{prompt}".encode("utf-8")).hexdigest()[:16]
        count = ti.get("generations_count", PADRAO_COUNT.get(ferramenta, 1))
        reg = ler_registro()
        agora = time.time()
        problemas = []
        try:
            if int(count) > 1:
                origem = "" if "generations_count" in ti else " (campo ausente: o padrão da ferramenta é esse)"
                problemas.append(f"generations_count = {count}{origem}. A regra é 1 geração: "
                                 f"passe \"generations_count\": 1.")
        except (TypeError, ValueError):
            pass
        repetidas = [g for g in reg if g.get("hash") == h and agora - g.get("t", 0) < JANELA_S]
        if repetidas:
            quando = repetidas[-1].get("quando", "?")
            problemas.append(f"este mesmo prompt já foi gerado em {quando} (UTC) nesta ferramenta "
                             f"(hash {h}). Use o áudio/arquivo dessa geração; não repita a chamada.")
    except Exception as e:
        print(f"aviso (trava_elevenlabs): não consegui conferir a geração ({e!r}); deixei passar.", file=sys.stderr)
        return 0

    liberada = False
    if problemas and os.path.exists(CHAVE):
        try:
            os.remove(CHAVE)
            liberada = True
            print("aviso (trava_elevenlabs): liberação única usada (ferramentas/.liberar_geracao apagado): "
                  + " | ".join(problemas), file=sys.stderr)
        except OSError:
            pass
    if problemas and not liberada:
        print("BLOQUEADO pela trava de 1 geração do ElevenLabs (ferramentas/trava_elevenlabs.py) — crédito pago:",
              file=sys.stderr)
        for p in problemas:
            print(" - " + p, file=sys.stderr)
        print("Gastar de novo precisa do OK do dono NA CONVERSA (V20). Peça o ok dizendo o que será gerado e por quê.\n"
              "Com o ok, libere UMA chamada criando o arquivo-chave e repita a mesma chamada:\n"
              "    echo ok > ferramentas/.liberar_geracao\n"
              "(a trava apaga a chave ao usá-la; vale só para a próxima chamada). Sem ok do dono: NÃO crie a chave.",
              file=sys.stderr)
        return 2

    try:
        reg.append({"hash": h, "ferramenta": ferramenta, "t": agora,
                    "quando": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "inicio": prompt[:60], "liberada": liberada})
        gravar_registro(reg)
    except OSError as e:
        print(f"aviso (trava_elevenlabs): não consegui gravar o registro ({e!r}).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

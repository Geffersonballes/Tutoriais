#!/usr/bin/env python3
"""Trava leve do roteiro magnético (V33): SÓ AVISA, sai sempre com código 0.

Lê a narração (narracao_tts.txt ou o prompt do ElevenLabs; etiquetas [surprised] etc. são ignoradas;
num roteiro em tabela Markdown, usa a coluna "narração") e avisa quando:
  1. a 1ª frase tem mais de 12 palavras;
  2. a abertura usa frase proibida ("Neste vídeo…", "Fala, galera", "Peça por peça." etc.);
  3. não há número nem pergunta nos primeiros ~3 s (≈ 8 primeiras palavras);
  4. o CTA (último parágrafo) não tem pergunta.
Também informa o total de palavras (games 150–200, guerra ≈ 180–230).

Uso: python3 ferramentas/conferir_gancho.py <roteiro> [--serie games|guerra]
"""
import re, sys, unicodedata

PALAVRAS_3S = 8          # ~2,7 palavras por segundo na voz do dono / Antonio
MAX_1A_FRASE = 12
PROIBIDAS = [
    r"neste video", r"nesse video", r"no video de hoje", r"hoje eu vou", r"hoje (a gente|nos) vai",
    r"fala,? galera", r"ola,? (pessoal|galera)", r"e ai,? (pessoal|galera)", r"vamos la", r"antes de comecar",
    r"fica ate o final", r"nao pula", r"voce nao vai acreditar", r"ninguem esta falando", r"chocante",
    r"vai te surpreender", r"(se inscreve|se inscreva|segue o perfil|curte o video)", r"peca por peca",
]
NUMEROS = set("""dois duas tres quatro cinco seis sete oito nove dez onze doze treze catorze quatorze quinze
dezesseis dezessete dezoito dezenove vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem cento
duzentos duzentas trezentos trezentas quatrocentos quinhentos seiscentos setecentos oitocentos novecentos mil milhao
milhoes bilhao bilhoes trilhao trilhoes metade dobro triplo dezenas centenas milhares""".split())


def sem_acento(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")


def ler_narracao(caminho):
    linhas = open(caminho, encoding="utf-8").read().splitlines()
    tabela = [l for l in linhas if l.strip().startswith("|")]
    if len(tabela) >= 3:                      # roteiro em tabela: # | tempo | narração | imagem | grafismo
        cab = [c.strip().lower() for c in tabela[0].strip("|").split("|")]
        col = next((i for i, c in enumerate(cab) if "narra" in c or "fala" in c), 2)
        paras = []
        for l in tabela[2:]:
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cel) > col and cel[col]:
                paras.append(cel[col])
    else:
        paras = [l.strip() for l in linhas if l.strip() and not l.lstrip().startswith("#")]
    return [re.sub(r"\[[^\]]*\]", "", p).strip() for p in paras if re.sub(r"\[[^\]]*\]", "", p).strip()]


def palavras(t):
    return re.findall(r"[\wÀ-ÿ%-]+", t)


def tem_numero(ws):
    for i, w in enumerate(ws):
        s = sem_acento(w)
        if re.search(r"\d", s) or s in NUMEROS or s == "%":
            return True
        if s in ("um", "uma") and i + 1 < len(ws) and sem_acento(ws[i + 1]) in ("mil", "milhao", "bilhao", "trilhao"):
            return True
    return False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    serie = sys.argv[sys.argv.index("--serie") + 1] if "--serie" in sys.argv else None
    if serie in args:
        args.remove(serie)
    if not args:
        print(__doc__); return 0
    paras = ler_narracao(args[0])
    if not paras:
        print("aviso: narração vazia"); return 0
    texto = " ".join(paras)
    avisos = []

    primeira = re.split(r"(?<=[.?!])\s+", paras[0])[0]
    n1 = len(palavras(primeira))
    if n1 > MAX_1A_FRASE:
        avisos.append(f"1ª frase com {n1} palavras (máx. {MAX_1A_FRASE}): \"{primeira}\"")

    abertura = sem_acento(" ".join(palavras(paras[0])[:40]))   # 1ª cena (o gancho)
    for p in PROIBIDAS:
        if re.search(r"\b" + p + r"\b", abertura):
            avisos.append("abertura proibida: \"" + re.sub(r"[,?()\\]", "", p).split("|")[0] + "\" na 1ª cena")

    ws = palavras(texto)[:PALAVRAS_3S]
    trecho = " ".join(ws)
    idx = texto.find(ws[-1]) + len(ws[-1]) if ws else 0
    pergunta_3s = "?" in texto[: idx + 1]
    if not tem_numero(ws) and not pergunta_3s:
        avisos.append(f"sem número nem pergunta nos primeiros ~3 s: \"{trecho}…\"")

    cta = paras[-1]
    if "?" not in cta:
        avisos.append(f"CTA sem pergunta: \"{cta}\"")

    total = len(palavras(texto))
    faixa = {"games": (150, 200), "guerra": (180, 230)}.get(serie)
    info = f"{total} palavras"
    if faixa and not faixa[0] <= total <= faixa[1]:
        avisos.append(f"{total} palavras fora da faixa de {serie} ({faixa[0]}–{faixa[1]})")

    if avisos:
        print(f"AVISO ({len(avisos)}) — roteiro magnético V33, {info}:")
        for a in avisos:
            print("  -", a)
        print("  → chame o doutor-de-gancho ou corrija; isto é só aviso (não bloqueia).")
    else:
        print(f"ok: gancho, abertura, número/pergunta em 3 s e CTA em pergunta ({info})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

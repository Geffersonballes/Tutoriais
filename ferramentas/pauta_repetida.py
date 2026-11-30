#!/usr/bin/env python3
"""Aviso de pauta repetida (V31, dono 30/11): o tema já saiu nos últimos 14 dias ou está na fila?

Só AVISA (sai sempre com código 0). Quem decide é a rotina: tema repetido → pegue o próximo do radar.

Procura o tema em:
  - serie-games/historico.md e tiktok-geopolitica/historico.md (coluna Data | Tema);
  - as pastas serie-games/producao/AAAA-MM-DD_<nome> e tiktok-geopolitica/producao/AAAA-MM-DD_<nome>;
  - tiktok-geopolitica/pautas_do_dono.md (pauta "pendente" = na fila, vale sempre; "feito" = pela data).

Uso:
  python3 ferramentas/pauta_repetida.py "Como um drone barato afunda um navio?"
  python3 ferramentas/pauta_repetida.py "gta 6 lucia" --dias 14 --hoje 2026-11-30
Casa quando 2 ou mais palavras fortes batem (ou a única palavra forte do tema, se ele tiver só uma).
"""
import os, re, sys, unicodedata
from datetime import date, datetime, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORICOS = ["serie-games/historico.md", "tiktok-geopolitica/historico.md"]
PRODUCAO = ["serie-games/producao", "tiktok-geopolitica/producao"]
PAUTAS = ["tiktok-geopolitica/pautas_do_dono.md", "serie-games/pautas_do_dono.md"]
FRACAS = set("""por que como para com uma uns umas dos das nos nas pelo pela pelos pelas sem mais menos
muito muita isso essa esse este esta aqui agora sozinho so the and you your what why how does from with
voce ser sao foi vai tem pode podem nao sim seu sua jogo jogos video voz dono render tela anti borda
noticia teste estilo aprovado formato post""".split())


def normal(txt):
    t = unicodedata.normalize("NFKD", txt.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[_\-/]", " ", t)
    t = re.sub(r"\b([a-z]{2,4})\s+(\d{1,2})\b", r"\1\2", t)  # gta 6 → gta6, cs 2 → cs2, ps 5 → ps5
    return t


def fortes(txt):
    return {p for p in re.findall(r"[a-z0-9]+", normal(txt)) if len(p) >= 3 and p not in FRACAS
            and not p.isdigit()}


def ler(rel):
    p = os.path.join(RAIZ, rel)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


def candidatos(hoje):
    """(data ou None = na fila, texto, origem)"""
    for rel in HISTORICOS:
        for linha in ler(rel).splitlines():
            m = re.match(r"\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]+)\|", linha)
            if m:
                yield datetime.strptime(m.group(1), "%Y-%m-%d").date(), m.group(2).strip(), rel
    for rel in PRODUCAO:
        d = os.path.join(RAIZ, rel)
        if os.path.isdir(d):
            for nome in sorted(os.listdir(d)):
                m = re.match(r"(\d{4}-\d{2}-\d{2})_(.+)", nome)
                if m:
                    yield datetime.strptime(m.group(1), "%Y-%m-%d").date(), m.group(2), f"{rel}/{nome}"
    for rel in PAUTAS:
        for linha in ler(rel).splitlines():
            m = re.match(r"##\s*\d+\.\s*(.+?)\s+—\s+status:\s*(\w+)(.*)", linha)
            if not m:
                continue
            titulo, status, resto = m.groups()
            if status.lower().startswith("pend"):
                yield None, titulo, f"{rel} (pendente = na fila)"
            else:
                dm = re.search(r"(\d{2})/(\d{2})", resto)
                quando = date(hoje.year, int(dm.group(2)), int(dm.group(1))) if dm else hoje
                yield quando, titulo, f"{rel} ({status})"


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    dias, hoje, tema = 14, date.today(), []
    i = 0
    while i < len(args):
        if args[i] == "--dias":
            dias = int(args[i + 1]); i += 2
        elif args[i] == "--hoje":
            hoje = datetime.strptime(args[i + 1], "%Y-%m-%d").date(); i += 2
        else:
            tema.append(args[i]); i += 1
    alvo = fortes(" ".join(tema))
    if not alvo:
        print("AVISO: o tema não tem palavra forte para comparar. Confira à mão.")
        return 0
    limite = hoje - timedelta(days=dias)
    achados = []
    for quando, texto, origem in candidatos(hoje):
        if quando is not None and not (limite <= quando <= hoje + timedelta(days=7)):
            continue
        comum = alvo & fortes(texto)
        if len(comum) >= 2 or (len(alvo) == 1 and comum):
            achados.append((quando, texto, origem, comum))
    if not achados:
        print(f"OK: nada parecido nos últimos {dias} dias nem na fila. Palavras: {', '.join(sorted(alvo))}")
        return 0
    print(f"AVISO: tema parecido nos últimos {dias} dias ou na fila — confira e, se repetir, pegue o próximo do radar.")
    for quando, texto, origem, comum in achados:
        q = quando.strftime("%d/%m") if quando else "na fila"
        print(f"  - {q} | {texto[:90]} | {origem} | bate: {', '.join(sorted(comum))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

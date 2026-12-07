#!/usr/bin/env python3
"""Trava do formato "só o Pixel" (layout "pixel", QC 07/12): a cena 3D não pode repetir o que o compor já escreve.

Uso: python3 ferramentas/conferir_texto3d.py <cena_xxx.py> <grafismos.json>

Reprova (sai com 1) quando um texto3d(...) da cena:
  - é igual a um rótulo ou uma pílula do grafismos.json (o mesmo texto aparecia 2 ou 3 vezes na tela);
  - é um título de parte ("PEÇA 1: ...") — título é do rótulo do compor;
  - passa de 12 caracteres — frase é da pílula/legenda; na cena, só etiqueta curta em objeto ("R$ 350", "OUT 2025").
Textos montados em tempo de execução (f-strings, variáveis) não são lidos: confira esses no olho.
"""
import ast, json, re, sys, unicodedata

MAX = 12


def norm(s):
    s = unicodedata.normalize("NFD", s.upper())
    return re.sub(r"[^A-Z0-9$%]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def textos_3d(cena):
    arv = ast.parse(open(cena, encoding="utf-8").read())
    for no in ast.walk(arv):
        if isinstance(no, ast.Call) and getattr(no.func, "id", getattr(no.func, "attr", "")) == "texto3d" and len(no.args) >= 2:
            a = no.args[1]
            if isinstance(a, ast.Constant) and isinstance(a.value, str):
                yield no.lineno, a.value


def main():
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(2)
    cena, graf = sys.argv[1:]
    G = json.load(open(graf, encoding="utf-8"))
    compor = [x["texto"] for x in G.get("rotulos", []) + G.get("pilulas", [])]
    ncomp = [norm(t) for t in compor if norm(t)]
    erros = []
    for ln, t in textos_3d(cena):
        n = norm(t)
        if not n or len(n) < 2:
            continue
        if re.match(r"^PECA\d", n):
            erros.append((ln, t, "título de parte: use só o rótulo do compor"))
        elif any(n == c for c in ncomp):
            erros.append((ln, t, "repete rótulo/pílula do grafismos.json"))
        elif len(t.strip()) > MAX:
            erros.append((ln, t, f"frase longa ({len(t.strip())} > {MAX}): passe para a pílula"))
    for ln, t, m in erros:
        print(f"REPROVADO {cena}:{ln} \"{t}\" — {m}")
    if erros:
        print(f"{len(erros)} texto(s) 3D a tirar da cena (formato só o Pixel, layout \"pixel\").")
        sys.exit(1)
    print("OK: a cena não repete texto do compor.")


if __name__ == "__main__":
    main()

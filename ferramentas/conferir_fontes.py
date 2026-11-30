#!/usr/bin/env python3
"""Trava "todo número com 2 fontes" (P4, aprovada pelo dono em 30/11) para a Parte 1 (Negócio e Automação).

Lê o compor.py da produção (lista `subst` do Video: é o que vira número na legenda e na tela) e a tabela
"## Números e fontes" do roteiro.md:

  | Número | Fonte 1 | Fonte 2 |
  |---|---|---|
  | 54 a 56% | CX Trends 2026 via Central do Varejo | E-commerce Trends 2026 via Mercado & Consumo |
  | R$ 1.000* · 160 cortes* | exemplo* | — |
  | R$ 29,40 | cálculo | 40 − custos das linhas acima |

Uma linha passa quando tem 2 fontes preenchidas, ou quando a Fonte 1 é "exemplo*" (o número vai com * na tela)
ou "cálculo" (resultado de conta com os números das outras linhas). BLOQUEIA (exit 1) quando:
  - falta a tabela no roteiro.md;
  - uma linha com fonte não tem a Fonte 2;
  - um número do `subst` (ex.: "R$ 29,40", "30 a 51%") não aparece em nenhuma linha da tabela.
Anos (1900–2099) e ordinais (13º) não precisam de fonte.
Uso: python3 ferramentas/conferir_fontes.py <pasta>
"""
import os, re, sys

NUM = re.compile(r"\d+(?:[.,]\d+)*(?!º)")

def nums(txt):
    out = set()
    for m in NUM.finditer(txt):
        n = m.group(0)
        if re.fullmatch(r"(19|20)\d\d", n): continue
        out.add(n)
    return out

def tabela(roteiro):
    linhas, dentro = [], False
    for l in open(roteiro, encoding="utf-8"):
        if l.startswith("## "): dentro = l.strip().lower().startswith("## números e fontes")
        elif dentro and l.startswith("|") and not l.startswith("|---"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if c and c[0].lower() != "número": linhas.append(c + [""] * (3 - len(c)))
    return linhas

def conferir(pasta):
    erros = []
    rot = os.path.join(pasta, "roteiro.md"); comp = os.path.join(pasta, "compor.py")
    if not os.path.exists(rot): return [f"falta {rot}"]
    tab = tabela(rot)
    if not tab: return ["roteiro.md sem a tabela '## Números e fontes' (| Número | Fonte 1 | Fonte 2 |)"]
    cobertos = set()
    for numero, f1, f2 in (r[:3] for r in tab):
        tipo = f1.lower()
        if not (tipo.startswith("exemplo") or tipo.startswith("cálculo") or tipo.startswith("calculo")):
            if not f1 or not f2 or f2 in ("—", "-"):
                erros.append(f"'{numero}': precisa de 2 fontes (ou marque 'exemplo*' / 'cálculo')")
        if tipo.startswith("exemplo") and "*" not in numero:
            erros.append(f"'{numero}': exemplo precisa do * no número")
        cobertos |= nums(numero)
    if os.path.exists(comp):
        src = open(comp, encoding="utf-8").read()
        m = re.search(r"subst=\[(.*?)\]\s*,", src, re.S)
        for _, val in re.findall(r'\("([^"]*)",\s*"([^"]*)"\)', m.group(1) if m else ""):
            for n in nums(val) - cobertos:
                erros.append(f"o número '{n}' (de \"{val}\" na tela) não está na tabela de fontes")
    return erros

def main():
    if len(sys.argv) != 2: print(__doc__); return 2
    erros = conferir(sys.argv[1])
    if erros:
        print("BLOQUEADO (fontes):"); [print("  -", e) for e in erros]; return 1
    print("ok: todos os números da tela têm 2 fontes, ou são exemplo/cálculo"); return 0

if __name__ == "__main__":
    sys.exit(main())

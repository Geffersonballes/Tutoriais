#!/usr/bin/env python3
"""Trava dos portões do dono (P2, aprovada em 29/11) para a Parte 1 (Negócio e Automação Peça por Peça).

Lê o status.md da pasta da entrega (modelo em docs/modelo_status.md) e BLOQUEIA (exit 1) a etapa pedida
se faltar a aprovação do dono, com data, na linha certa:
  producao     → precisa "Roteiro (dono)" aprovado       (antes de voz de teste e cena)
  voz_final    → precisa Roteiro + "Prévia (dono)" aprovados  (antes do ElevenLabs)
  render_final → precisa Roteiro + Prévia aprovados e a linha "Voz final ElevenLabs" com data
voz_final e render_final também rodam ferramentas/conferir_fontes.py (P4: 2 fontes por número).
Uso: python3 ferramentas/conferir_portoes.py <pasta> <producao|voz_final|render_final>
"""
import os, re, sys

EXIGE = {"producao": ["roteiro (dono)"],
         "voz_final": ["roteiro (dono)", "prévia (dono)"],
         "render_final": ["roteiro (dono)", "prévia (dono)", "voz final elevenlabs"]}
DATA = re.compile(r"\b\d{1,2}/\d{1,2}\b")

def linhas(status):
    for l in open(status, encoding="utf-8"):
        if l.startswith("|") and not l.startswith("|---"):
            yield [c.strip() for c in l.strip().strip("|").split("|")]

def conferir(pasta, etapa):
    status = os.path.join(pasta, "status.md")
    if not os.path.exists(status): return [f"falta {status} (copie docs/modelo_status.md)"]
    tab = list(linhas(status)); faltas = []
    cab = next((c for c in tab if c and c[0].lower() == "etapa"), None)
    if not cab or "Data" not in cab or "Decisão" not in cab: return ["status.md sem as colunas Data e Decisão (modelo docs/modelo_status.md)"]
    i_data, i_dec = cab.index("Data"), cab.index("Decisão")
    for nome in EXIGE[etapa]:
        lin = next((c for c in tab if c and c[0].lower().startswith(nome)), None)
        if lin is None: faltas.append(f"sem a linha '{nome}'"); continue
        data = lin[i_data] if len(lin) > i_data else ""; dec = (lin[i_dec] if len(lin) > i_dec else "").lower()
        if not DATA.search(data): faltas.append(f"'{nome}' sem data"); continue
        if nome.endswith("(dono)") and (not re.search(r"\baprovad[oa]\b", dec) or "/" in dec):
            faltas.append(f"'{nome}' ainda não aprovado pelo dono (decisão: '{dec or 'vazia'}')")
        elif not nome.endswith("(dono)") and not dec:
            faltas.append(f"'{nome}' sem decisão")
    if etapa in ("voz_final", "render_final"):  # P4: todo número da tela com 2 fontes (ou exemplo/cálculo)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from conferir_fontes import conferir as fontes
        faltas += ["fontes: " + e for e in fontes(pasta)]
    return faltas

def main():
    if len(sys.argv) != 3 or sys.argv[2] not in EXIGE:
        print(__doc__); return 2
    faltas = conferir(sys.argv[1], sys.argv[2])
    if faltas:
        print(f"BLOQUEADO ({sys.argv[2]}):"); [print("  -", f) for f in faltas]; return 1
    print(f"ok: portões de '{sys.argv[2]}' liberados"); return 0

if __name__ == "__main__":
    sys.exit(main())

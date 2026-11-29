#!/usr/bin/env python3
"""Roda todas as travas do projeto. Uso: python3 robo-promocoes/ferramentas/conferir_tudo.py [--staged | --base REF]"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent


def rodar(nome: str, cmd: list[str], **kw) -> bool:
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    saida = (r.stdout + r.stderr).strip()
    print(saida if saida else f"{nome}: {'OK' if r.returncode == 0 else 'FALHOU'}")
    return r.returncode == 0


def main() -> int:
    extra = sys.argv[1:]
    banco = os.path.join(tempfile.mkdtemp(), "t.db")
    ok = all([
        rodar("mural", [sys.executable, str(AQUI / "conferir_mural.py"), *extra], cwd=RAIZ.parent),
        rodar("textos", [sys.executable, str(AQUI / "conferir_textos.py")]),
        rodar("status", [sys.executable, str(AQUI / "conferir_status.py"), *extra], cwd=RAIZ.parent),
        rodar("formatos", [sys.executable, "-c", "import subprocess,sys;"
              "r=subprocess.run([sys.executable,'-m','robo','formatos'],capture_output=True,text=True);"
              "print('formatos: OK' if r.returncode==0 else 'formatos: FALHOU\\n'+r.stderr);sys.exit(r.returncode)"],
              cwd=RAIZ, env={**os.environ, "BANCO": banco}),
    ])
    print("TUDO OK" if ok else "HÁ TRAVAS FALHANDO")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

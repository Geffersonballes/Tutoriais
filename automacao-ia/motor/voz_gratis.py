"""Voz grátis (edge-tts) que funciona atrás do proxy da nuvem (regra 31, dono 07/12: notícias sem a voz do dono).
Uso: python3 voz_gratis.py <texto.txt> <saida.mp3> [voz] [rate]   (padrão pt-BR-AntonioNeural, +8%)"""
import os, sys, asyncio, certifi
CA = "/root/.ccr/ca-bundle.crt"
if os.path.exists(CA): certifi.where = lambda: CA  # o proxy usa CA própria; o edge-tts lê o certifi
import edge_tts

async def falar(texto, saida, voz="pt-BR-AntonioNeural", rate="+8%"):
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    await edge_tts.Communicate(texto, voz, rate=rate, proxy=proxy).save(saida)

if __name__ == "__main__":
    txt = open(sys.argv[1]).read().strip()
    asyncio.run(falar(txt, sys.argv[2], *(sys.argv[3:5])))
    print("ok", sys.argv[2])

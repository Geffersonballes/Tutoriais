"""Automação 07 — Música feita só por IA começou a perder dinheiro (notícia, modelo Plantão IA)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_noticia import *
ESPEC = {
 "tag": "IA DO DIA · 07/12", "titulo": ["MÚSICA DE IA", "PERDEU DINHEIRO"],
 "subst": [("cem por cento", "100%"), ("quarenta e três por cento", "43%"), ("nove de dezembro", "9 de dezembro"), ("noventa dias", "90 dias")],
 "itens": [
  {"titulo": "YouTube corta o dinheiro das assinaturas", "chip": "100% IA", "visual": {"tipo": "versus", "esq": ("ARTISTA", "recebe"), "dir": ("100% IA", "fica sem"), "palavra": "parar", "zoom": 1.06}},
  {"titulo": "Tidal apaga música feita só por IA", "chip": "9/12", "visual": {"tipo": "numero", "valor": 43, "sufixo": "%", "legenda": "dos envios em 90 dias eram 100% IA", "palavra": "quarenta", "zoom": 1.08}},
  {"titulo": "Etiqueta em cada música", "chip": "transparência", "visual": {"tipo": "cartoes", "titulo": "o que você vai ver", "itens": [("Feita por IA", "feita", VERMELHO), ("Parte IA", "parte", AMARELO), ("Sem IA", "sem", VERDE_OK)]}}],
 "presta": {"titulo": "IA pra ajudar continua liberada", "linhas": ["✓ usar IA pra criar: liberado", "✗ música feita só pela máquina: perde"]},
 "cta": {"palavra": "SIM OU NÃO", "pergunta": ["MÚSICA SÓ DE IA", "DEVERIA GANHAR IGUAL?"], "sub": "comenta aqui embaixo"},
 "chaves": {0: ["dinheiro", "três"], 1: ["youtube", "artistas"], 2: ["tidal", "43%"], 3: ["etiqueta"], 4: ["atenção", "liberado", "máquina"], 5: ["sim", "não"]},
 "fontes": {1: "Fonte: blog oficial do YouTube e Axios (04/12/2026)", 2: "Fonte: Tidal, MusicRadar e Music Business Worldwide", 3: "Fonte: YouTube Music e TechCrunch"}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

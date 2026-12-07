"""Automação 08 — Europa proíbe apps de IA que 'despem' fotos (notícia, modelo Plantão IA)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_noticia import *
ESPEC = {
 "tag": "IA DO DIA · 07/12", "titulo": ["EUROPA PROÍBE", "APP DE IA"],
 "subst": [("trinta e cinco milhões de euros", "€ 35 milhões"), ("dois de dezembro", "2 de dezembro"), ("sete por cento", "7%")],
 "itens": [
  {"titulo": "Apps que 'despem' pessoas em fotos", "chip": "desde 2/12", "visual": {"tipo": "carimbo", "texto": "PROIBIDO", "sub": "imagem íntima sem consentimento", "palavra": "proibidos", "zoom": 1.06}},
  {"titulo": "Vale pra quem cria, vende e usa", "chip": "toda a cadeia", "visual": {"tipo": "cartoes", "titulo": "quem responde", "itens": [("Quem cria", "cria", VERMELHO), ("Quem vende", "vende", AMARELO), ("Quem usa", "usa", AZUL)]}}],
 "presta": {"titulo": "Google, Apple e Meta foram cobradas", "linhas": ["explicar como tirar das lojas", "e da busca"]},
 "cta": {"palavra": "SIM OU NÃO", "pergunta": ["O BRASIL DEVERIA", "PROIBIR TAMBÉM?"], "sub": "comenta aqui embaixo"},
 "chaves": {0: ["proibir", "euros"], 1: ["proibidos", "consentimento"], 2: ["cria", "vende", "usa"], 3: ["multa", "7%"], 4: ["atenção", "lojas"], 5: ["sim", "não"]},
 "fontes": {1: "Fonte: Comissão Europeia (02/12/2026) e Brussels Times", 3: "Fonte: Comissão Europeia e PPC Land", 4: "Fonte: Comissão Europeia e Let's Data Science"}}
ESPEC["itens"].append({"titulo": "Multa de até € 35 milhões", "chip": "ou 7% do faturamento", "visual": {"tipo": "numero", "valor": 35, "prefixo": "€ ", "sufixo": " mi", "legenda": "ou 7% do faturamento mundial", "palavra": "trinta", "zoom": 1.08}})
if __name__ == "__main__": rodar(AQUI, ESPEC)

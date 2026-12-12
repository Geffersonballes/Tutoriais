"""Vídeo do dia 12/12 (v2, pedido do dono: explicar o aparelho logo no início) — o 1º aparelho da OpenAI, feito com Jony Ive, adiado para 2027 (IA do dia #7, BALLES)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
F = "Fonte: Fortune (11/12/2026), Bloomberg e Stocktwits"
ESPEC = {
 "data": "12/12", "abas": ["O que é", "Quem faz", "Como é", "Adiado", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 3, 5: 4},
 "chaves": {0: ["chatgpt", "aparelho", "celular"], 1: ["jony", "iphone", "comprou"], 2: ["tela", "caixinha", "boato"], 3: ["adiou", "motivo", "altman"], 4: ["brasil", "preço"], 5: ["compraria", "segue", "sim", "não"]},
 "fontes": {1: F, 2: F, 3: F, 4: F}, "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "verde", "simb": "!", "rotulo": "ia do dia #7 · openai", "texto": "O 1º aparelho da OpenAI", "selo": "novo"},
      {"tipo": "lista", "em": "aparelho", "h": 400, "passo": 118, "titulo": "O que é", "itens": [
          {"texto": "Aparelho pra falar com a IA", "tag": "físico", "cor": "verde", "palavra": "conversar"},
          {"texto": "Não é celular", "tag": "nem PC", "cor": "ciano", "palavra": "celular"}]}],
  1: [{"tipo": "par", "itens": [{"em": 0, "cor": "verde", "simb": "O", "rotulo": "empresa", "valor": "OpenAI", "tam": 42, "barra": {"frac": 1, "cor": "verde"}},
                                {"em": 0, "cor": "roxo", "simb": "J", "rotulo": "design", "valor": "Jony Ive", "tam": 42, "barra": {"frac": 1, "cor": "roxo"}}]},
      {"tipo": "lista", "em": "iphone", "h": 400, "passo": 118, "titulo": "Quem é", "itens": [
          {"texto": "O designer do iPhone", "tag": "Apple", "cor": "roxo", "palavra": "iphone"},
          {"texto": "OpenAI comprou a empresa", "tag": "io", "cor": "verde", "palavra": "comprou"}]}],
  2: [{"tipo": "titulo", "em": 0, "cor": "ciano", "simb": "?", "rotulo": "o que se fala", "texto": "Como deve ser"},
      {"tipo": "lista", "em": "tela", "h": 520, "passo": 118, "titulo": "Até agora (boato)", "itens": [
          {"texto": "Sem tela", "tag": "boato", "cor": "ciano", "palavra": "tela"},
          {"texto": "Tamanho de caixinha de som", "tag": "boato", "cor": "ambar", "palavra": "caixinha"},
          {"texto": "Assistente da OpenAI", "tag": "dentro", "cor": "verde", "palavra": "assistente"}]}],
  3: [{"tipo": "kpi", "em": 0, "cor": "laranja", "simb": "#", "rotulo": "a notícia: só vai aparecer em", "contador": {"ate": 2027, "travado": "????", "palavra": "adiou", "sufixo": "", "sem_contagem": True}, "tam": 96, "sub": "era pra ser ainda em 2026"},
      {"tipo": "lista", "em": "motivo", "h": 400, "passo": 118, "titulo": "O que a OpenAI disse", "itens": [
          {"texto": "Não explicou o motivo", "tag": "silêncio", "cor": "rosa", "palavra": "motivo"},
          {"texto": "Altman: sem vazamentos", "tag": "surpresa", "cor": "ambar", "palavra": "vazamentos"}]}],
  4: [{"tipo": "presta", "em": 0, "h": 540, "sub": "e aqui no Brasil?", "notas": [
          {"cab": "NO BRASIL", "texto": "Sem data nem preço", "sub": "nada anunciado ainda", "bom": False, "palavra": "brasil"}]}],
  5: [{"tipo": "enquete", "em": 0, "h": 680, "pergunta": ["Você compraria", "IA sem tela?"], "digita": "SIM"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

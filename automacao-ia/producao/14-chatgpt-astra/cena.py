"""Vídeo extra de 11/12 (noite) — OpenAI lança o GPT-6.3 Astra no ChatGPT (IA do dia #6, BALLES)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
F = "Fonte: blog da OpenAI (11/12/2026), Fortune e MacRumors"
ESPEC = {
 "data": "11/12", "abas": ["Resumo", "O que faz", "Mais uso", "Onde tem", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},
 "chaves": {0: ["openai", "chatgpt", "astra"], 1: ["vídeo", "áudio", "gravação"], 2: ["plus", "três", "altman"], 3: ["pagos", "grátis"], 4: ["testar", "segue", "sim", "não"]},
 "fontes": {1: F, 2: F, 3: F}, "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "verde", "simb": "!", "rotulo": "ia do dia #6 · openai", "texto": "ChatGPT de cérebro novo", "selo": "novo"},
      {"tipo": "par", "itens": [{"em": -1, "cor": "verde", "simb": "O", "rotulo": "quem lançou", "valor": "OpenAI", "tam": 42, "barra": {"frac": 1, "cor": "verde"}},
                                {"em": -1, "cor": "ciano", "simb": "A", "rotulo": "novo modelo", "valor": "GPT-6.3 Astra", "tam": 38, "barra": {"frac": 1, "cor": "ciano"}}]},
      {"tipo": "travado", "em": -1, "titulo": "O que muda pra você", "pulsa": "astra"}],
  1: [{"tipo": "titulo", "em": 0, "cor": "ciano", "simb": "V", "rotulo": "pela primeira vez", "texto": "Entende vídeo e áudio"},
      {"tipo": "lista", "em": "manda", "h": 500, "passo": 118, "titulo": "Como usar", "itens": [
          {"texto": "Manda um vídeo", "tag": "ou gravação", "cor": "ciano", "palavra": "vídeo"},
          {"texto": "Pergunta o que quiser", "tag": "sobre ela", "cor": "verde", "palavra": "pergunta"}]}],
  2: [{"tipo": "kpi", "em": 0, "cor": "ambar", "simb": "#", "rotulo": "uso no plano plus", "contador": {"ate": 3, "travado": "?x", "palavra": "três", "sufixo": "x"}, "tam": 96, "sub": "mais que o modelo anterior"},
      {"tipo": "lista", "em": "altman", "h": 400, "passo": 118, "titulo": "Sam Altman admitiu", "itens": [
          {"texto": "Versão anterior", "tag": "não agradou", "cor": "rosa", "palavra": "anterior"}]}],
  3: [{"tipo": "presta", "em": 0, "sub": "onde já está liberado", "notas": [
          {"cab": "PLANOS PAGOS", "texto": "Plus, Pro e Business", "sub": "já liberado, inclusive no Brasil", "bom": True, "palavra": "pagos"},
          {"cab": "CHATGPT GRÁTIS", "texto": "Ainda não chegou", "sub": "sem data anunciada", "bom": False, "palavra": "grátis"}]}],
  4: [{"tipo": "segue", "em": 0, "texto": "Manda pra quem usa ChatGPT todo dia"},
      {"tipo": "enquete", "em": 0.3, "h": 680, "pergunta": ["Você pagaria", "pra testar?"], "digita": "SIM"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

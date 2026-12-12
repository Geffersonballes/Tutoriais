"""Vídeo do dia 12/12 — OpenAI adia para 2027 a revelação do aparelho feito com Jony Ive (IA do dia #7, BALLES)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
F = "Fonte: Fortune (11/12/2026) e Stocktwits"
ESPEC = {
 "data": "12/12", "abas": ["Resumo", "O que houve", "O que se sabe", "Altman", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},
 "chaves": {0: ["openai", "iphone", "adiado"], 1: ["ano", "motivo"], 2: ["tela", "assistente", "boato"], 3: ["altman", "surpresa", "brasil"], 4: ["compraria", "segue", "sim", "não"]},
 "fontes": {1: F, 2: F, 3: F}, "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "laranja", "simb": "!", "rotulo": "ia do dia #7 · openai", "texto": "Aparelho secreto adiado", "selo": "2027"},
      {"tipo": "par", "itens": [{"em": -1, "cor": "verde", "simb": "O", "rotulo": "empresa", "valor": "OpenAI", "tam": 42, "barra": {"frac": 1, "cor": "verde"}},
                                {"em": -1, "cor": "roxo", "simb": "J", "rotulo": "design", "valor": "Jony Ive", "tam": 42, "barra": {"frac": 1, "cor": "roxo"}}]},
      {"tipo": "travado", "em": -1, "titulo": "Quando vai aparecer", "pulsa": "adiado"}],
  1: [{"tipo": "kpi", "em": 0, "cor": "laranja", "simb": "#", "rotulo": "nova data pra mostrar", "contador": {"ate": 2027, "travado": "????", "palavra": "vem", "sufixo": "", "sem_contagem": True}, "tam": 96, "sub": "era pra ser ainda em 2026"},
      {"tipo": "lista", "em": "motivo", "h": 400, "passo": 118, "titulo": "Por que atrasou", "itens": [
          {"texto": "Não explicou", "tag": "OpenAI", "cor": "rosa", "palavra": "motivo"}]}],
  2: [{"tipo": "titulo", "em": 0, "cor": "ciano", "simb": "?", "rotulo": "o que se sabe", "texto": "Aparelho sem tela"},
      {"tipo": "lista", "em": "tela", "h": 500, "passo": 118, "titulo": "Até agora", "itens": [
          {"texto": "Sem tela", "tag": "boato", "cor": "ciano", "palavra": "tela"},
          {"texto": "Assistente da OpenAI", "tag": "dentro", "cor": "verde", "palavra": "assistente"}]}],
  3: [{"tipo": "presta", "em": 0, "sub": "o que o Altman disse", "notas": [
          {"cab": "SAM ALTMAN", "texto": "Quer fazer surpresa", "sub": "pediu pra não publicar vazamentos", "bom": True, "palavra": "surpresa"},
          {"cab": "NO BRASIL", "texto": "Sem data nem preço", "sub": "nada anunciado ainda", "bom": False, "palavra": "brasil"}]}],
  4: [{"tipo": "enquete", "em": 0, "h": 680, "pergunta": ["Você compraria", "IA sem tela?"], "digita": "SIM"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

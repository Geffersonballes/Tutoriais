"""Video 2 de 09/12 — Presidente da Microsoft diz que a IA está escapando do controle (IA do dia #5, BALLES)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
F = "Fonte: blog da Microsoft (08/12/2026), The Verge e Kill The AI"
ESPEC = {
 "data": "09/12", "abas": ["Resumo", "O que disse", "O que pede", "Prazo", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},
 "chaves": {0: ["microsoft", "controle"], 1: ["teórico", "prático"], 2: ["cinco", "lei", "governo"], 3: ["estados", "avião", "nuclear"], 4: ["lei", "segue", "sim", "não"]},
 "fontes": {1: F, 2: F, 3: F}, "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "rosa", "simb": "!", "rotulo": "ia do dia #5 · microsoft", "texto": "IA fora do controle?", "selo": "alerta"},
      {"tipo": "par", "itens": [{"em": -1, "cor": "azul", "simb": "M", "rotulo": "quem disse", "valor": "Microsoft", "tam": 42, "barra": {"frac": 1, "cor": "roxo"}},
                                {"em": -1, "cor": "rosa", "simb": "!", "rotulo": "controle humano", "valor": "EM RISCO", "tam": 42, "barra": {"frac": 0.3, "cor": "rosa"}}]},
      {"tipo": "travado", "em": -1, "titulo": "O que ele pede", "pulsa": "controle"}],
  1: [{"tipo": "titulo", "em": 0, "cor": "azul", "simb": "B", "rotulo": "brad smith · 08/12", "texto": "Presidente da Microsoft"},
      {"tipo": "lista", "em": "perder", "h": 500, "passo": 118, "titulo": "Perder o controle da IA", "itens": [
          {"texto": "Risco teórico", "tag": "não é mais", "cor": "verde", "palavra": "teórico"},
          {"texto": "Problema prático", "tag": "já é", "cor": "rosa", "palavra": "prático"}]}],
  2: [{"tipo": "kpi", "em": 0, "cor": "ciano", "simb": "#", "rotulo": "passos que ele pede", "contador": {"ate": 5, "travado": "?", "palavra": "cinco"}, "tam": 96, "sub": "para governos e empresas"},
      {"tipo": "lista", "em": "limite", "h": 400, "passo": 118, "titulo": "Exemplos", "itens": [
          {"texto": "Limite por lei", "tag": "IAs perigosas", "cor": "rosa", "palavra": "lei"},
          {"texto": "Teste do governo", "tag": "antes de lançar", "cor": "ambar", "palavra": "governo"}]}],
  3: [{"tipo": "presta", "em": 0, "sub": "proposta para os Estados Unidos", "notas": [
          {"cab": "PRAZO QUE ELE QUER", "texto": "Lei até a metade de 2027", "sub": "aprovada pelos dois partidos", "bom": False, "palavra": "metade"},
          {"cab": "COMPARAÇÃO", "texto": "Como avião e energia nuclear", "sub": "que só funcionam com regra", "bom": True, "palavra": "avião"}]}],
  4: [{"tipo": "segue", "em": 0, "texto": "Manda pra quem acha que IA é brincadeira"},
      {"tipo": "enquete", "em": 0.3, "h": 680, "pergunta": ["A IA precisa de", "lei mais dura?"], "digita": "SIM"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

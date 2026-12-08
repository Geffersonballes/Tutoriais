"""Video 3 de 08/12 — IAs da OpenAI e Anthropic acharam brechas na proteção da internet (IA do dia #3, BALLES)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
F1 = "Fonte: Anthropic e OpenAI (05/12/2026), Exame e Olhar Digital"
ESPEC = {
 "data": "08/12", "abas": ["Resumo", "O que acharam", "O que muda", "Seu site", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},
 "chaves": {0: ["brechas", "internet"], 1: ["fraquezas", "cadeado"], 2: ["imediato", "trocar"], 3: ["site", "hospedagem"], 4: ["nada", "segue", "sim", "não"]},
 "fontes": {1: F1, 2: F1, 3: "Fonte: blog do Google (03/12/2026), Exame e Olhar Digital"}, "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "rosa", "simb": "!", "rotulo": "ia do dia #3 · segurança", "texto": "IAs acharam brechas na internet"},
      {"tipo": "par", "itens": [{"em": -1, "cor": "roxo", "simb": "2", "rotulo": "empresas", "valor": "OpenAI + Anthropic", "tam": 34, "barra": {"frac": 1, "cor": "roxo"}},
                                {"em": -1, "cor": "rosa", "simb": "!", "rotulo": "o que acharam", "valor": "brechas", "tam": 56, "barra": {"frac": 0.6, "cor": "rosa"}}]},
      {"tipo": "travado", "em": -1, "titulo": "O que muda pra você", "pulsa": "internet"}],
  1: [{"tipo": "titulo", "em": 0, "cor": "roxo", "simb": "2", "rotulo": "openai e anthropic · 05/12", "texto": "As duas confirmaram"},
      {"tipo": "lista", "em": "testando", "h": 500, "passo": 118, "titulo": "O que aconteceu", "itens": [
          {"texto": "Testes com IAs não lançadas", "tag": "teste", "cor": "roxo", "palavra": "testando"},
          {"texto": "Fraquezas na criptografia", "tag": "brecha", "cor": "rosa", "palavra": "fraquezas"},
          {"texto": "O cadeado de sites e senhas", "cor": "ambar", "palavra": "cadeado"}]}],
  2: [{"tipo": "kpi", "em": 0, "cor": "verde", "simb": "✓", "rotulo": "risco imediato", "valor": "NÃO", "bom": True, "tam": 96, "sub": "segundo as duas empresas"},
      {"tipo": "kpi", "em": "trocar", "cor": "laranja", "simb": "↗", "rotulo": "troca da própria proteção", "contador": {"ate": 2027, "travado": "????", "palavra": "dois", "sem_contagem": True}, "tam": 96, "sub": "1º semestre, bem antes do previsto", "zoom": 1.06}],
  3: [{"tipo": "presta", "em": 0, "sub": "se você tem site ou loja virtual", "notas": [
          {"cab": "AVISO NO CHROME", "texto": "A partir de 15/03/2027", "sub": "tela cheia em certificado antigo (P-256)", "bom": False, "palavra": "março"},
          {"cab": "O QUE FAZER", "texto": "Fale com a sua hospedagem", "sub": "e peça um certificado novo", "bom": True, "palavra": "fala"}]}],
  4: [{"tipo": "segue", "em": 0, "texto": "Quem só usa a internet: nada a fazer ✓"},
      {"tipo": "enquete", "em": 0.4, "h": 680, "pergunta": ["A IA está ficando", "poderosa demais?"], "digita": "SIM"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

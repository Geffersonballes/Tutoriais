"""Video 1 de 09/12 — Google lançou o Nano Banana 3, editor de fotos com IA (IA do dia #4, BALLES)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
F = "Fonte: blog do Google (08/12/2026), Ars Technica e Kill The AI"
ESPEC = {
 "data": "09/12", "abas": ["Resumo", "O que faz", "Mais", "Onde tem", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},
 "chaves": {0: ["google", "nano", "banana"], 1: ["objeto", "intacto"], 2: ["transparente", "cartaz"], 3: ["mundo", "gemini", "dias"], 4: ["segue", "sim", "não"]},
 "fontes": {1: F, 2: F, 3: F}, "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "ambar", "simb": "G", "rotulo": "ia do dia #4 · google", "texto": "Novo editor de fotos", "selo": "novo", "selo_bom": True},
      {"tipo": "par", "itens": [{"em": -1, "cor": "azul", "simb": "G", "rotulo": "empresa", "valor": "Google", "tam": 48, "barra": {"frac": 1, "cor": "roxo"}},
                                {"em": -1, "cor": "ciano", "simb": "3", "rotulo": "modelo", "valor": "Nano Banana 3", "tam": 34, "barra": {"frac": 0.8, "cor": "ciano"}}]},
      {"tipo": "travado", "em": -1, "titulo": "O que ele faz", "pulsa": "três"}],
  1: [{"tipo": "titulo", "em": 0, "cor": "ciano", "simb": "✓", "rotulo": "google · 08/12", "texto": "Toca e edita só o objeto"},
      {"tipo": "lista", "em": "objeto", "h": 500, "passo": 118, "titulo": "Com um toque na foto", "itens": [
          {"texto": "Troca a cor", "cor": "ciano", "palavra": "cor"},
          {"texto": "Apaga o objeto", "cor": "rosa", "palavra": "apaga"},
          {"texto": "Muda de lugar", "tag": "resto intacto", "cor": "verde", "palavra": "lugar"}]}],
  2: [{"tipo": "lista", "em": 0, "h": 400, "passo": 118, "titulo": "E mais", "itens": [
          {"texto": "Fundo transparente", "cor": "ciano", "palavra": "transparente"},
          {"texto": "Troca texto de cartaz", "tag": "sem estragar", "cor": "ambar", "palavra": "cartaz"}]},
      {"tipo": "kpi", "em": "amplia", "cor": "roxo", "simb": "↗", "rotulo": "ampliação da imagem", "contador": {"ate": 8, "travado": "?K", "palavra": "oito", "sufixo": "K"}, "tam": 96, "sub": "a partir de 1K e 2K", "zoom": 1.06}],
  3: [{"tipo": "presta", "em": 0, "sub": "liberando aos poucos no mundo todo", "notas": [
          {"cab": "ONDE TEM", "texto": "App Gemini e busca do Google", "sub": "para maiores de 18 anos", "bom": True, "palavra": "gemini"},
          {"cab": "AINDA NÃO APARECEU?", "texto": "Espere alguns dias", "sub": "a liberação é gradual", "bom": False, "palavra": "apareceu"}]}],
  4: [{"tipo": "segue", "em": 0, "texto": "Manda pra quem vive editando foto"},
      {"tipo": "enquete", "em": 0.3, "h": 680, "pergunta": ["Você vai", "testar?"], "digita": "SIM"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

"""Video 2 de 08/12 — IA no seu negócio #1: 3 IAs pra salão e barbearia (formato BALLES, compor_balles)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
ESPEC = {
 "data": "08/12", "abas": ["Salão", "ChatGPT", "Canva", "Atendente", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 4},
 "chaves": {0: ["salão", "cabelo"], 1: ["chatgpt", "graça"], 2: ["canva", "grátis", "salva"], 3: ["paga", "madrugada"], 4: ["diagnóstico", "direct", "segue"]},
 "fontes": {1: "Fonte: TechRepublic e Engadget (2026)", 2: "Fonte: Central de ajuda do Canva (2026)", 3: "Fonte: SocialHub e planos do Asaas (2026)"},
 "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "ciano", "simb": "#", "rotulo": "ia no seu negócio #1", "texto": "3 IAs pro seu salão", "selo": "salão e barbearia", "selo_bom": True},
      {"tipo": "par", "itens": [{"em": -1, "cor": "verde", "simb": "✓", "rotulo": "grátis", "valor": "2 IAs", "bom": True, "barra": {"frac": 0.66, "cor": "verde"}},
                                {"em": -1, "cor": "rosa", "simb": "$", "rotulo": "paga", "valor": "1 IA", "barra": {"frac": 0.33, "cor": "rosa"}}]},
      {"tipo": "travado", "em": -1, "titulo": "Trabalham enquanto você corta", "pulsa": "cabelo"}],
  1: [{"tipo": "titulo", "em": 0, "cor": "verde", "simb": "1", "rotulo": "ia 1 · grátis", "texto": "ChatGPT"},
      {"tipo": "kpi", "em": "graça", "h": 220, "cor": "verde", "simb": "$", "rotulo": "custo", "valor": "R$ 0", "bom": True, "tam": 72},
      {"tipo": "lista", "em": "escreve", "h": 470, "passo": 112, "titulo": "Ele escreve pra você", "itens": [
          {"texto": "Resposta de preço", "tag": "pronta", "cor": "verde", "palavra": "preço"},
          {"texto": "Resposta de horário", "tag": "pronta", "cor": "verde", "palavra": "horário"},
          {"texto": "Direto no seu WhatsApp", "tag": "copia e cola", "cor": "ciano", "palavra": "whatsapp"}]}],
  2: [{"tipo": "titulo", "em": 0, "cor": "rosa", "simb": "2", "rotulo": "ia 2 · grátis", "texto": "Canva"},
      {"tipo": "kpi", "em": "também", "cor": "verde", "simb": "%", "rotulo": "usos de ia grátis por mês", "contador": {"ate": 20, "travado": "??", "palavra": "vinte"}, "bom": True, "tam": 110, "lado": ["usos por mês", "no plano grátis"], "barra": {"frac": 1, "cor": "verde", "palavra": "vinte"}, "zoom": 1.07, "zoom_ate": "faz"},
      {"tipo": "kpi", "em": "faz", "h": 220, "cor": "ciano", "simb": "↗", "rotulo": "post de antes e depois", "valor": "2 min", "bom": True, "tam": 72},
      {"tipo": "segue", "em": "salva", "texto": "Salva esse vídeo pra não esquecer"}],
  3: [{"tipo": "titulo", "em": 0, "cor": "azul", "simb": "3", "rotulo": "ia 3 · paga", "texto": "Atendente com IA no WhatsApp"},
      {"tipo": "kpi", "em": "paga", "cor": "rosa", "simb": "$", "rotulo": "a partir de, por mês", "contador": {"ate": 100, "prefixo": "R$ ", "travado": "R$ ??", "palavra": "cem"}, "tam": 100, "h": 330, "sub": "ferramentas prontas: R$ 99 a R$ 499 por mês", "zoom": 1.06, "zoom_ate": "ela"},
      {"tipo": "lista", "em": "ela", "h": 420, "passo": 102, "titulo": "O que ela faz", "itens": [
          {"texto": "Responde na hora", "cor": "ciano", "palavra": "responde"},
          {"texto": "Marca o horário", "cor": "ciano", "palavra": "marca"},
          {"texto": "Até de madrugada", "tag": "24 h", "cor": "roxo", "palavra": "madrugada"}]}],
  4: [{"tipo": "enquete", "em": 0, "rotulo": "consultoria balles tech", "pergunta": ["Quais IAs servem", "pro seu salão?"], "opcoes": [("DIAGNÓSTICO", "ciano", "diagnóstico")], "digita": "DIAGNÓSTICO", "digita_em": "comenta", "link": "eu analiso o seu caso e te mando no direct ↓"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

"""Video 1 de 08/12 — WhatsApp ganhou alarme contra golpe (IA do dia #1, formato BALLES)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from compor_balles import rodar
F = "Fonte: Meta (07/12/2026), The Hacker News e ShiftDelete (08/12)"
ESPEC = {
 "data": "08/12", "abas": ["Resumo", "Como age", "O que mostra", "Como ligar", "Sua vez"], "aba_seg": {0: 0, 1: 1, 2: 2, 3: 3, 4: 0},
 "chaves": {0: ["golpe", "brasil"], 1: ["alerta", "pausa"], 2: ["grupos", "bloqueia"], 3: ["brasil", "português", "configurações"], 4: ["manda", "segue", "sim", "não"]},
 "fontes": {1: F, 2: F, 3: F}, "capa": 1.4,
 "cenas": {
  0: [{"tipo": "titulo", "em": -1, "cor": "verde", "simb": "!", "rotulo": "ia do dia #1 · whatsapp", "texto": "Alarme contra golpe", "selo": "novo", "selo_bom": True},
      {"tipo": "par", "itens": [{"em": -1, "cor": "verde", "simb": "✓", "rotulo": "status", "valor": "NOVO", "bom": True, "barra": {"frac": 1, "cor": "verde"}},
                                {"em": -1, "cor": "rosa", "simb": "!", "rotulo": "no brasil", "valor": "AINDA NÃO", "tam": 48, "barra": {"frac": 0.08, "cor": "rosa"}}]},
      {"tipo": "travado", "em": -1, "titulo": "Como funciona", "pulsa": "brasil"}],
  1: [{"tipo": "titulo", "em": 0, "cor": "ciano", "simb": "M", "rotulo": "meta · 07/12", "texto": "Alerta de Golpe"},
      {"tipo": "lista", "em": "quando", "h": 500, "passo": 118, "titulo": "Quando um desconhecido te chama", "itens": [
          {"texto": "Mensagem suspeita", "tag": "detectada", "cor": "rosa", "palavra": "parece"},
          {"texto": "Conversa pausada", "tag": "pausa", "cor": "ambar", "palavra": "pausa"},
          {"texto": "IA roda no seu celular", "tag": "privado", "cor": "ciano", "palavra": "conversa"}]}],
  2: [{"tipo": "titulo", "em": 0, "cor": "azul", "simb": "?", "rotulo": "o que ele mostra", "texto": "Antes de você responder"},
      {"tipo": "lista", "em": 0.3, "h": 500, "passo": 118, "titulo": "Na tela de alerta", "itens": [
          {"texto": "De onde a pessoa manda", "cor": "ciano", "palavra": "onde"},
          {"texto": "Grupos em comum", "cor": "ciano", "palavra": "grupos"},
          {"texto": "Você escolhe", "tag": "bloquear ou seguir", "cor": "rosa", "palavra": "bloqueia"}]}],
  3: [{"tipo": "presta", "em": 0, "sub": "ainda não está disponível no Brasil", "notas": [
          {"cab": "AINDA NÃO NO BRASIL", "texto": "Só países de língua inglesa", "sub": "português no ano que vem", "bom": False, "palavra": "enquanto"},
          {"cab": "QUANDO CHEGAR, LIGUE", "texto": "Configurações › Conta", "sub": "› Alerta de Golpe (vem desligado)", "bom": True, "palavra": "configurações"}]}],
  4: [{"tipo": "segue", "em": 0, "texto": "Manda pra quem sempre cai em golpe"},
      {"tipo": "enquete", "em": 0.4, "h": 700, "pergunta": ["Você ativaria", "o alerta?"], "digita": "SIM"},
      {"tipo": "segue", "em": "segue"}]}}
if __name__ == "__main__": rodar(AQUI, ESPEC)

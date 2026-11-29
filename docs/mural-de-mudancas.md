# Mural de mudanças

Uma entrada por mudança de processo, no formato `## AAAA-MM-DD — título`, com: o que é, no que ajuda e o que muda para
cada pessoa. A trava `python3 ferramentas/conferir_mural.py` falha se CLAUDE.md, os docs do fluxo, `.claude/agents/`,
`.claude/skills/` ou `ferramentas/` mudarem sem uma entrada nova aqui. No começo de cada sessão, o Claude lê este mural
e conta ao dono o que é novo.

## 2026-11-29 — Gestor de processos, registro e mural
- **O que é:** o agente `gestor-de-processos` passa a cuidar das séries Negócio Peça por Peça e Automação Peça por Peça.
  Ele trabalha com estes arquivos:
  - `docs/processos.md`, com regras, fluxo, auditoria, indicadores e propostas;
  - `docs/aprendizados.md`;
  - este mural;
  - a trava `ferramentas/conferir_mural.py`.
- **No que ajuda:**
  - regra do dono não se perde;
  - desvio aparece na auditoria;
  - tempo, custo e retrabalho passam a ser medidos;
  - toda segunda de manhã chega uma revisão com as 3 melhores propostas.
- **O que muda:** (revisão semanal agendada: toda segunda às 07:43, horário de Cuiabá)
  - **Dono:** diga "nova regra" ou "a partir de agora" e a regra é registrada e aplicada. Aprove ou recuse as
    propostas P1 a P5.
  - **Sessão da nuvem:** antes de push que mexa em processo, rodar `python3 ferramentas/conferir_mural.py`. No
    começo da sessão, ler o mural. Ao fim de cada entrega, fazer a retrospectiva.
  - **Claude do PC:** nada muda por enquanto.

## 2026-11-29 — Chaves do Pixabay e do Unsplash com os dois nomes
- **O que é:** o `pesquisador-de-imagens` aceita `PIXABAY_KEY`/`UNSPLASH_KEY` (os nomes que estão no ambiente
  "Tutoriais") e também `PIXABAY_API_KEY`/`UNSPLASH_ACCESS_KEY`.
- **No que ajuda:** a busca de imagens não falha em silêncio na próxima sessão.
- **O que muda:** nada para o dono. A sessão da nuvem usa `${PIXABAY_API_KEY:-$PIXABAY_KEY}`.

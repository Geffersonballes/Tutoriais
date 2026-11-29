# Mural de mudanças de processo

Uma entrada por mudança de processo (mais recente em cima). No começo de cada sessão, o Claude lê este mural e conta ao
dono o que é novo. Trava: `robo-promocoes/ferramentas/conferir_mural.py`.

## 2026-11-29 — Propostas P1 a P6 aprovadas e feitas

- **O que é:**
  - **P1:** atalho `./robo.sh` na VPS (atualizar, status, logs, fila, postar, teste, relatorio, grupos, conectar,
    trocar-numero, chaves-shopee).
  - **P2 e P4:** relatório diário às 8h no WhatsApp do dono, com posts de ontem, fila de hoje, preços sem conferir,
    erros e o lembrete da Shopee em dias alternados.
  - **P3:** `docs/guia-da-marca.md`, que vira passo 0 dos agentes de texto, arte e página.
  - **P5:** gerar 1 versão de voz com o roteiro já aprovado.
  - **P6:** cada sessão atualiza a própria seção do STATUS na entrega.
- **No que ajuda:** menos comandos e erros na VPS, sem precisar abrir o terminal para saber se está tudo bem, menos
  retrabalho de marca, metade do custo de voz e um status confiável.
- **O que muda para cada um:**
  - **Dono:** na VPS use `cd /opt/tutoriais/robo-promocoes && ./robo.sh <comando>`. Coloque `DONO_NUMERO` no `.env` para
    receber o relatório.
  - **Sessões IG e Landing:** leiam o guia da marca no passo 0 e atualizem a própria seção do STATUS.
  - **Agentes promo-\*:** o passo 0 é o guia da marca.

## 2026-11-29 — Frase obrigatória de Associado da Amazon

- **O que é:** onde houver aviso de afiliado e a Amazon for citada, entra a frase "Como Associado da Amazon, ganho com
  compras qualificadas". Aplicada na descrição do grupo (v2), no "Sobre" do Facebook e no rodapé da landing (sessão Landing).
  A trava `conferir_textos.py` agora barra uma descrição do grupo que cite a Amazon sem a frase.
- **No que ajuda:** cumpre a regra do programa de Associados, que pode recusar comissões sem ela.
- **O que muda para cada um:** o dono, ao editar a descrição do grupo, mantém a frase; os redatores e copywriters a incluem
  em qualquer texto institucional novo que cite a Amazon.

## 2026-11-29 — Gestor de processos, registro de regras e travas

- **O que é:** novo agente `gestor-de-processos`, que registra as regras do dono, audita as etapas, mede tempo, custo e
  retrabalho e propõe melhorias. Criados o registro `robo-promocoes/docs/processos.md` (21 regras vigentes, auditoria,
  indicadores e propostas), este mural e três travas em `robo-promocoes/ferramentas/`: `conferir_mural.py` (mudança
  de processo sem entrada no mural falha), `conferir_textos.py` (bloqueia "amigas", urgência falsa e texto de grupo sem
  aviso de afiliado) e `conferir_tudo.py` (roda tudo e testa os formatos).
- **No que ajuda:** as regras deixam de depender de memória; quem pula uma regra é barrado pela trava; o projeto passa
  a ter números para decidir o que melhorar; e a receita fica pronta para replicar em clientes.
- **O que muda para cada um:**
  - **Dono:** quando disser "nova regra" ou "a partir de agora", o gestor registra e aplica. Toda segunda de manhã recebe
    a revisão semanal com as propostas para aprovar.
  - **Claude (sessão principal e sessões IG e Landing):** antes de commitar mudança de processo, rodar
    `python3 robo-promocoes/ferramentas/conferir_tudo.py --staged`. Ler este mural no começo da sessão.
  - **Agentes promo-\*:** suas regras agora estão no registro. Os textos que eles escrevem passam pela trava de textos.

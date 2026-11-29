# Mural de mudanças de processo

Uma entrada por mudança de processo (mais recente em cima). No começo de cada sessão, o Claude lê este mural e conta ao
dono o que é novo. Trava: `robo-promocoes/ferramentas/conferir_mural.py`.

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

# Próximos passos — leia ao retomar o Projeto 3

**Situação em 06/12:** a estrutura está pronta e o projeto está **em pausa** (o dono está em outro projeto). Nada roda,
nada é gerado e nada é agendado até ele voltar e dizer "vamos continuar". Não crie rotinas enquanto isso.

## Já feito
- [x] Leitura dos 3 docs do Gemini no Drive (briefing, planejamento bilíngue e pacote do Vídeo 01).
- [x] `config.md` (canal, datas conferidas, ritmo proposto, regras, direitos e custos), `historico.md`, `radar/`, `producao/`.
- [x] Skill `.claude/skills/cronicas-da-varinha/SKILL.md`.
- [x] "Parte 3" em `docs/processos.md` + mural + linha no CLAUDE.md.
- [x] Trava de posts: bloco `projeto3` em `ferramentas/regras_post.json` (lista de marcas vazia) e lógica em `conferir_post.py`.

## Decisões do dono (perguntar ao retomar)
1. [ ] **Ritmo:** 2 longos/semana (PT+EN) + 5 Shorts/semana por idioma = 14? Ou outro?
2. [ ] **Metricool:** 2 marcas (PT e EN), porque cada marca conecta 1 canal do YouTube. Pegar os blogIds com
   `getBrandSettings`, confirmar com o dono e pôr em `regras_post.json` → `projeto3.marcas` (+ `config.md`).
3. [ ] **Facebook:** página do canal (Reels + longos), sim ou não.
4. [ ] **Crédito ElevenLabs:** o ritmo pede ~110 mil caracteres/semana e o saldo em 06/12 era de 55.873 (renova em 25/12,
   compartilhado com as Partes 1 e 2). Plano maior, ou começar só em PT?
5. [ ] **Imagens:** ferramenta (ElevenLabs, Canva ou Picsart) e custo por longo (~80 a 100 artes). Trilha royalty-free:
   de onde vem.
6. [ ] **Vozes:** escolher a voz PT e a voz EN com o dono (`creative_list_voices`) e anotar no `config.md`.
7. [ ] **Afiliados** (Amazon BR/EUA): sim ou não e quando.

## Trabalho técnico antes do 1º vídeo (sem custo)
- [ ] Combinar com o dono o pedido ao worker do PC para o longo 16:9. Hoje o worker conhece "games", "longo" (ffmpeg de
      Shorts) e "parte1" (`cena.py` + `compor.py` na pasta). Caminho provável: reaproveitar o formato "parte1" com
      `"sessao": "projeto3"`, sem mexer no worker. Confirmar antes de criar o 1º pedido.
- [ ] Escrever o motor do canal: `cena.py` Ken Burns (imagens em planos no Blender, 1920x1080 e 1080x1920) e `compor.py`
      (voz, legenda, trilha, selo de IA), com uma prévia baixa na nuvem para o dono aprovar o visual.
- [ ] Copiar o pacote do Vídeo 01 do Drive para `producao/<data>_01-dumbledore/pacote_gemini.md`.
- [ ] Checar o Vídeo 01 em 2 fontes (`verificador-de-fatos`): Kynance Cove; o feitiço "Murus cadat, via pateat"; o diapasão
      nas fotos e no teaser; Lambert Wilson e Marthe Keller como os Flamel; "câmera fora do ponto de vista do Harry"; os
      capítulos 16/17 e o cofre 713. A explicação do diapasão vai como teoria.

## Calendário que aperta (conferido)
- 25/12/2026: estreia da série da HBO (2 episódios). O plano do Gemini quer os 4 vídeos de aquecimento antes disso.
- 31/01/2027: último dia para pedir o YPP com a regra de 4.000 h (a partir de 01/02/2027 passam a ser 8.000 h).

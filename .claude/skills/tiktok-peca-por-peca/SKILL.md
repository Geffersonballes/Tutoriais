---
name: tiktok-peca-por-peca
description: Rotina diária da série "Peça por Peça" no TikTok pessoal (geffersonballes1) — vídeos 3D de 75 a 90 s sobre guerras, conflitos e política mundial, no formato cascata "Se você… Então você… Esse é o… Mas…". Hoje (decisões do dono, 29/11): 75 a 90 s e 1 vídeo de guerra por dia às 18:00, marca 8356514, YouTube Shorts + Facebook + Instagram + Kwai, sem TikTok (teste até 06/12). Use para produzir e agendar o vídeo do dia (meta de 1 por dia), retomar uma produção parada, ou quando o usuário pedir um novo vídeo da série.
---

# Série "Peça por Peça" — rotina de produção

> **⏸ PAUSADA por decisão do dono (V34, 04/12/2026): só games em todas as redes.** Não produza nem agende vídeo de guerra. A rotina da guerra (trig_018ZKVhcPBmQZssDAimkcPya) foi desligada em 04/12 e os testes T2–T4 (V32) foram encerrados sem conclusão. A skill fica guardada (não apagada) para uma volta futura, só com nova decisão do dono. A trava `ferramentas/conferir_post.py` bloqueia post de guerra na marca 8356514.

Leia antes de começar: `tiktok-geopolitica/01_analise_video_referencia.md` (o formato),
`tiktok-geopolitica/03_pipeline.md` (agentes e portões), `tiktok-geopolitica/config.md` (contas, voz, IDs)
e o vídeo-modelo já pronto: `tiktok-geopolitica/producao/2026-11-23_defesa-antiaerea/`.

**Meta:** 3 vídeos por dia (⚠ desatualizado: desde 24/11 são 2 de guerra por dia, ver `melhorias/decisoes_do_dono.md`), cada um produzido numa sessão própria. Uma execução da skill = 1 vídeo.
Se já houver 3 vídeos agendados para hoje no Metricool (`getScheduledPosts`), produza para amanhã.

## 0. Preparar a máquina (≈ 3 min)
```bash
bash tiktok-geopolitica/motor/instalar.sh
```
Blender 4.2 (EEVEE em CPU), Mesa EGL, faster-whisper, edge-tts, Pillow, ffmpeg.

## 1. Pauta (agentes `cacador-de-noticias` → `editor-de-pauta`)
**Antes de tudo, leia `tiktok-geopolitica/pautas_do_dono.md`: pauta `pendente` ali tem prioridade sobre o radar** (sem substituir post já agendado).
Antes da pauta, leia o TOP 5 de `radar_viral/<data de hoje>.md` (se existir) e prefira um tema dele quando couber no radar da série. (radar viral, 29/11; pedido do dono e notícia urgente continuam na frente.)

**PAUTA SOZINHA (V31, dono 30/11: "Para vídeos, pegar o que é viral e fazer").** A rotina de guerra escolhe a pauta sem pedir licença ao dono, depois das pautas `pendente` do dono:
1. o TOP de guerra do `radar_viral/<data de hoje>.md`;
2. se ele já foi feito ou está na fila (`pautas_do_dono.md`, `historico.md`, `producao/`), o próximo do TOP 5;
3. sem radar do dia: o fluxo de sempre (`cacador-de-noticias` → `editor-de-pauta`).
Antes de fechar o tema, rode `python3 ferramentas/pauta_repetida.py "<tema>"` (aviso de tema dos últimos 14 dias ou na fila). Copie só o tema e a estrutura do viral, nunca o vídeo, a arte ou o personagem de ninguém. Os portões não mudam: fatos em 2 fontes (veto do `verificador-de-fatos`), conformidade e tom neutro, formato novo ao dono (V28), 1 vídeo por dia às 18:00 sem TikTok (V24, V25), render final só no PC, voz Antonio e nada pago sem o ok.
- Rode o `cacador-de-noticias` (ele dispara os 3 subagentes de notícias em paralelo) e grave
  `tiktok-geopolitica/noticias/AAAA-MM-DD_radar.md`. Se o radar de hoje já existir, reaproveite.
- Leia `tiktok-geopolitica/historico.md` e **não repita** tema dos últimos 14 dias.
- Prefira explicar um MECANISMO puxado pela notícia (ex.: "Por que o Estreito de Ormuz pode parar o mundo",
  "Você montou um cessar-fogo", "Por que destruir uma ponte muda uma guerra"). Notícia do dia só no gancho.
- Variedade nos 3 vídeos do dia: no máximo 1 sobre o mesmo conflito.

## 2. Checagem e roteiro (`verificador-de-fatos` ⛔, `roteirista`, `critico-de-retencao`, `revisor-de-portugues`)
- Cada número/data com 2 fontes; grave `producao/<pasta>/checagem.md`. Reprovado → volte ao passo 1.
- **Testes T3 e T4 (V32, ver TESTES DO YOUTUBE NA GUERRA no fim):** de 30/11 a 09/12 sem a abertura fixa "Peça por peça. Se você…" (o "Se você… então você…" só a partir do 2º elo); de 30/11 a 06/12 a 1ª frase liga o tema à vida de quem assiste e o título leva um nome forte e buscado, sempre verdadeiro.
- Roteiro: gancho com número em ≤ 4 s; 8–11 elos; 330–420 palavras (2:00–2:30) (⚠ revogado em 26/11: 6–8 cenas, 190–230 palavras, 75–90 s — ver DURAÇÃO); final
  "Parabéns. Você construiu/montou ___." + CTA binário (GENERAL/RECRUTA, DIPLOMATA/ESTAGIÁRIO…).
- Tom neutro: atribua posições ("Moscou diz…", "Kiev afirma…"). Nada de torcer por um lado.
- **Roteiro magnético (V33, dono 02/12):** `roteirista` pelo método (gancho ≤ 12 palavras ligado à vida de quem assiste
  enquanto durar o T4, loop aberto com o nome buscado, re-hook a cada 8–12 s, payoff, CTA em pergunta: "Você já sabia?
  Comenta general. Não sabia? Comenta recruta."); `critico-de-retencao` com nota 0–10 em 7 critérios (segue com gancho ≥ 8,
  nenhum < 7 e média ≥ 8; até 2 rodadas); gancho < 8 → `doutor-de-gancho` (3 versões, dois lados, sem exagero). Antes da voz:
  `python3 ferramentas/conferir_gancho.py tiktok-geopolitica/producao/<pasta>/narracao_tts.txt --serie guerra` (só aviso) e notas no `status.md`.
- Grave `producao/<pasta>/narracao_tts.txt` — UM parágrafo por cena (o motor usa as quebras de linha
  como divisão de cenas). Números por extenso, siglas soletradas ("I-F-F").
- `revisor-de-conformidade` ⛔ aprova antes de gastar créditos de voz.

Pasta: `tiktok-geopolitica/producao/AAAA-MM-DD_<slug>/` com um `status.md` atualizado a cada etapa.

## 3. Narração (`narrador`) — voz gratuita Microsoft "Antonio"
Voz oficial da série: **pt-BR-AntonioNeural** (edge-tts, gratuita e sem limite). Não use ElevenLabs.
```bash
edge-tts --voice pt-BR-AntonioNeural --rate=+12% --file $P/narracao_tts.txt --write-media $P/narracao.mp3
```
**Teste T3 (V32, 30/11 a 09/12):** use `--rate=+3%` (faixa +0 % a +5 %) no lugar de +12 %, com pausa de ~0,5 s entre as cenas (ponto final no fim de cada parágrafo e silêncio inserido no áudio). Sempre o Antonio, **nunca a voz do dono**. Veja TESTES DO YOUTUBE NA GUERRA, no fim.
```bash
ffmpeg -v error -y -i $P/narracao.mp3 -ac 1 -ar 16000 /tmp/narr.wav
python3 tiktok-geopolitica/motor/palavras.py /tmp/narr.wav $P/palavras.json $P/narracao_tts.txt
python3 tiktok-geopolitica/motor/alinhar.py $P      # -> legendas.json + tempos de cada cena
```

## 4. Animação 3D no Blender (`diretor-de-arte`) — ESTILO "B" EM VÍDEO
Decisão do dono: **tudo em vídeo animado no Blender**, sem ElevenLabs. Visual-alvo = estilo B (3D realista em
miniatura: tilt-shift, céu real, sol dourado, quinas arredondadas, prédios com janelas). Referência visual:
`tiktok-geopolitica/assets/estilo/referencia_B.png`. O modo `REALISTA=1` liga isso (`modo_realista()` em `lowpoly.py`:
EEVEE, céu HDRI CC0 da Poly Haven, materiais PBR, janelas, grama com textura, desfoque tilt-shift focado no `alvo`).

1. Copie `motor/cena_defesa.py` para `motor/cena_<slug>.py` e reescreva as cenas usando `motor/lowpoly.py`.
   Sincronize tudo com `T(cena, "palavra")`. Mantenha o bloco `if os.environ.get("REALISTA")` no fim.
   **A cada vídeo, melhore 1 ou 2 modelos** em `lowpoly.py` (mais detalhe nos caminhões, navios, tanques, aviões,
   sacos de areia, caixas de munição) — o visual deve se aproximar da referência B vídeo após vídeo.
2. Prévia (meia resolução, ~4 s por quadro) e conferência com Read:
```bash
REALISTA=1 blender -b --factory-startup -P tiktok-geopolitica/motor/cena_<slug>.py -- $P preview 3,15,40,80
```
3. **Render final: SÓ no PC do dono** (decisão do dono, 29/11): commite a pasta e crie o pedido em
   `render_fila/pendente/<id>.json` (ver RENDER NO PC e `render_fila/LEIA.md`); o PC renderiza 1080×1920 a 30 fps.
   Na nuvem, só prévias em qualidade baixa (`preview` ou PCT≤50; PASSO=2 sozinho não conta) para o dono aprovar (V27).
   (Revogado em 29/11: o render completo na nuvem como plano B — `PASSO=2 nohup blender … range` em 2 processos,
   ~1h30. A trava `ferramentas/bloquear_render_nuvem.py` barra esse comando.)

**Alternativa só para cenas-chave:** imagens de IA do Canva (`generate-image`) animadas com `motor/ilustrado.py`,
se o limite de IA do Canva permitir. Nunca use ElevenLabs.

## 5. Composição (`editor-de-video`)
Escreva `producao/<pasta>/grafismos.json` (rótulos amarelos, pílulas vermelhas/azuis, fontes, CTA) no
modelo do vídeo 01 e rode:
```bash
python3 tiktok-geopolitica/motor/compor.py $P $P/grafismos.json 5,30,60   # prévia
python3 tiktok-geopolitica/motor/compor.py $P $P/grafismos.json           # final.mp4 + capa.jpg
```
**Capa obrigatória** em `grafismos.json`: `"capa": {"linhas": ["33 KM DE MAR", "QUE PODEM", "PARAR O MUNDO"],
"destaque": [0], "dur": 1.3}` — 2 a 4 linhas, no máximo ~6 palavras no total, curiosa e verdadeira (sem
promessa que o vídeo não cumpre). Ela aparece grande no meio no 1º 1,3 s e vira a capa da grade do perfil
(o TikTok pessoal usa o 1º quadro). A narração do gancho continua por baixo.

## 6. Controle de qualidade (`controle-de-qualidade` ⛔)
Folha de contato 1 fps do `final.mp4`, conferir: legenda sincronizada e sem erro, nada cortado na área segura
(fora dos 15 % inferiores e da coluna de botões à direita), sem tela preta, duração 1:50–2:50 (⚠ revogado em 26/11: 75–90 s), áudio −14 LUFS. Mais o **checklist do post**:
- [ ] **Capa:** o 1º quadro (`capa.jpg`) mostra o título grande, legível no tamanho da grade (olhe em 270 px).
- [ ] **Gancho:** a cena mais forte (explosão, ameaça, número chocante) aparece nos 3 primeiros segundos.
- [ ] **Título:** curto, curioso e verdadeiro; o vídeo responde à pergunta da capa.
- [ ] **Legenda:** sem erro e sem tapar o objeto principal da cena (rótulos e pílulas acima, legenda a 63 % da altura).
- [ ] **Começo e fim:** não começa nem termina no meio de uma frase; o CTA aparece completo.
- [ ] **Crédito/fonte:** número na tela tem fonte; selo "Conteúdo gerado com IA" visível na tela (decisão do dono 24/11) + isAigc / isAiGeneratedContent no post.

## 7. Entrega e agendamento (`publicador`)
1. Gere um link público do `final.mp4` pelo Picsart (aceita até 100 MB; o Google Drive daqui só aceita 10 MB):
   chame `picsart_upload_local_files` com o nome e o tamanho do arquivo e rode o `curl` devolvido, trocando `{path}`
   pelo caminho do vídeo. O link (`response.url`) é temporário, mas o Metricool copia o vídeo para o servidor dele
   no agendamento, então basta usá-lo logo em seguida.
2. Envie o vídeo ao usuário (SendUserFile) com a legenda do post.
3. Agende no Metricool **um post só** para **YouTube Shorts + Facebook Reel + Instagram Reel** — **sem TikTok** desde
   29/11 (V24; antes ia também ao TikTok). Declaração de IA ligada em cada rede (`isAiGeneratedContent`, `isAiGenerated`)
   (marca `geffersonballes1`, **blogId `8356514`** — nunca a antiga `ballestech` 8049742, que duplicaria o post;
   fuso `America/Cuiaba`). Não precisa de aprovação do dono a cada post (publicação automática autorizada em 23/11).
   **Horários fixos aprovados pelo dono:**
   | Produção | Post |
   |---|---|
   | manhã (06:20; render leva ~2h20) | **10:00** do mesmo dia (⚠ desligada desde 29/11: 1 vídeo por dia, às 18:00 — ver "UM VÍDEO DE GUERRA POR DIA") |
   | tarde (14:20) | **18:00** do mesmo dia |
   | noite (17:50) | agora é da série 2 (games), post 13:00 do dia seguinte — ver skill games-fase-por-fase |
   Se o horário já passou quando o vídeo ficar pronto, agende para **assim que ficar pronto** (agora + ~15 min); não espere o próximo horário fixo (decisão do dono, 26/11).
   - `providers: [{"network":"youtube"},{"network":"facebook"},{"network":"instagram"}]` (sem TikTok desde 29/11),
     **`autoPublish: true`**, `draft: false`,
     `videoCoverMilliseconds: 600`. Por isso os portões (fatos, conformidade, qualidade) são obrigatórios:
     se algum reprovar, NÃO agende e avise o dono.
   - `tiktokData`: (revogado em 29/11 — guerra não vai ao TikTok; se um dia voltar: `isAigc: true`, `privacyOption: PUBLIC_TO_EVERYONE`, `title` = tema).
   - `youtubeData`: `{"title": "<título curto> #shorts" (≤ 100 caracteres), "type": "short", "privacy": "public",
     "category": "NEWS_POLITICS", "madeForKids": false, "isAiGeneratedContent": true}`.
     **Teste T2 (V32, 30/11 a 07/12):** a categoria alterna pela data do post: dia ímpar `NEWS_POLITICS`, dia par `EDUCATION`. Nunca `GAMING`. Mantenha #geopolitica #guerra no texto: é por elas que a trava reconhece a guerra.
   - `facebookData`: `{"type": "REEL", "title": "<título curto>"}`.
   - `instagramData`: `{"type": "REEL", "showReelOnFeed": true, "isAiGenerated": true}`.
   - Legenda (`text`, vale como descrição no YouTube): ≤ 150 caracteres + hashtags do tema
     (#geopolitica #guerra #noticias + 2–4 do tema + #pecaporpeca).
   - Depois, acrescente o vídeo à lista do Kwai (seção KWAI abaixo).
4. Registre em `tiktok-geopolitica/historico.md`: data, tema, link do Metricool, horário.
5. Faça commit e push dos arquivos da produção (frames, preview e final.mp4 ficam fora do git).

## 8. Desempenho (`analista-de-desempenho`, 1× por dia)
Windsor (só leitura, ferramentas `mcp__Windsor_ai_for_Social_Media__get_connectors/get_fields/get_data`):
`tiktok_organic` (conta "Gefferson Balles"), `youtube`, `facebook_organic` e `instagram` (os dois últimos só
quando estiverem ligados no Windsor; senão anote "sem dados"). Views, retenção, comentários, seguidores dos vídeos de
48 h e 7 dias atrás → `tiktok-geopolitica/aprendizados.md`. Leia esse arquivo antes de escolher a próxima pauta.

**Hashtags:** siga `tiktok-geopolitica/hashtags.md` (30/11: 1ª linha = frase de busca; 4–6 hashtags: #geopolitica #guerra + 2–3 do tema + #pecaporpeca; sem #fyp #foryou #paravoce #viral #tiktokbrasil #shorts #reels — #shorts só no título do YouTube).

**Melhoria contínua (todo vídeo):** antes de montar a cena, pegue 1 item "aberto" de `melhorias/backlog.md`
que caiba no vídeo e implemente; no QC, anote no backlog todo defeito que não deu para corrigir agora.

**Capa no YouTube (canal verificado em 23/11):** no `createScheduledPost`, envie `"videoCoverMilliseconds": 600` no info (quadro com o título grande da capa). O TikTok pessoal ignora esse campo e usa o 1º quadro, que já é a capa.

**REDES (decisão do dono, 23/11) — ⚠ REVOGADO em 25/11 (guerra liberada no YouTube Shorts e no Facebook/Instagram; ver MARCA E REDES e YOUTUBE NA GUERRA):** a série de guerra/geopolítica vai SÓ para o TikTok — `providers: [{"network":"tiktok"}]`, sem youtubeData. O YouTube Shorts do canal (público gamer) fica só para a série de games.

## Pedido de like (obrigatório, decisão do dono 24/11)
O compor.py acrescenta sozinho, depois da narração, a fala "Gostou do conteúdo? Então deixa o seu like!" (Antonio) e a tela GOSTOU DO CONTEÚDO? / DEIXA O LIKE. Não desligue. No QC, confira que aparece no fim.

## Áudio (obrigatório desde 24/11)
O compor.py gera voz tratada + trilha original + efeitos (motor/audio.py). Escolha o clima no grafismos.json ("trilha": {"clima": "curioso|tenso|epico|divertido"}) conforme a emoção do tema. Todo aprendizado novo vai para produto/MANUAL_DA_AUTOMACAO.md.

**MARCA E REDES (decisão do dono, 25/11 — vale acima do que estiver escrito antes):** agende na marca nova do Metricool `geffersonballes1`, **blogId `8356514`** (fuso America/Cuiaba). Não use mais a `ballestech` (8049742) — ela tem o mesmo TikTok e YouTube, e agendar nas duas duplicaria o post. Todo vídeo vai também para o **Facebook como Reel** (página Peça por Peça): acrescente `{"network":"facebook"}` em `providers` e `"facebookData": {"type": "REEL", "title": "<título curto>"}`. Hoje (29/11): **guerra = YouTube Shorts (NEWS_POLITICS) + Facebook + Instagram, SEM TikTok** (V24/V25); games = YouTube + Facebook + Instagram, mais TikTok só às 13:00 e 21:30. ("Guerra = TikTok + Facebook + Instagram + YouTube", de 25/11, revogado em 29/11.) A trava `ferramentas/conferir_post.py` barra guerra com TikTok.

**YOUTUBE NA GUERRA (25/11):** acrescente `{"network":"youtube"}` em `providers` e `"youtubeData": {"title": "<título curto> #shorts", "type": "short", "privacy": "public", "category": "NEWS_POLITICS", "madeForKids": false, "isAiGeneratedContent": true}`. Os vídeos de guerra antigos vão ao YouTube pela sessão do YouTube, não pela rotina diária.

**DIRETRIZES DO YOUTUBE (V36, dono 05/12/2026; só a parte do YouTube, série pausada pela V34):** quando a guerra voltar, título, capa, abertura e CTA do YouTube seguem `produto/youtube/DIRETRIZES_CONTEUDO.md`; 3 opções de título/capa no `status.md` e, antes de agendar, `python3 ferramentas/conferir_youtube.py --titulo "<título> #shorts" --video <final.mp4> --short`.

## KWAI (25/11)
Depois de agendar no Metricool, acrescente o vídeo à lista do Kwai no OneDrive, seguindo kwai/LEIA.md.

## INSTAGRAM (25/11)
Todo post na marca 8356514 inclui também {"network":"instagram"} (@pecaporpeca95) com "instagramData": {"type":"REEL","showReelOnFeed":true,"isAiGenerated":true}.

## MARCA laycmballes (8357037) — NÃO USAR (decisão do dono, 26/11)
Não agende nada na marca laycmballes (blogId 8357037). A ordem anterior de postar lá foi cancelada pelo dono.

## MARCAS (decisão final do dono, 26/11)
Poste SOMENTE na marca geffersonballes1 (8356514). NÃO use 8049742, 8357037 nem 8368938.

## DURAÇÃO (decisão do dono, 26/11 — vale acima de "2 a 2,5 min")
Vídeos de guerra passam a ter **75 a 90 s** (roteiro de ~190 a 230 palavras, 6 a 8 cenas). Motivo: no relatório de 26/11 os vídeos de 125–157 s tiveram a pior retenção (tempo médio 5–20 s, conclusão 0,3–1%). Corte o que for contexto secundário; mantenha gancho forte nos 3 primeiros segundos e o "Esse é o…" de cada peça.

## VOZ (confirmado pelo dono, 26/11)
Guerra continua com a voz **pt-BR-AntonioNeural (edge-tts)**. NÃO use ElevenLabs na guerra. (A voz do dono é só nos games.)

## RENDER NO PC DO DONO (decisão do dono, 28/11)
Todo render completo vai primeiro para a **fila do PC do dono** (GTX 1660 Super, 30 FPS reais, 1080x1920): siga `render_fila/LEIA.md` — commite a pasta pronta, crie `render_fila/pendente/<id>.json`, espere `render_fila/pronto/<id>.json` e agende com a `url`. Horários dos `.json` em UTC com "Z".

**Vigia (G1, 29/11):** enquanto espera, rode a cada ~5 min `python3 ferramentas/vigiar_render.py <id> --post <AAAA-MM-DDTHH:MM, horário de Cuiabá>`. Exit 0 = ESPERANDO / OK (progresso e previsão) / PRONTO. **Exit 2 = ALERTA:** avise o dono na hora (PushNotification, se houver, + uma linha na conversa) com o texto que o vigia imprime — vídeo, motivo e o que conferir no PC — e **continue esperando o PC**. Repita o aviso a cada 30 min enquanto o alerta durar. **Não renderize na nuvem** (a trava `ferramentas/bloquear_render_nuvem.py` barra o `range` completo).
Motivos de ALERTA: não pego em 20 min; mais de 6 h em `em_andamento/`; **sem batimento há mais de 30 min** (PC suspenso ou Blender travado); pouco tempo para o post; ou `status: erro`. Se o post não der tempo, adie-o para assim que o vídeo ficar pronto (+15 min) e avise o novo horário. Faça o QC do final.mp4 baixado da url antes de agendar.

(Revogado em 29/11: o "plano B na nuvem" de 28/11 — apagar o pedido, gravar `status: "plano_b"` e renderizar aqui com PASSO=2 — e o aviso de troca PC → nuvem. Hoje o render final é só no PC.)

## GUERRA FORA DO TIKTOK (decisão do dono, 29/11)
O TikTok fica **só com games**. Os vídeos de guerra (10:00 e 18:00) saem **sem** `{"network":"tiktok"}` e sem `tiktokData`; continuam no YouTube Shorts, Facebook, Instagram e Kwai.

## UM VÍDEO DE GUERRA POR DIA (decisão do dono, 29/11 — vale acima de "2 por dia")
Só **1 vídeo de guerra por dia, às 18:00**, em YouTube Shorts + Facebook + Instagram + Kwai (TikTok sem guerra). A rotina da manhã (trig_01EQ8z2A6yab8KBWxph1F2va) está desligada; a da tarde (trig_018ZKVhcPBmQZssDAimkcPya) começa às 13:20 de Cuiabá para o render caber na fila do PC.

## SÓ PC — SEM NUVEM (decisão do dono, 29/11 — vale acima de qualquer "plano B")
Render **somente** no PC do dono. Se o vigia der **ALERTA** (PC suspenso, Blender travado, não pego, erro): avise o dono na hora (PushNotification + linha na conversa) e **continue esperando** — **não renderize na nuvem**. Repita o aviso a cada 30 min. Se não der tempo para o horário do post, adie o post para assim que o vídeo ficar pronto (+15 min) e avise o novo horário.

**Prévia x final (dono, 29/11):** prévias e testes para aprovação podem ser renderizados na nuvem em qualidade baixa; o final aprovado é sempre no PC.

## TESTES DO YOUTUBE NA GUERRA (V32, dono 30/11 — vale acima do que está escrito antes, só nas datas abaixo)
Aprovados pelo dono ("Pode passar. Eu aprovo sim a troca de categoria."), do relatório `melhorias/relatorios/2026-11-30_youtube_guerra.md`. Os três rodam juntos; o T2 alterna dia a dia, o T3 e o T4 valem todo dia e comparam com os 8 Shorts de 26 a 29/11.
- **T2 — categoria (30/11 a 07/12):** `youtubeData.category` pela data do post: **dia ímpar (01, 03, 05, 07) `NEWS_POLITICS`; dia par (30/11, 02, 04, 06) `EDUCATION`**. 4 contra 4. O vídeo, o título e a legenda seguem as regras normais. Nunca `GAMING`. A V2 (guerra = NEWS_POLITICS) fica suspensa só nesses dias; de 08/12 em diante volta `NEWS_POLITICS` até o dono decidir.
- **T3 — voz e ritmo (30/11 a 09/12):** Antonio (`pt-BR-AntonioNeural`) a **+0 % a +5 %** (padrão `--rate=+3%`) no lugar de +12 %, com pausa de ~0,5 s entre as cenas. **Sem a abertura fixa "Peça por peça. Se você…"**: o "Se você… então você…" só a partir do 2º elo. **NUNCA a voz do dono** (recusada em 26/11). Duração continua 75 a 90 s (V7): com a fala mais lenta, corte palavras (≈ 180–210).
- **T4 — gancho e título (30/11 a 06/12):** a 1ª frase liga o tema à vida de quem assiste ("A gasolina subiu? Parte da culpa está em 33 km de mar"). O título do YouTube leva um nome forte que as pessoas buscam (país, arma, acordo, lugar) e um subtítulo, **sempre verdadeiro e respondido no vídeo**. Nada de título exagerado.
- **Registre no `status.md`** de cada vídeo: categoria usada, `--rate` e a 1ª frase. Em **10/12** o `especialista` de alcance compara as views (lembrete em `melhorias/backlog.md`).


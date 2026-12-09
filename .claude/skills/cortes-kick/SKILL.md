---
name: cortes-kick
description: Rotina diária do longo de CORTES de lives da Kick para o YouTube Peça por Peça (aprovada pelo dono em 04/12). Escolhe sozinho os canais brasileiros sem +18, pega clipes de 60 s ou mais (era 90 até 07/12) (GTA 6 na frente, qualquer game), barra sexo e nudez explícitos, aposta com dinheiro real e ódio (insinuação, xingamento, cena madura de jogo e cassino/loot box DENTRO do jogo passam no corpo desde 05/12, V37/V38), põe a nossa camada (cartões "peça por peça", crédito, abertura e fecho na voz do dono), manda montar no PC e agenda às 12:00 do dia seguinte (fixo todo dia, V40). Use quando a rotina disparar ou o dono pedir um longo de cortes.
---


> **REDES PERMITIDAS (V45, dono 09/12/2026, permanente).** Corte de live (Kick ou qualquer streamer) **nunca** vai ao Instagram nem ao Facebook (teste de 08/12: IG 13 e FB 9 views contra ~1.400 e ~1.900 dos 3D). Até 29/12 (V44): nenhum corte em rede nenhuma. Se o dono religar depois de 29/12: primeiro 7 dias de teste, 1 corte por dia, **só TikTok**, fora dos horários fixos; depois relatório e decisão do dono. YouTube só se o dono decidir de novo. A trava `ferramentas/conferir_post.py` barra corte (kick.com, twitch.tv, crédito de streamer) com Instagram ou Facebook.

> **PAUSADA (V44, dono 08/12/2026, de 08/12 a 29/12; em 29/12 a sessão principal pergunta ao dono se mantém).** Nenhum corte da Kick vai ao YouTube: nem longo, nem Short. Não monte, não peça render e não agende nada desta skill. As rotinas "Longo de cortes da Kick (diário)" (trig_01FChA9xzzDu2fr6Ea9i2kSm) e "Lote de cortes do Gaules" (trig_01Y8Hog7MjPyfJcej21fRmSD) foram desligadas em 08/12 pela sessão principal. Os 7 cortes de 08 e 09/12 viraram rascunho no Metricool: **não apague nem publique**. A trava `ferramentas/conferir_post.py` barra post com YouTube que tenha "kick.com" até 29/12. O texto abaixo fica só como referência para quando o dono decidir.

# Longo de cortes da Kick (1 por dia, post FIXO às 12:00 de Cuiabá; V40, dono 06/12)

> **V40 (dono, 06/12/2026):** "O vídeo longo você pode colocar como fixo também todos os dias às 12 horas." O longo de cortes de lives de games sai **todo dia às 12:00** no YouTube (foi 13:00 de 05 a 06/12). Os **Shorts de cortes** saem às **14:00**, 18:00 e 21:00 (o das 12:00 foi para as 14:00). Às 10:00, 15:30 e 21:30 saem os Shorts de games. O dono vai mandar mais links de streamers para monitorar: some à lista da descoberta.

Modelo aprovado: `produto/youtube/longos/cortes-01/` (LEIA.md, longo.json, descricao.txt). Montagem: `ferramentas/montar_longo.py` no PC (tipo "longo" do `render_fila`).

> **V36 (dono, 05/12/2026): diretrizes do YouTube.** Toda pauta, título, capa, abertura e CTA destes longos (e dos Shorts de cortes do Gaules) seguem `produto/youtube/DIRETRIZES_CONTEUDO.md`. Na prática: abertura de ~15 s com **Promessa + Prova + Plano** ("4 momentos que o chat mais pediu: …"); **3 títulos e 3 capas** (G9, aprovado pelo dono em 05/12: título com o momento mais forte na frente; capa 1280x720 feita com `python3 ferramentas/capa_youtube.py <clipe.m3u8> <seg> "<até 4 palavras que completam o título>" <pasta>/capa_A.jpg --zoom <rosto/reação>`, idem B e C; a A vai como `videoThumbnailUrl` no agendamento) no LEIA.md (opção 1 vai ao ar, as outras para o "Testar e comparar", `GUIA_STUDIO.md` seção 8); antes de agendar, `python3 ferramentas/conferir_youtube.py --titulo "<título>" --video <final.mp4>` (bloqueia título > 100, silêncio ou tela preta no começo, tela preta no fim). Shorts do Gaules: a mesma trava com `--short` antes de agendar; corte que começa em silêncio é recortado para começar na 1ª fala ou risada.

> **V37 (dono, 05/12/2026): curadoria mais solta, embalagem limpa.** "Insinuação, xingamento pesado, cenas +18 de jogo pode passar, isso prende a atenção." Na versão que protege a monetização (YPP): **passa no corpo** insinuação, piada de duplo sentido, xingamento pesado e cena violenta ou madura de jogo (tiroteio, sangue, roupa curta/biquíni, flerte, beijo no GTA). **Continua fora:** nudez explícita, ato sexual mostrado (inclusive cena de sexo do GTA), aposta com dinheiro real (live de slots/bet, patrocínio, link ou código de casa de aposta na tela — V38 libera cassino e loot box dentro do jogo, como o cassino do GTA e pacote do FC), ódio ou ofensa a grupo (racismo, homofobia, piada com PcD) e canal +18 na Kick (`is_mature`). **Embalagem sem palavrão:** nada de palavrão nos primeiros 15 s (abertura e 1ª peça do longo; 1º segundo do Short), no título, na capa e na descrição. Trava: `conferir_youtube.py --titulo "<título>" --capa "<texto da capa>" --descricao <descricao.txt>` bloqueia palavrão. Vale também para os Shorts de cortes do Gaules.

## Passos
1. `git fetch origin claude/nifty-noether-jtt32a && git merge --no-edit FETCH_HEAD`.
2. `python3 ferramentas/kick_clipes.py descobrir` e depois `python3 ferramentas/kick_clipes.py escolher 40`. A descoberta soma canais em português, sem +18 e só de jogo; a escolha pega clipes de 60 s ou mais (era 90 até 07/12) do último mês, sem repetir os de `usados.json`.
3. **Delegue a curadoria a 1 subagente general-purpose** (economia de contexto), com o mesmo pedido que gerou o cortes-01:
   - Baixar, montar folha de contato de 8 quadros, OLHAR e transcrever.
   - Descartar (V37/V38): nudez explícita, ato sexual mostrado (inclusive cena de sexo do GTA), aposta com dinheiro real (slots/bet, patrocínio, link ou código de casa de aposta na tela; cassino e pacote DENTRO do jogo podem ficar), ódio ou ofensa a grupo (racismo, homofobia, piada com PcD), tela parada, menu e conversa sem jogo. **Pode ficar:** insinuação, duplo sentido, xingamento pesado e cena violenta ou madura de jogo (biquíni, flerte, beijo, tiroteio, sangue).
   - Embalagem limpa (V37): a abertura e a 1ª peça (primeiros 15 s) sem palavrão; a peça com xingamento não vai em 1º. Título, `titulo` dos cartões, capa e descricao.txt sem palavrão.
   - Montar de 4 a 8 peças de 60 a 180 s (dono 07/12; era 90 s), cortando só de 2 a 5 s mortos, com 8,5 a 11 min no total.
   - Cada peça leva titulo (≤ 28 caracteres), explica (≤ 140 caracteres, sem inventar), credito, "formato": "169", inicio, fim e abertura_em.
   - Abertura (~15 s, [excited], citando 3 momentos) e fecho (~11 s, [warmly]) na voz do dono: eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, generations_count 1, nunca repetir. O fecho pode reaproveitar o `outro.mp3` do cortes-01, copiando o arquivo.
   - Gerar longo.json, descricao.txt com os links kick.com e LEIA.md em `produto/youtube/longos/cortes-NN/`.
   - Fazer prévia com `PREVIA=1` e guardar a folha_previa.jpg; não deixar mp4 na pasta.
   - Atualizar usados.json e fazer commit e push.
   - Se não houver material bom para 8,5 min, avisar em vez de forçar.
4. Pedido ao PC: `render_fila/pendente/<data>_longo-cortes-NN.json` = `{"tipo": "longo", "pasta": "produto/youtube/longos/cortes-NN", "sessao": "youtube", "criado": "<UTC>Z"}`, commit e push.
5. Vigie com `python3 ferramentas/vigiar_render.py <id> --post <amanhã>T12:00`. Em ALERTA, avise o dono (PushNotification + 1 linha), repita a cada 30 min e continue esperando. Não renderizar na nuvem.
6. Quando ficar PRONTO, baixe a url, faça a folha e confira. Agende no Metricool, marca 8356514, só YouTube:
   - **Horário:** amanhã às 12:00 de Cuiabá (fixo, V40).
   - **youtubeData:** type "video", category GAMING, madeForKids false, isAiGeneratedContent true, privacy public.
   - **Título:** "Melhores momentos das lives: <2 destaques> e mais | Cortes #NN". **No máximo 100 caracteres**: o YouTube recusa título maior, como aconteceu no cortes 01 em 04/12.
   - **Título nunca em 1ª pessoa** (dono, 05/12, via sessão principal): o título narra o momento de fora ("DAVY JONES CHOROU NA LIVE"), nunca como se o streamer falasse ("CHOREI NA LIVE"). Vale também para os Shorts de cortes do Gaules.
   - **Descrição (dono 04/12, obrigatório):** a linha "Imagens usadas com autorização dos criadores." e o link de cada streamer que aparece (Kick e, se tiver, YouTube).
   - **Texto:** descricao.txt + os capítulos do pronto/<id>.json + a linha "▶ Mais peças: <link do longo de games mais recente>".
   - **Capa e comentário:** videoCoverMilliseconds 17500 e firstCommentText pedindo inscrição.
   - **Antes:** confira se não há outro post do YouTube às 12:00 (getScheduledPosts). Os Shorts de cortes ficam às 14:00, 18:00 e 21:00.
7. Faça a linha em `produto/youtube/historico.md` (seção Cortes), commit e push, e mande ao dono 3 linhas (link/horário e destaques).

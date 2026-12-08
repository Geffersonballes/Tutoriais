---
name: games-fase-por-fase
description: Rotina da série 2 "Fase por Fase" no TikTok geffersonballes1 + YouTube Shorts — vídeos 3D de 60 a 80 s sobre games (e outro assunto só se estiver mais quente), escolhidos pelo que está com mais engajamento. Hoje (decisões do dono 25–26/11): marca Metricool 8356514, TikTok + YouTube Shorts + Facebook Reel + Instagram Reel. Use para produzir e agendar um vídeo da série 2 ou quando o usuário pedir um vídeo de games/tendência.
---
# Série 2 — Fase por Fase

> **V34 (dono, 04/12/2026): SÓ GAMES em todas as redes** (TikTok, YouTube Shorts, Facebook, Instagram e Kwai). A guerra está pausada. Esta skill é hoje a única série da sessão principal. Método do canal (outlier, título e capa antes, 1º segundo, lição do vídeo): seção **MÉTODO DO CANAL (V34)** no fim. **Ritmo atual (V38, dono 06/12): GRADE FIXA de 3 vídeos por dia às 10:00, 15:30 e 21:30 (V40; era 13:00), todos feitos no lote de sábado (V39; 21 por semana, render no PC sábado à noite, agenda ao dono domingo de manhã); extras (notícia, viral, longo, corte) entram além da grade em horário livre** — seção **GRADE FIXA (V38)** no fim (vale acima da V35 e dos horários antigos). **V44 (dono 08/12, de 09 a 29/12): YouTube à parte — Shorts só às 12:00 e 18:00 em post só de YouTube, longos 3D de games qua e dom às 19:00, nada de cortes da Kick** (topo da GRADE FIXA).

Mesmo pipeline da skill `tiktok-peca-por-peca` (leia-a: máquina, narração, Blender, composição, QC,
Picsart, Metricool), com estas diferenças. Configuração em `serie-games/config.md`.

## 1. Pauta — `cacador-de-tendencias`
Antes da pauta, leia o TOP 5 de `radar_viral/<data de hoje>.md` (se existir) e prefira um tema dele quando couber no radar da série. (radar viral, 29/11; pedido direto do dono e notícia urgente continuam na frente.)

**PAUTA SOZINHA (V31, dono 30/11: "Para vídeos, pegar o que é viral e fazer").** As rotinas A, B e C escolhem a pauta sem pedir licença ao dono:
1. o TOP do `radar_viral/<data de hoje>.md` que cabe nos nossos temas (games); na A, o TOP de notícia de games;
2. se ele já foi feito ou está na fila, o próximo do TOP 5;
3. sem radar do dia: o fluxo de sempre (`noticias-games` na A, `cacador-de-tendencias` na B e na C).
Antes de fechar o tema, rode `python3 ferramentas/pauta_repetida.py "<tema>"` (aviso de tema dos últimos 14 dias ou na fila) e confira `serie-games/historico.md` e `serie-games/producao/`. Pedido direto do dono continua na frente. Copie só o tema e a estrutura do viral, nunca o vídeo, a arte ou o personagem de ninguém. Os portões não mudam: fatos em 2 fontes (veto do `verificador-de-fatos`), conformidade, formato novo ao dono (V28), TikTok nos 3 horários da grade (V24 venceu em 06/12), render final só no PC, voz do dono com 1 geração e nada pago sem o ok.
Rode o agente (ele dispara `tendencias-games`, `tendencias-plataformas` e `analista-de-desempenho`).
Escolha a pauta de maior nota que ainda não está em `serie-games/historico.md`. Prefira ângulos de
mecanismo: custo, tecnologia, economia, bastidores, recordes ("Por que GTA 6 custou tanto?",
"Como um jogo chega a 99 de nota?"). Evite spoiler de história (se inevitável, aviso na capa).

## 2. Checagem e roteiro
`verificador-de-fatos` ⛔ (2 fontes por número; o que for de fonte única vira "segundo X" ou sai),
`roteirista` com 6–8 blocos, 150–200 palavras (60–80 s), `critico-de-retencao`, `revisor-de-portugues`,
`revisor-de-conformidade` ⛔ com as regras de games: sem arte/personagem/logotipo de jogo, sem gameplay,
sem incentivo a pirataria ou builds vazadas, sem apostas/loot box como promoção.
**Roteiro magnético (V33, dono 02/12):** o `roteirista` escreve pelo método (gancho ≤ 12 palavras com número checado, pergunta
ou falsa resposta → virada; loop aberto com a palavra buscada; re-hook a cada 8–12 s; payoff; CTA em pergunta), o
`critico-de-retencao` dá nota 0–10 em 7 critérios (segue com gancho ≥ 8, nenhum < 7 e média ≥ 8; até 2 rodadas) e, se o
gancho ficar < 8, o `doutor-de-gancho` traz 3 versões. Etiquetas do ElevenLabs no gancho e nas viradas. Antes da voz:
`python3 ferramentas/conferir_gancho.py serie-games/producao/<pasta>/narracao_tts.txt --serie games` (só aviso) e notas no `status.md`.

## Estilo visual C — cartoon 3D com o mascote Pixel (desde 23/11)
- Use `tiktok-geopolitica/motor/cartoon.py`: `pixel()` (mascote ORIGINAL: moletom laranja, fone verde-limão,
  cabelo escuro; gestos `acenar`, `apontar`, `comemorar`, `pensar`, `espanto`, `respirar`) e `modo_cartoon()`
  no lugar de `modo_realista()` (céu em degradê, cores vivas, quinas arredondadas, sem desfoque).
  Exemplo mínimo: `motor/exemplo_cartoon.py`; referência: `assets/estilo/referencia_C_pixel.jpg`.
- Linguagem de câmera do formato "Como funciona": o Pixel em primeiro plano reage/explica em cada bloco
  (gesto no verbo principal), cenas FECHADAS (quarto gamer, servidor, estádio, mapa em miniatura) e cortes a
  cada bloco. Mostre o mecanismo em objetos simples e coloridos.
- Prévias na nuvem: `samples=8`, 540×960, `preview` ou PCT≤50 (PASSO=2 sozinho não conta). O vídeo final é renderizado SÓ no PC
  (1080×1920, 30 fps), pela fila `render_fila/` — ver RENDER NO PC.
- Proibido copiar personagem, nome ou cenário de outros canais (ex.: o canal de referência tem um mascote
  próprio de camiseta amarela e boné — o Pixel NÃO pode se parecer com ele) e de jogos.

**⚠ V43 (dono, 07/12): a partir do lote de 12/12 não há mais layout "pixel" em tela cheia; todo vídeo é tela dividida 65/35 (seção TELA DIVIDIDA). A regra de texto sem repetição abaixo segue valendo para a cena 3D.**
**Formato "só o Pixel" em tela cheia (sem fundo oficial) — texto sem repetição (QC 07/12, dono aprovou a melhoria):**
o lote de 06/12 (Fortnite, EA FC, Free Fire, speedrun, Roblox, preço de jogo) saiu com a mesma frase 2 ou 3 vezes na
tela (rótulo do compor + texto 3D do título na parede + texto 3D da frase em cima do Pixel) e a legenda caindo em cima
do Pixel. Daqui em diante, nesse formato:
- Quem escreve é o **compor**: rótulo (título da parte), pílula (o dado/a frase) e legenda. A **cena 3D só mostra objetos**;
  texto 3D só como etiqueta curta presa num objeto (até 12 caracteres: "R$ 350", "OUT 2025", "EPIC"), nunca título
  "PEÇA N" nem frase.
- No `grafismos.json`, `"layout": "pixel"`: rótulo a 20 % da altura, pílula a 28 % e legenda a 42 % (na parede vazia),
  e o Pixel e os objetos embaixo ficam limpos. `"posicoes": {"legenda", "rotulo", "pilula", "fontes"}` ajusta.
  Rótulo longo agora diminui sozinho para caber (não corta mais nas bordas).
- Antes de mandar ao PC: `python3 ferramentas/conferir_texto3d.py tiktok-geopolitica/motor/cena_<x>.py <pasta>/grafismos.json`
  tem de dar OK (exit 1 lista os textos a tirar da cena).

**Cartões de motion graphics (pedido do dono 07/12, referência de vídeo com janelas de app):** `"cartoes": [...]` no
`grafismos.json` põe por cima do vídeo cartões escuros com barra de título que entram subindo: `contador` (número que
corre até o valor), `lista` (checklist que marca ✓ no tempo de cada item), `janela` (linhas digitando), `barras`
(porcentagens que crescem) e `fluxo` (passos numerados ligados por linha). `"destaques": ["Steam", …]` mostra essas
palavras da legenda em itálico numa caixa azul de "seleção". Formato e exemplos no topo de
`tiktok-geopolitica/motor/cartoes.py`. Use 3 a 5 cartões por vídeo, nos números e listas do roteiro; no trecho de um
cartão, não use pílula. Só a estrutura da referência: desenho, cores e textos são nossos. **Aprovado pelo dono em 07/12 ("Aprovo")**: entra no lote sem nova aprovação de formato.

**Tela dividida 65/35 (dono 07/12, na sessão principal: tela dividida em todos os vídeos; depois de ver a 75/25: "deixa cobrindo só uns 60% da tela, 65% na verdade") — **APROVADA pelo dono em 07/12 ("Aprovado", na sessão principal, prévia corrigida)**; PADRÃO em 21 de 21 vídeos a partir do lote de 12/12:**
no `fundo_jogo.json`, `"layout": "dividida"`, `"proporcao_topo": 0.65` e `"tamanho": [1080, 1248]`. Em cima ficam as
imagens oficiais (prints 16:9 com `"encaixe": "caber"` e `"escala": 1.7` por trecho, para encher a altura). Embaixo
(1080x672) fica uma janela da cena 3D (`"cena_altura"`, padrão 1,5 × 672 = 1008 px), reduzida e com as laterais
preenchidas pela cena desfocada; `"cena_y_centro"` ~1400 põe o Pixel e o objeto na METADE DE CIMA da faixa, logo abaixo
da linha amarela (o rodapé fica sob a descrição e os botões do TikTok/Reels). Na cena nova, deixe os objetos perto do
Pixel (até ~2 m ao lado) para caberem na janela. Legenda, crédito e fontes ficam todos logo acima da linha amarela; não
use `"posicoes"` do layout antigo. A cena 3D não escreve título ("PEÇA/ATALHO N") nem frase, porque o título já aparece em cima e o texto 3D sairia cortado no topo da faixa: `ferramentas/conferir_texto3d.py` tem de dar OK também neste layout.
Sem `"proporcao_topo"`, nada muda. Exemplo: `serie-games/previas/2026-12-07_dividida_65-35/`. Com a tela dividida
como padrão em todos os jogos (Fortnite, EA FC, Free Fire e Roblox inclusive: press kit oficial ou imagem de licença
livre, nunca YouTube), o layout "pixel" em tela cheia sai de uso.

## Pautas: todos os jogos
Não só GTA: CS2, PUBG, Free Fire, Valorant, LoL, Minecraft, Roblox, Fortnite, EA FC, consoles, PC gamer.
Formato que mais rende no nicho: "Como ___ funciona?" (ex.: "Como o servidor sabe que seu tiro acertou?",
"Como a zona do battle royale decide onde fechar?", "Como o anti-cheat pega trapaceiro?", "Por que dá lag?",
"Como o matchmaking escolhe seu time?"). Notícia quente (lançamento, recorde) entra quando o radar der nota alta.

## 3–6. Narração, cena, composição, QC
Igual à série 1, pasta `serie-games/producao/AAAA-MM-DD_slug/`. Cena em
`tiktok-geopolitica/motor/cena_<slug>.py` usando `lowpoly.py` (cidade, carros, prédios, moedas, setas,
servidores, consoles genéricos sem marca). Prévias na nuvem (`preview` ou PCT≤50); render final SÓ no PC
(`render_fila/`, ver RENDER NO PC). A trava `ferramentas/bloquear_render_nuvem.py` barra o `range` completo na nuvem.
`grafismos.json` sempre com `"capa"` (título grande nos 1,3 s iniciais) e CTA do config.

## 7. Publicação
UM post no Metricool na marca **geffersonballes1, blogId `8356514`** (America/Cuiaba), horário do config
(V40: grade 10:00, 15:30 e 21:30; era 13:00 até 06/12), autoPublish true, providers **YouTube Shorts + Facebook Reel +
Instagram Reel** + **TikTok** (V42: teste TikTok 3/dia de 07 a 20/12 nos 3 horários da grade; a V24 terminou em 06/12 sem conclusão).
Declaração de IA em todas as redes: `tiktokData.isAigc` true, `youtubeData {type short, category GAMING,
madeForKids false, isAiGeneratedContent true, title "<título> #shorts"}`, `instagramData.isAiGenerated` true.
A trava `ferramentas/conferir_post.py` (hook) barra o agendamento fora dessas regras.
(Revogado em 25–26/11: a marca antiga 8049742 e "só tiktok + youtube". Regras vigentes: `docs/processos.md`, Parte 2.) Registre em `serie-games/historico.md`,
commit e push. Avise em português: tema, horário, link do Metricool e pendências.

**Hashtags:** siga `tiktok-geopolitica/hashtags.md` (30/11: 1ª linha = frase de busca; 4–6 hashtags: #games #gamer + 2–3 do tema + #pecaporpeca; sem #fyp #foryou #paravoce #viral #tiktokbrasil #shorts #reels — #shorts só no título do YouTube).

**Melhoria contínua (todo vídeo):** antes de montar a cena, pegue 1 item "aberto" de `melhorias/backlog.md`
que caiba no vídeo e implemente; no QC, anote no backlog todo defeito que não deu para corrigir agora.

**Capa no YouTube (canal verificado em 23/11):** no `createScheduledPost`, envie `"videoCoverMilliseconds": 600` no info (quadro com o título grande da capa). O TikTok pessoal ignora esse campo e usa o 1º quadro, que já é a capa.

## Pedido de like (obrigatório, decisão do dono 24/11)
O compor.py acrescenta sozinho, depois da narração, a fala "Gostou do conteúdo? Então deixa o seu like!" (nos games, gravada na voz do dono desde 25/11: ver VOZ, item 4) e a tela GOSTOU DO CONTEÚDO? / DEIXA O LIKE. Não desligue. No QC, confira que aparece no fim.

## Áudio (obrigatório desde 24/11)
O compor.py gera voz tratada + trilha original + efeitos (motor/audio.py). Escolha o clima no grafismos.json ("trilha": {"clima": "curioso|tenso|epico|divertido"}) conforme a emoção do tema. Todo aprendizado novo vai para produto/MANUAL_DA_AUTOMACAO.md.

## VOZ (decisão do dono, 25/11) — substitui qualquer regra antiga de "nunca ElevenLabs" nesta série
A narração dos vídeos de GAMES é a **voz clonada do dono** no ElevenLabs (plano Creator, pago pelo dono).
1. `mcp__ElevenLabs__creative_generate_speech` (carregar via ToolSearch): `model_id` "eleven_v4", `voice_id` "Dt3IFiwrxXdZMMFz4Ai0", `generations_count` 1. Nunca repita a chamada para "tentar de novo" (cada uma cobra). A trava `ferramentas/trava_elevenlabs.py` (hook) barra `generations_count` > 1 e o mesmo texto já gerado em 24 h; repetir só com o ok do dono na conversa (a mensagem da trava diz como liberar uma vez).
2. Prompt = narracao_tts.txt com etiquetas de emoção em inglês entre colchetes, com moderação: [surprised] no gancho, [curious] nas perguntas, [excited] nas revelações, [dramatically] no ponto alto, [mischievously] em viradas. Números por extenso como no roteiro.
3. `creative_get_flow_run_status` até all_completed → `curl` do content_url → narracao.mp3 → palavras.py + alinhar.py.
4. O "Gostou do conteúdo? Deixa o seu like!" já está gravado na voz do dono em produto/vozes/curtir_gefferson.mp3 e o compor.py usa sozinho. Não gere com edge-tts.
5. Orçamento: ~1.200 créditos por vídeo de games; o plano tem ~124 mil/mês (cabem os 3 vídeos/dia). Se a conta acusar falta de crédito, use Antonio (edge-tts) e avise o dono.

**MARCA E REDES (decisão do dono, 25/11 — vale acima do que estiver escrito antes):** agende na marca nova do Metricool `geffersonballes1`, **blogId `8356514`** (fuso America/Cuiaba). Não use mais a `ballestech` (8049742) — ela tem o mesmo TikTok e YouTube, e agendar nas duas duplicaria o post. Todo vídeo vai também para o **Facebook como Reel** (página Peça por Peça): acrescente `{"network":"facebook"}` em `providers` e `"facebookData": {"type": "REEL", "title": "<título curto>"}`. Hoje (29/11): games = YouTube + Facebook + Instagram, mais TikTok (V38/V40: nos 3 horários; o teste V24 de 13:00/21:30 venceu em 06/12); guerra = YouTube + Facebook + Instagram, sem TikTok. ("Guerra = TikTok + Facebook" revogado em 25/11 e 29/11.)

## VISUAL NÍVEL 2 (decisão do dono, 25/11)
O `modo_cartoon()` do cartoon.py já aplica sozinho o "nível 2": luz de contorno por trás, brilho suave + cor mais viva no compositor, contorno escuro de desenho em tudo (casca invertida com emissão pura e sem sombra) e fundo levemente desfocado no alvo da câmera. Custo: ~1,5× o tempo de render (≈30 s por quadro em vez de ≈20 s; um vídeo de 60 s leva ~3 h). Não desligue. `VISUAL=0` volta ao visual antigo só para depuração. Objetos criados DEPOIS de `modo_cartoon()` ficam sem contorno — chame-o no fim da cena, como hoje.

## KWAI (25/11)
Depois de agendar no Metricool, acrescente o vídeo à lista do Kwai no OneDrive, seguindo kwai/LEIA.md.

## INSTAGRAM (25/11)
Todo post na marca 8356514 inclui também {"network":"instagram"} (@pecaporpeca95) com "instagramData": {"type":"REEL","showReelOnFeed":true,"isAiGenerated":true}.

## VÍDEO DE NOTÍCIA DIÁRIO (decisão do dono, 25/11)
> **Revogado pela V38 (06/12):** as 15:30 viraram grade feita no lote; a notícia agora é EXTRA, só se houver notícia ou viral forte, em horário livre (rotina games A). O texto abaixo vale só para o "como" da pauta de notícia.

Todo dia, a rotina **games A (post 15:30)** é um vídeo de **NOTÍCIA de games** (prioridade GTA 6): antes da pauta, rode o agente `noticias-games` (Agent, subagent_type "noticias-games") e use a pauta de maior nota com 2 fontes (ou atribuída "segundo X" se fonte única). As rotinas B e C continuam com o `cacador-de-tendencias`. Pedidos diretos do dono têm prioridade sobre o radar.

## MARCA laycmballes (8357037) — NÃO USAR (decisão do dono, 26/11)
Não agende nada na marca laycmballes (blogId 8357037). A ordem anterior de postar lá foi cancelada pelo dono.

## MARCAS (decisão final do dono, 26/11)
Poste SOMENTE na marca **geffersonballes1 (8356514)**. NÃO use a ballestech (8049742), a laycmballes (8357037) nem a marca 4 (8368938). Futebol vai igual aos games: TikTok + YouTube Shorts (category SPORTS) + Facebook + Instagram na 8356514.

## ANTI-BORDA (26/11, alerta do Facebook "seu vídeo tem uma borda")
Céu liso no topo e chão liso embaixo pareciam tarjas de vídeo reaproveitado e limitaram a distribuição no Facebook.
O `compor.py` aplica sozinho a `anti_borda` (vinheta suave + grão fixo) em todo vídeo novo (games e guerra).
Vídeo já pronto/repost: `tiktok-geopolitica/motor/anti_borda_video.sh entrada.mp4 saida.mp4`.
Na cena, evite uma faixa de cor única de ponta a ponta no topo ou na base (céu com degradê/nuvens, chão com textura).

## RENDER NO PC DO DONO (decisão do dono, 28/11)
Todo render completo vai primeiro para a **fila do PC do dono** (GTX 1660 Super, 30 FPS reais, 1080x1920): siga `render_fila/LEIA.md` — commite a pasta pronta, crie `render_fila/pendente/<id>.json`, espere `render_fila/pronto/<id>.json` e agende com a `url`. Horários dos `.json` em UTC com "Z".

**Vigia (G1, 29/11):** enquanto espera, rode a cada ~5 min `python3 ferramentas/vigiar_render.py <id> --post <AAAA-MM-DDTHH:MM, horário de Cuiabá>`. Exit 0 = ESPERANDO / OK (progresso e previsão) / PRONTO. **Exit 2 = ALERTA:** avise o dono na hora (PushNotification, se houver, + uma linha na conversa) com o texto que o vigia imprime — vídeo, motivo e o que conferir no PC — e **continue esperando o PC**. Repita o aviso a cada 30 min enquanto o alerta durar. **Não renderize na nuvem** (a trava `ferramentas/bloquear_render_nuvem.py` barra o `range` completo).
Motivos de ALERTA: não pego em 20 min; mais de 6 h em `em_andamento/`; **sem batimento há mais de 30 min** (PC suspenso ou Blender travado); pouco tempo para o post; ou `status: erro`. Se o post não der tempo, adie-o para assim que o vídeo ficar pronto (+15 min) e avise o novo horário. Faça o QC do final.mp4 baixado da url antes de agendar.

(Revogado em 29/11: o "plano B na nuvem" de 28/11 — apagar o pedido, gravar `status: "plano_b"` e renderizar aqui com PASSO=2 — e o aviso de troca PC → nuvem. Hoje o render final é só no PC.)

## B-ROLL REAL E TRECHOS DO JOGO (decisão do dono, 29/11) — camada OPCIONAL
Para reforçar o gancho, o dono mandou misturar à animação do Pixel (1) vídeos/fotos REAIS do Pixabay e do
Unsplash e (2) TRECHOS OFICIAIS CURTOS do jogo, sabendo do risco de reivindicação de direitos.
**O Pixel continua o fio condutor:** o b-roll é tempero, não o prato.

**Quando usar:** gancho dos 2 primeiros segundos (pode ficar por baixo do título da capa) + 2 a 4 inserts de
1 a 3 s nos pontos de virada (número forte, comparação com o mundo real, nome do jogo). Nunca durante o
pedido de like nem por cima de uma cena em que o Pixel está explicando o mecanismo.

**Como ativar num vídeo novo** (antes do compor; o render 3D não muda — a fila do PC também serve):
1. Escreva `<pasta>/plano_broll.json` (`{"inserts": [{"de", "ate", "tipo": "video|foto", "fonte":
   "pixabay|unsplash|steam|arquivo", "termo" em INGLÊS ...}]}`; tempos em segundos ou `[seg, "palavra"]` como no
   grafismos.json). Exemplo completo no topo de `tiktok-geopolitica/motor/buscar_broll.py` e em
   `serie-games/producao/2026-11-28_cs2-major-suico/plano_broll.json`.
2. `python3 tiktok-geopolitica/motor/buscar_broll.py <pasta> <pasta>/plano_broll.json` → baixa para
   `<pasta>/broll/` (vídeo recortado em 1080x1920/30 fps SEM áudio; foto inteira) e grava `<pasta>/broll.json`
   (início/fim, arquivo, tipo, fonte, autor, licença, crédito, página). Fotos ganham Ken Burns leve no compor.
3. `compor.py` normal: se existir `broll.json`, os trechos entram por cima do 3D (fusão de 0,12 s; `"transicao": 0`
   = corte seco), e legenda karaokê, pílulas, rótulos, selo IA, marca e anti-borda continuam por cima.
   Sem `broll.json` a saída é idêntica à de antes. `BROLL=0` desliga; `COMPOR_SAIDA=x.mp4` grava noutro arquivo.
4. Cole `creditos_post` do broll.json na legenda do post (Unsplash exige; Pixabay é cortesia; oficial é obrigatório).

**Banco de imagens (Pixabay/Unsplash):** chaves `$PIXABAY_KEY` e `$UNSPLASH_KEY`; o script já pinga o
`download_location` do Unsplash, prefere vídeo vertical com 1080 de largura (senão corta o centro de um 4K),
descarta material gerado por IA/desenho e não repete clipe. **Pessoas:** evite rostos em primeiro plano (o filtro
por tags/descrição já pula "man, woman, face, portrait..."; `"pessoas": true` só se o rosto não aparecer de
frente); NUNCA rostos de atores, jogadores profissionais ou pessoas famosas. Mãos, teclado, plateia de longe, ok.

**Trechos oficiais do jogo — regras fixas:**
- cada trecho **≤ 3 s**, **no máximo ~8 s somados** por vídeo (o buscar_broll.py recusa acima disso);
- sempre com narração/comentário por cima — **nunca o áudio original** (o compor só usa a imagem);
- crédito na tela "Imagem: <Editora> (trailer oficial)" (automático, `credito_tela`) **e** na legenda do post;
- fontes **só oficiais**: página da loja Steam do jogo (trailers e prints enviados pela própria editora),
  site/newsroom/press kit da editora (Rockstar Newswire, Xbox Wire, PlayStation Blog, EA, Ubisoft...), canal oficial.
  Nada de vídeo de outro criador, review, gameplay de streamer, leak nem build vazada.
- **Como obter aqui (testado em 29/11):** `"fonte": "steam", "appid": <id>, "inicio": <s>` baixa só os blocos
  de 3 s do trailer oficial da página Steam (HLS 1080p, akamai) — funciona da nuvem; `"tipo": "foto",
  "screenshot": n` pega o print oficial 1920x1080 (vira Ken Burns). Jogo sem página Steam (ex.: GTA 6):
  print/wallpaper oficial baixado do site/newsroom da editora, ou o dono envia o arquivo do press kit/trailer →
  `"fonte": "arquivo", "arquivo": "...", "editora": "...", "oficial": true`.
  **YouTube: não baixar** (os termos do YouTube proíbem download fora do app e IP de nuvem costuma ser bloqueado);
  se o trailer só existir lá, use prints oficiais com Ken Burns ou peça o arquivo ao dono.
- **Risco (aceito pelo dono em 29/11):** material oficial NÃO tem licença para nós. Pode gerar reivindicação de
  Content ID no YouTube (anúncio/receita indo para a editora, bloqueio em países ou remoção), aviso de direitos no
  TikTok/Facebook/Instagram (vídeo silenciado, sem distribuição ou removido) e, em casos repetidos, strike na conta.
  Trechos curtos, comentados, sem o áudio original e com crédito REDUZEM o risco mas não o eliminam. Se um vídeo
  receber reivindicação: anote em `melhorias/backlog.md` (jogo, editora, rede, segundos usados) e, se repetir com
  a mesma editora, pare de usar material dela. O revisor-de-conformidade continua barrando arte/logotipo/personagem
  DENTRO das cenas 3D — a exceção vale só para estes inserts oficiais creditados.

## TESTE TIKTOK 3/DIA (V42, decisão do dono, 07/12 → 20/12) — VIGENTE
O TikTok entra nos **3 horários da grade** (V40: 10:00, 15:30 e 21:30), com `{"network":"tiktok"}` e `tiktokData.isAigc` true. **Critério:** mediana ≥ 300 views e nenhum vídeo abaixo de 10 views → os 3 por dia ficam. Se voltarem vídeos com menos de 10 views → reduzir para 2 e investigar no TikTok Studio. **Voltar a 5 por dia está descartado.** Análise final em **21/12 às 09:37 (Cuiabá)**, rotina trig_01U11MeNH9EncQJuW8nGE5b1 (especialista-tiktok); quem decide é o dono.

### Histórico: teste TikTok 2/dia (V24, 29/11 → 06/12) — ENCERRADO sem conclusão, substituído pela V42
> Mediana subiu de 13 para 376 views por vídeo, mas views por dia caíram de 961 para 426; fatores de confusão (guerra saindo, 0 Shorts em 02 e 03/12, tela dividida, anúncios). O texto abaixo é só registro, não vale mais.
Por 7 dias (29/11 a 06/12) o TikTok recebe só **2 vídeos de GAMES por dia**: **games C (post 13:00)** e **games B (post 21:30)**. Na rotina **games A (15:30)**, tire `{"network":"tiktok"}` e o `tiktokData` do post (segue no YouTube, Facebook, Instagram e Kwai). **Guerra não vai ao TikTok.** Motivo: diagnóstico de 29/11 (melhorias/relatorios/2026-11-29_tiktok_algoritmo.md). Em 07/12 o especialista-tiktok compara e o dono decide.

## SÓ PC — SEM NUVEM (decisão do dono, 29/11 — vale acima de qualquer "plano B")
Render **somente** no PC do dono. Se o vigia der **ALERTA** (PC suspenso, Blender travado, não pego, erro): avise o dono na hora (PushNotification + linha na conversa) e **continue esperando** — **não renderize na nuvem**. Repita o aviso a cada 30 min. Se não der tempo para o horário do post, adie o post para assim que o vídeo ficar pronto (+15 min) e avise o novo horário.

## FORMATO "FUNDO DO JOGO" (decisão do dono, 29/11 — vale acima do limite de ≤3 s/≤8 s de material de terceiros)
Os vídeos de games usam como **fundo** imagens/trechos **oficiais do próprio assunto** (CS2 → Valve/Steam; GTA 6 → site e Newswire da Rockstar; PS5 → Sony), com o **Pixel num cartão pequeno à esquerda** e **crédito na tela**. **Nunca** usar trechos baixados do YouTube (os termos proíbem): só material dos sites oficiais. Os vídeos continuam indo para o YouTube Shorts normalmente. Liga sozinho no compor.py quando existir `fundo_jogo.json` na pasta (baixa por `url_fundo`). O dono aceitou o risco de Content ID. Continua proibido: material de criador/streamer de terceiros e qualquer coisa enganosa.
- **Padrão: encaixe inteiro** (objeto inteiro sobre fundo desfocado), Ken Burns suave; nada de cortar console/controle/personagem. No `fundo_jogo.json` use `"versao": 2` (encaixe "inteiro"; `"escala"` > 1 só se o objeto continuar inteiro; `"y"` para tirar o objeto de trás do cartão do Pixel, x 36–372 / y 690–1044). Ao refazer um fundo, troque o nome em `"saida"` (ex.: `fundo_v2.mp4`) para o PC não usar o cache antigo.
- **Prioridade (dono, 29/11 — "imagens da mesma resolução do celular"): material oficial já vertical** (9:16; 2:3/4:5 com corte mínimo); horizontal só em "inteiro" e no máximo ~25 % dos cortes. Onde achar (PS5/Sony): versões *mobile*/retrato das imagens do playstation.com (nomes `...-mobile-...` na gmedia; baixe com `?$native$` e confira a proporção), image blocks em retrato (personagens/produto em fundo branco), vídeos `...-mobile.mp4`; PORTRAIT_BANNER da PS Store tem logo grande (evitar). No json `"versao": 3`: `"encaixe": "cortar"` + `"recorte": [x0, y0, largura]` (janela 9:16 do print vertical, Ken Burns ≤ 5 %, `"parado"` se o objeto encosta na borda) ou `"encaixe": "estender"` (4:5/3:4 de fundo liso: imagem inteira e a cor da própria borda completando a tela, sem faixa desfocada). Exemplo: `serie-games/producao/2026-11-29_ps5-100-milhoes/fundo_jogo_v3.json`.
- **Opção (ainda NÃO é o padrão) — layout "dividida" (pedido do dono 29/11: "tela dividida")**: `"layout": "dividida"` no `fundo_jogo.json` → metade de cima 1080x960 = fundo oficial, metade de baixo 1080x960 = recorte da cena 3D do Pixel (`"cena_y_centro"`, px no quadro 1080x1920, padrão 1110 = janela 630–1590, do texto 3D do alto aos pés do Pixel; por trecho com `"cena_y": [{"de", "ate", "y"}]`), linha amarela de 4 px na emenda (`"linha"`, `"cor_linha"`), legenda logo acima da emenda, rótulo/pílula no alto da metade de cima, crédito no rodapé dela (some na capa e no like), sem cartão do Pixel; `"posicoes"` ajusta as alturas. O fundo de cima sai do `montar_fundo_jogo.py` com `"tamanho": [1080, 960]` e `"encaixe": "caber"` (objeto INTEIRO; `"corte": [x0, y0, x1, y1]` tira só o céu/degradê vazio dos prints mobile; `"fundo": "borda"` = cor lisa da borda para produto/personagem no branco; `"altura_max"` em "tratamento"). Sem `"layout"` nada muda (md5 conferido). Exemplo: `serie-games/producao/2026-11-29_ps5-100-milhoes/fundo_jogo.json` (v4) e `folha_contato_dividida.jpg`.

**Prévia x final (dono, 29/11):** prévias e testes para aprovação podem ser renderizados na nuvem em qualidade baixa; o final aprovado é sempre no PC.

**Aprovação do formato novo (dono, 29/11):** todo vídeo no formato "fundo do jogo" (ou outro layout novo, como a tela dividida) vai para o dono APROVAR antes de agendar — mande o vídeo (ou prévia) na conversa e espere o ok.

## TELA DIVIDIDA — PADRÃO DE TODOS OS VÍDEOS DE GAMES (V43, dono 07/12/2026) — vale acima do texto antigo
Dono: "Nós vamos manter a tela dividida em todos os vídeos, e eu acho que dá até para diminuir mais a tela do pixel e deixar a tela onde mostra fundos, onde passa os GIFs, imagens, até maior, cobrindo 75% da tela." Ajuste do mesmo dia: "deixa cobrindo só uns 60% da tela, 65% na verdade."
- O teste V29 (29/11 a 06/12) acabou e foi **adotado**. Tela dividida em **todos** os vídeos de games, em todas as redes.
- **Proporção nova: 65/35** (era 75/25): em cima, imagens, GIFs e vídeos **oficiais** do assunto, com **~65 % da altura (1080×1248)**; embaixo, a cena 3D do Pixel, com **~35 % (1080×672)**; **linha amarela** e **legenda** na emenda. Material de preferência vertical, objeto inteiro.
- **Acaba o layout "pixel" em tela cheia** (o formato "só o Pixel" acima não se usa mais a partir de 12/12). Jogo sem imagem oficial: material oficial de imprensa/press kit ou imagem de licença livre. **Nunca** nada baixado do YouTube.
- **Vale a partir do lote de sábado, 12/12.** Os 21 vídeos de 07 a 13/12 **não** são renderizados de novo.
- **Antes do lote de 12/12:** a sessão de games faz uma **prévia em baixa qualidade na nuvem** (V27) do novo 65/35 e manda ao dono aprovar. Só depois o lote usa a proporção nova.
- Técnica (`fundo_jogo.json` com `"layout": "dividida"`, `compor.py`, `montar_fundo_jogo.py`): ajuste da proporção é com a sessão de games. Texto antigo (29/11): metade de cima oficial, metade de baixo o Pixel; exemplo em serie-games/producao/2026-11-29_ps5-100-milhoes.

## MÉTODO DO CANAL (V34, dono 04/12 — relatórios "Como Crescer no YouTube" e "Efeito Outlier") — vale acima do texto antigo
O canal agora é de **um tema só: games**. O algoritmo precisa entender o público; nada de guerra, nem "só um".
1. **Pauta por outlier:** prefira o tema com maior **nota de outlier** no radar (views do vídeo ÷ média de views do canal que postou; ≥ 5x = ideia validada). Copie só a ideia e a embalagem (tema, tipo de título, tipo de capa), nunca o vídeo.
2. **Título e capa ANTES do roteiro:** escreva 3 opções de título + capa (texto curto da capa e a imagem do 1º quadro) e escolha uma no `status.md` ("título/capa: opção X, porque…"). O roteiro nasce para cumprir essa promessa; promessa honesta, respondida no vídeo.
3. **1º segundo:** proibido silêncio ou tela parada no 1º segundo (a voz e o movimento começam no quadro 0; o 1º quadro mostra a promessa do título). **Fim seco:** proibida despedida arrastada; o payoff, o CTA em pergunta e o like curto, e acabou.
4. **Pequenas missões:** cada elo é uma recompensa (número, revelação, virada) e o fim pode voltar à 1ª frase (looping) para puxar o replay.
5. **Lição do vídeo (consistência inteligente):** no **3º dia** depois do post, anote em `serie-games/historico.md`, seção "Resultado ao 3º dia", as views, a % que continuou assistindo (depois dos primeiros segundos), a % de conclusão e **1 lição** ("repetir: …" ou "evitar: …"). Sem dado na rede: "sem dados", nunca chute. Antes de escolher a pauta, leia as 5 últimas lições.
6. **Shorts testados em bolha:** os primeiros 300–2.000 views dizem se o vídeo foi bem. O que olhar: retenção dos 1ºs segundos, conclusão, replay e cliques no perfil. Não apague nem reposte por causa dos primeiros números (fala com o dono antes).

## GRADE FIXA (V38, dono 06/12/2026; horários da V40) — vale acima da V35 e dos horários antigos
> **V44 (dono, 08/12/2026; TEMPORÁRIA de 09/12 a 29/12 — em 29/12 a sessão principal pergunta ao dono se mantém). Vale acima da V38/V40 no YouTube:**
> - **YouTube Shorts: só 2 por dia, às 12:00 e às 18:00** (Cuiabá). Cada Short do YouTube é um **post SÓ de YouTube** no Metricool (marca 8356514), separado do post de TikTok/Facebook/Instagram. Os posts das 10:00, 15:30 e 21:30 saem **sem YouTube**.
> - **YouTube longos: 2 longos 3D de games por semana, toda QUARTA e todo DOMINGO às 19:00.** Próximos: 09/12 (já agendado, "Como despistar a polícia no GTA 6…"), 13/12, 16/12, 20/12, 23/12 e 27/12. Produção pela sessão de games; render final só no PC (V13). De 10 a 12/12 não há longo. Não há mais longo por dia nem longo de cortes.
> - **Cortes da Kick: nenhum no YouTube** (nem longo, nem Short). Skill `cortes-kick` pausada.
> - **TikTok, Facebook e Instagram não mudam:** 10:00, 15:30 e 21:30 (teste TikTok V42 segue até 20/12). Kwai segue parado. Exceção de 08/12: os Shorts do YouTube das 15:30 e 21:30 saíram como estavam.
> - **Extras:** só em horário livre, a pelo menos 1 h de 12:00 e 18:00 (YouTube), de 19:00 nas quartas e domingos e de 10:00, 15:30 e 21:30.
> - **Trava:** `ferramentas/conferir_post.py` (regras_post.json → `grade_youtube`) barra, de 09/12 a 29/12, Short do YouTube fora de 12:00/18:00 ou junto com outra rede, longo (`youtubeData.type` "video") fora de 19:00 de quarta/domingo e post com YouTube que tenha "kick.com" no texto.
> - **Suspenso até 29/12 (não apagado):** abaixo, as partes de YouTube da V38/V40 (YouTube nos posts de 10:00/15:30/21:30, longo de cortes às 12:00, Shorts de cortes às 14:00, 18:00 e 21:00).
> **V40 (dono, 06/12): a grade é 10:00, 15:30 e 21:30.** O fixo das 13:00 foi para as **10:00**, o melhor horário da manhã medido no Metricool em 06/12 (TikTok, YouTube e Facebook deram 10:00 em 07 a 13/12; Instagram sem dado, usa o do Facebook) → 10:00 em todas as redes, num post só. As 12:00 são do **longo de cortes** (fixo todo dia no YouTube) e os Shorts de cortes saem às **14:00**, 18:00 e 21:00. Onde abaixo estiver 13:00 para games, leia 10:00.
Dono: "já deixa fixo os das 13, das 15h30 e das 21h30 ... todos os dias. Aí depois, se tiver coisa viral, se tiver algum longa ou algum corte específico, a gente encaixa durante o dia."
- **3 vídeos curtos de games por dia, às 10:00, 15:30 e 21:30** (V40; era 13:00), em TikTok, YouTube Shorts, Facebook, Instagram e Kwai. **Todos feitos e agendados com antecedência no lote**; nada fica para o próprio dia.
- **Lote de SÁBADO** (V39, dono 06/12; rotina trig_01PNQfb4bgCF7rYwbYbQwYao, sábado 13:47 Cuiabá, 1º disparo 12/12; antes era domingo): **21 vídeos**, 3 por dia, de segunda a domingo da semana seguinte. Temas que não envelhecem; mesmos portões (fatos ⛔, conformidade ⛔, QC ⛔), método do canal (V34) e `pauta_repetida.py` (também entre os 21).
- **Voz do dono no ElevenLabs liberada no lote:** 1 geração por vídeo (`trava_elevenlabs.py`), ~21 por semana. Sem crédito → Antonio e aviso ao dono.
- **Passo 0 do lote: saldo do ElevenLabs ANTES da 1ª voz (G12, dono 07/12).** No começo do lote de sábado, antes de gerar qualquer narração:
  1. leia o saldo com a ferramenta do conector ElevenLabs `account_get_usage` (consulta grátis; não gera nada). Se a ferramenta não existir na sessão, use outra consulta grátis de assinatura/uso do mesmo conector; sem nenhuma, escreva "saldo: sem registro" e avise o dono antes da 1ª voz;
  2. grave no topo do arquivo do lote `serie-games/lote/<data do sábado>.md` a linha `Saldo ElevenLabs (<AAAA-MM-DD HH:MM> UTC): <créditos> créditos; necessário ~<nº de vídeos com voz × 1.350> + 15 mil de reserva`;
  3. se o saldo estiver **abaixo de ~43 mil créditos** (21 vídeos × ~1.350 + 15 mil de reserva; com menos vídeos, nº × 1.350 + 15 mil), **avise o dono antes de gerar qualquer voz** (PushNotification, se existir, e uma linha na conversa) com o saldo, o necessário e as opções: menos vídeos com a voz do dono (o resto no Antonio, avisado), ou recarga (paga: só com o "ok" dele). **Espere o ok** para gerar a 1ª voz; o resto do lote (pauta, checagem, roteiro, cena) segue enquanto isso; **Exceção do lote de 12/12 (dono, 07/12, "Confirmo" na conversa de games):** segue com as 21 vozes mesmo abaixo de 43 mil; se os créditos acabarem no meio, para na hora (sem tentar de novo nem trocar de voz) e avisa o dono e a sessão principal quantos vídeos ficaram sem voz;
  4. abaixo de 15 mil no meio do lote: pare a voz do dono e avise (regra de sempre).
- **Status fecha sozinho (G11, dono 07/12):** depois de cada `createScheduledPost`/`updateScheduledPost` na marca 8356514, o hook `ferramentas/fechar_status.py` marca o agendamento no `status.md` da pasta (post, data, hora UTC, redes, flags de IA), achando a pasta pelo `legenda_post.txt` (use o texto do post igual a ele) ou pelo `YouTube: "<título>"` do status. Se o hook avisar que não achou a pasta, rode à mão: `python3 ferramentas/fechar_status.py serie-games/producao/<pasta> <post_id> <AAAA-MM-DDTHH:MM> --redes youtube,tiktok,facebook,instagram --flags isAigc,isAiGeneratedContent,isAiGenerated`. Faça commit do `status.md` junto com o `historico.md`. A trava `conferir_post.py` também barra título do YouTube > 100 caracteres e YouTube sem `isAiGeneratedContent` true (mesmo em post só de YouTube).
- **Primeira semana:** 07 a 13/12 (21 vídeos), em produção na sessão de games em 06/12.
- **Render no sábado à noite (V39):** os 21 entram na fila do PC no sábado e renderizam à noite, com o vigia; tudo agendado até domingo de manhã.
- **Agenda da semana no domingo de manhã (V39):** a rotina trig_01UGdHrCgqFEVHzKCJHEmzXX (domingo 08:41 Cuiabá, sessão principal) manda ao dono a agenda da semana: grade fixa (dia, horário, tema, status), extras e o que falta.
- **EXTRAS** (notícia quente, viral, longo, corte especial) entram **além da grade**, em **qualquer horário livre**, com pelo menos **1 h de distância de um fixo** (V39, dono 06/12: "entre esses horários, ou quando encaixar, ou quando fizer o vídeo pode encaixar como extra"); 10:00 deixou de ser sugestão (V40, é fixo de games). Ocupados (V40): 10:00, 15:30 e 21:30 (games), 12:00 (longo de cortes no YouTube), 14:00, 18:00 e 21:00 (Shorts de cortes no YouTube) e 19:00 (longo de games, quando houver).
- **Rotinas:** games B (trig_019Dj1iP7KxmuWYRRezRHADJ) e C (trig_01XSTsAnnMWqY1SL29isk5zt) **desligadas em 06/12** (não apagadas). Games A (trig_01HoqBXzWXKuSLPGyJsvMZZS) vira **rotina de extra**: só posta se houver notícia ou viral forte, em horário livre. A notícia diária fixa das 15:30 (V35) deixou de existir.
- **TikTok:** teste V42 (07 a 20/12): entra nos 3 horários (10:00, 15:30 e 21:30); análise em 21/12 09:37 (trig_01U11MeNH9EncQJuW8nGE5b1). A V24 terminou em 06/12 sem conclusão.
- Render final só no PC (V13), com o vigia; post que não ficar pronto é adiado e o dono avisado. Registre os 21 no `serie-games/historico.md` e no `kwai/fila.json`.

## LOTE SEMANAL (V35, dono 04/12) — SUBSTITUÍDO pela GRADE FIXA (V38) acima; fica só como histórico
- **2 vídeos de games por dia:** 1 do lote às **21:30** + 1 notícia quente às **15:30** (dono, 05/12: 13:00 é do longo de cortes no YouTube).
- **Domingo = dia do lote** (rotina trig_01PNQfb4bgCF7rYwbYbQwYao, domingo 08:23 Cuiabá, sessão de games): produz **7 vídeos com temas que não envelhecem** (mecanismo, bastidores, recordes, "como funciona"; nada que dependa de notícia da semana), um para cada dia de **segunda a domingo da semana seguinte**, todos agendados às **21:30**. Cada vídeo passa pelos mesmos portões (fatos ⛔, conformidade ⛔, QC ⛔), pelo método do canal (V34) e pela pauta sem repetir (`pauta_repetida.py`, também entre os 7).
- **Notícia quente diária:** segue na rotina A, às **15:30** (decisão do dono em 05/12; não vai mais para as 13:00, porque no YouTube 12h, 13h, 18h e 21h são dos cortes).
- **Rotinas B e C saem:** o lembrete trig_01Dr6G94rVr6tzzhiVgRM1hv as desliga em 06/12 às 12:00, **só se o lote tiver agendado os posts** (quem cuida das rotinas é a sessão principal).
- **Voz do dono no ElevenLabs liberada no lote** (dono, 04/12): 1 geração por vídeo, nunca repetir a chamada (`trava_elevenlabs.py`); cerca de **14 por semana** contando a notícia. Sem crédito → Antonio e aviso ao dono.
- **Render final só no PC** (V13): os 7 do lote entram na fila do PC no domingo, com o vigia; prévia em qualidade baixa na nuvem pode (V27). Post que não ficar pronto é adiado e o dono avisado.
- Registre os 7 no `serie-games/historico.md` (data e hora do post) e no `kwai/fila.json`.

## DIRETRIZES DO YOUTUBE (V36, dono 05/12/2026) — vale acima do texto antigo
Checklist: `produto/youtube/DIRETRIZES_CONTEUDO.md` (5 critérios). No que muda esta rotina: (1) a prova da pauta (radar/outlier, pico ou perene) vai em 1 linha no `status.md`; (2) as 3 opções de título + capa do MÉTODO DO CANAL ficam no `status.md` para o "Testar e comparar" do Studio (`GUIA_STUDIO.md` seção 8) e o título do YouTube tem ≤ 70 caracteres com o `#shorts`; (3) antes de agendar, `python3 ferramentas/conferir_youtube.py --titulo "<título do YouTube>" --video <final.mp4> --short` passa (bloqueia título > 100, silêncio ou tela preta no começo e tela preta no fim); (5) CTA leva ao próximo vídeo do mesmo tema ("Vídeo relacionado").

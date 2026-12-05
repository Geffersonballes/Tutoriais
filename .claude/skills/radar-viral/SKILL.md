---
name: radar-viral
description: Radar diário de virais e "engenharia reversa" de vídeo viral para as séries Peça por Peça (games, guerra, tecnologia). Busca sozinho no YouTube os vídeos da semana com mais views nos nossos temas, escolhe o top 5 de pautas e de formatos e salva em radar_viral/. Quando o dono mandar o ARQUIVO de um vídeo que bombou, desmonta gancho, ritmo, cortes, cores e CTA numa ficha de estilo reutilizável. Use todo dia às 07:30 (rotina) e quando o dono disser "olha esse viral", "faz igual a esse", "o que está bombando".
---

# Radar viral + desmontar viral

> **V34 (dono, 04/12/2026): temas só GAMES.** A guerra saiu do radar (série pausada): o `radar_viral.py` não busca mais guerra e o TOP 5 só traz games (tecnologia entra só quando o tema é de games: console, placa, preço de jogo). Cada item do TOP 5 leva a **nota de outlier** (ver passo 5).

> **V36 (dono, 05/12/2026): diretrizes do YouTube** (`produto/youtube/DIRETRIZES_CONTEUDO.md`, critério 1). Cada item do TOP 5 diz também: **pico ou perene** (segue dando view depois de 48 h?), se **traz o mesmo espectador** do canal (fora do nicho = descarta, mesmo com hype) e a promessa em palavras simples, sem termo técnico. Para a pauta, prefira misturar 1 pico com perenes.

Pedido do dono (29/11): "precisamos bombar e viralizar também". Regra de sempre: copiar **só a estrutura**. Nunca usar imagem, trecho, voz, personagem, logo ou texto de outro canal. **Não baixar vídeo de terceiros** do YouTube ou do TikTok (fere as regras das plataformas). Só se lê o que é público na página. A análise por dentro é feita só em arquivo que o dono mandou.

## A. Radar diário (07:30)
1. `git fetch origin claude/nifty-noether-jtt32a && git merge --no-edit FETCH_HEAD`
2. `python3 ferramentas/radar_viral.py` → `radar_viral/AAAA-MM-DD.{json,md}` (YouTube, semana, por views; mínimo de 1 mi em games, 300 mil em guerra e 500 mil em tecnologia; lives fora).
3. TikTok: 1 a 2 buscas na web ("TikTok Creative Center trending hashtags Brasil", "trending TikTok Brasil hoje") só pelos temas e hashtags em alta. O Creative Center bloqueia acesso automático.
4. Leia a lista e descarte o que não serve de molde: lives, trailer oficial, clipe de música, assunto fora dos nossos temas.
5. Escreva no topo do .md o **TOP 5 DO DIA**. Para cada item:
   - tema/pauta;
   - por que está bombando (views por dia, padrão do título e da capa);
   - a nossa versão "peça por peça" (pergunta-gancho no formato "Por que…?", "Como…?");
   - a série: games (V34: só games);
   - **nota de outlier** = views do vídeo ÷ média de views do canal que postou (média dos últimos vídeos públicos da página do canal; sem dado, "sem dado"). **Priorize ≥ 5x**: é a ideia que já provou que funciona fora do público do canal. Copie só a ideia e a embalagem;
   - nota de 0 a 10 (outlier + nº de virais com o mesmo tema + encaixe no canal + dá para checar em 2 fontes). O TOP sai em ordem de nota, com o outlier desempatando.
6. Padrões de formato que se repetem em 3 ou mais virais (título, duração, gancho) vão para `radar_viral/padroes.md`, com data.
7. Faça commit e push. Mande à sessão principal (session_01DxZEAGsFhNPqFvLAMQCk6V) 1 linha com os 2 melhores temas.
8. As sessões de games e de guerra leem o TOP 5 do dia antes de escolher a pauta. Pedido direto do dono e notícia urgente continuam na frente.
9. **V31 (dono, 30/11): as rotinas escolhem SOZINHAS** o TOP do dia nos nossos temas (já feito ou na fila → o próximo; sem radar → caçadores), sem pedir licença ao dono. Por isso o TOP 5 precisa vir em ordem, com a série certa e a nota. Tema repetido nos últimos 14 dias: `python3 ferramentas/pauta_repetida.py "<tema>"`.

## B. Desmontar um viral (o dono mandou o arquivo)
1. `python3 ferramentas/desmontar_viral.py <arquivo> <nome-do-estilo>` → `referencias/estilos/<nome>/` (ficha.md, folha.jpg, transcricao.txt). Mede duração, gancho falado de 0 a 3 s, palavras por segundo, cortes por minuto, paleta e LUFS.
2. Abra a folha.jpg e preencha a "Leitura visual" (blocos de ~3 s, texto na tela, câmera, CTA) e "Como aplicar nas nossas séries" (mudanças concretas no roteiro, no grafismos.json e no compor.py).
3. Mande ao dono um resumo de até 6 linhas. Formato ou layout novo só vai ao ar depois de ele aprovar (regra de 29/11).
4. Ficha aprovada = estilo salvo. Os próximos vídeos podem citar `estilo: <nome>` no grafismos.json/roteiro.

## Exemplo
`referencias/estilos/viralizei-engenharia-reversa/`: o vídeo "O Claude me fez viralizar em uma semana" (29 s, 3,5 palavras/s, 4 cortes, câmera 3D contínua, etiqueta de passo no topo, CTA "comenta VIRAL").

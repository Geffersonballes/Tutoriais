# Mural de mudanças

Uma entrada por mudança de processo, no formato `## AAAA-MM-DD — título`, com: o que é, no que ajuda e o que muda para
cada pessoa. A trava `python3 ferramentas/conferir_mural.py` falha se CLAUDE.md, os docs do fluxo, `.claude/agents/`,
`.claude/skills/` ou `ferramentas/` mudarem sem uma entrada nova aqui. No começo de cada sessão, o Claude lê este mural
e conta ao dono o que é novo.

## 2026-12-11 — Vídeos BALLES com área segura do Reels
- **O que é:** o dono viu na prévia do Instagram o cabeçalho embaixo do botão voltar e os cartões embaixo dos botões de curtir e comentar ("enquadre melhor o vídeo"). O `automacao-ia/motor/compor_balles.py` agora reduz o quadro para 84% e o encaixa 190 px abaixo do topo e longe da direita (`area_segura`, ligado por padrão; ESPEC `"seguro": False` desliga).
- **No que ajuda:** nada importante fica escondido atrás dos botões do Reels.
- **O que muda:** **Dono:** nada. **Sessão da Parte 1:** todo vídeo BALLES já sai enquadrado. **Sessão principal:** nada.

## 2026-12-11 — Regra 36: 1 vídeo de notícia por dia até 25/12
- **O que é:** o dono decidiu ("sim, faz 1 vídeo por dia até dia 25") reduzir as notícias de IA de 2 para 1 vídeo por dia (07:30) de 12/12 a 25/12, porque o saldo do ElevenLabs caiu para ~4 mil. O carrossel de quarta e sábado (12:15, 0 crédito) continua. Em 26/12 volta a regra 34 (2 por dia). A tarefa das 04:40 (trig_01JjDCLGBskNQdZs6hL23V1R) já foi atualizada; ela também passou a avisar em vez de produzir vídeo velho quando chegar atrasada.
- **No que ajuda:** a voz do dono dura até a renovação, sem comprar crédito.
- **O que muda:** **Dono:** posta 1 vídeo por dia (07:30) até 25/12. **Sessão da Parte 1:** produz só o "Video do dia". **Sessão principal (games):** o saldo dividido fica mais folgado.

## 2026-12-09 — V45: cortes de lives nunca no Instagram nem no Facebook; nenhum corte até 29/12
- **O que é:** decisão do dono ("Segue a sua recomendação") a partir do teste do corte Pé Grande (72 h: TikTok 420 views, Instagram 13, Facebook 9). (1) Corte de live (Kick ou qualquer streamer) nunca vai ao Instagram nem ao Facebook, para sempre. (2) Enquanto a V44 valer (até 29/12), nenhum corte em rede nenhuma. (3) Se os cortes voltarem depois de 29/12, primeiro 7 dias de teste com 1 corte por dia só no TikTok, fora dos horários fixos; depois relatório e decisão do dono. A trava `ferramentas/conferir_post.py` (bloco `cortes_lives` em `ferramentas/regras_post.json`) barra post com kick.com, twitch.tv ou crédito de streamer que tenha Instagram ou Facebook, e qualquer corte até 29/12.
- **No que ajuda:** os cortes não derrubam o alcance do Instagram e do Facebook, que vão bem com os vídeos 3D.
- **O que muda:** **Dono:** nada; em 29/12 decide se os cortes voltam (só TikTok, em teste). **Sessão principal:** não agenda corte nenhum até 29/12; depois, corte só no TikTok. **Claude do PC:** nada.

## 2026-12-08 — Capa 5c e marca BALLES TECH aprovadas pelo dono
- **O que é:** o dono aprovou ("vamos manter isso aí") a capa 5c (`capa_padrao()` em `automacao-ia/motor/capa_dono.py`) e o cabeçalho "BALLES TECH · NOTÍCIAS DE IA" em vídeos, capas e carrosséis. Frase única: "Segue pra ver as novidades de amanhã".
- **No que ajuda:** identidade fixa; acabam as trocas de capa.
- **O que muda:** **Sessão da Parte 1:** toda capa sai de `capa_padrao()`. Dono e sessão principal: nada muda.

## 2026-12-08 — Frase de seguir volta a ter "de amanhã"
- **O que é:** o dono pediu para manter "de amanhã": "Segue pra ver as novidades de amanhã" em tudo (fala, cartão, capa e legenda) (`compor_balles.py`, `capa_dono.py`, regra 35 e tarefa das 04:40 atualizadas).
- **No que ajuda:** cria a expectativa de voltar no dia seguinte.
- **O que muda:** **Sessão da Parte 1:** usa a frase nova. Dono e sessão principal: nada muda.

## 2026-12-08 — Regra 35: capa padrão com a foto do dono e nova frase de seguir
- **O que é:** o dono mandou 2 fotos e escolheu a capa 5c (foto redonda + título-pergunta + cartão do Instagram), gerada por `capa_padrao()` em `automacao-ia/motor/capa_dono.py`. A frase de seguir ficou "Segue pra ver as novidades de inteligência artificial de amanhã" (o dono manteve o "de amanhã": gera interesse em voltar todo dia). O cartão "segue" do fim dos vídeos já usa a foto do dono.
- **No que ajuda:** o rosto do dono em toda capa do perfil (autoridade) e uma frase sem o "IAs" difícil de pronunciar.
- **O que muda:** **Dono:** troca a capa do Reel pela capa enviada. **Sessão da Parte 1:** usa `capa_padrao()` e a nova frase. **Sessão principal:** nada muda.

## 2026-12-08 — Carrosséis 2 por semana e proposta "Âncora BALLES" (rosto do dono)
- **O que é:** o dono liberou os carrosséis informativos e quer aparecer com o rosto 2 vezes por semana, com autoridade e na identidade BALLES. A tarefa das 04:40 passa a fazer 1 carrossel informativo às quartas e sábados (12:15, 0 crédito). Proposta do formato com rosto e mockup em `automacao-ia/dono-na-camera/formato-ancora/`.
- **No que ajuda:** mais salvamentos (carrossel) e mais confiança e seguidores (rosto real), sem gastar crédito de voz.
- **O que muda:** **Dono:** aprova o formato Âncora e escolhe os 2 dias; grava 5 minutos por vídeo. **Sessão da Parte 1:** carrossel qua/sáb; edita os vídeos com rosto. **Sessão principal:** nada muda.

## 2026-12-08 — Regra 34: 2 vídeos por dia, só notícias de IA (consultoria suspensa)
- **O que é:** decisão do dono: a partir de 09/12, só 2 vídeos por dia (07:30 e 19:30), apenas notícias e novidades do mundo da IA. Sai a série "IA no seu negócio" e o CTA DIAGNÓSTICO; a regra 32 fica suspensa (a oferta e o guia de estudo ficam guardados). A tarefa das 04:40 foi atualizada. Continua a regra 33 (pronúncia, aviso de Brasil, frase final).
- **No que ajuda:** foco em autoridade com notícias e ~1.200 créditos por dia em vez de ~1.800: o saldo (~18 mil) chega perto da renovação (~25/12).
- **O que muda:** **Dono:** posta 2 vídeos por dia. **Sessão da Parte 1:** produz só 2 notícias por dia, sem CTA de negócio. **Sessão principal:** nada muda.

## 2026-12-08 — Regra 33: correções do dono nos vídeos de IA (CTA da consultoria, frase final, pronúncia, Brasil)
- **O que é:** o dono revisou os vídeos de 08/12 e pediu: (a) vídeo de dica/uso de IA sempre termina com o CTA DIAGNÓSTICO da consultoria; (b) frase final "Segue pra ver as três novidades sobre IAs de amanhã"; (c) "IAs" escrito "iás" no texto da voz (ela falava "ai-eis"); (d) dizer quando algo ainda não chegou ao Brasil. Os 3 vídeos de 08/12 foram refeitos (1.937 créditos) e a tarefa das 04:40 foi atualizada. Novo compositor genérico `automacao-ia/motor/compor_balles.py` (ESPEC em cena.py).
- **No que ajuda:** todo vídeo de dica vira porta de entrada da consultoria; menos retrabalho de pronúncia.
- **O que muda:** **Dono:** responde quem comentar DIAGNÓSTICO com o Direct pronto. **Sessão da Parte 1:** segue a regra 33 em todo vídeo. **Sessão principal:** nada muda.
## 2026-12-08 — V44: YouTube com grade própria (Shorts 12:00 e 18:00, longos qua/dom 19:00) e sem cortes da Kick, até 29/12
- **O que é:** regra temporária do dono (08/12 a 29/12; em 29/12 a sessão principal pergunta se mantém). Shorts do YouTube: 2 por dia, às 12:00 e 18:00, cada um num post só de YouTube (marca 8356514). Longos: 2 longos 3D de games por semana, quarta e domingo às 19:00 (09/12, 13/12, 16/12, 20/12, 23/12 e 27/12); de 10 a 12/12 sem longo; acabam o longo diário e o longo de cortes. Nenhum corte da Kick no YouTube: rotinas de cortes desligadas em 08/12 e os 7 cortes de 08 e 09/12 viraram rascunho (não apagar, não publicar). TikTok, Facebook e Instagram seguem às 10:00, 15:30 e 21:30; Kwai parado. As partes de YouTube da V38/V40 ficam suspensas (texto mantido).
- **No que ajuda:** o YouTube ganha horários próprios e foco em longos 3D de games, sem material de terceiros da Kick no canal.
- **Trava:** `ferramentas/conferir_post.py` (regras em `regras_post.json` → `grade_youtube`) barra, de 09/12 a 29/12, Short do YouTube fora de 12:00/18:00 ou junto com outra rede, longo fora de 19:00 de quarta/domingo e qualquer post com YouTube com "kick.com".
- **O que muda:** **Dono:** nada a fazer; em 29/12 responde se a regra fica. **Sessão principal:** agenda o Short do YouTube em post separado às 12:00 e 18:00, tira o YouTube dos posts de 10:00/15:30/21:30 a partir de 09/12 e cuida das rotinas. **Sessão de games:** produz os longos 3D de quarta e domingo (render final no PC). **Sessão de cortes:** parada até 29/12. **Claude do PC:** renderiza os longos 3D de games quando chegarem na fila.

## 2026-12-07 — Prévia do longo respeita o início da peça
- **O que é:** `ferramentas/montar_longo.py` com `PREVIA=1` agora usa 8 s a partir do `inicio` de cada peça (antes cortava em `min(fim, 8)`, que quebrava a prévia de peça com `inicio` maior que 8 s, como a peça 6 do cortes 05).
- **No que ajuda:** a prévia na nuvem funciona com qualquer corte de início.
- **O que muda:** nada no render final do PC. **Sessão de cortes:** pode usar `inicio` > 8 s sem ajustar nada para a prévia.

## 2026-12-07 — Longo de cortes: clipes de 60 s ou mais (era 90 s)
- **O que é:** decisão do dono em 07/12. O estoque de clipes de 90 s ou mais da Kick no último mês acabou: no cortes 05 só sobravam de 3 a 5 min aproveitáveis. Agora `kick_clipes.py` (MIN_DUR) e a skill `cortes-kick` aceitam clipes a partir de 60 s, e o longo passa a ter de 4 a 8 peças.
- **No que ajuda:** mantém um longo de cortes por dia às 12:00 sem forçar material ruim.
- **O que muda:** os longos ficam com mais peças e mais curtas. Os novos links de streamers que o dono mandar continuam somando estoque.

## 2026-12-07 — Games: lote de 12/12 segue com 21 vozes mesmo com saldo baixo
- **O que é:** o dono autorizou (sessão principal: "pode usar os créditos da Eleven Labs… vou aumentar o plano"; confirmado na conversa de games: "Confirmo") que o lote de sábado 12/12 gere as 21 vozes mesmo com o saldo abaixo de ~43 mil (hoje ~22,2 mil). Se os créditos acabarem no meio, a rotina para na hora, sem tentar de novo nem trocar de voz, e avisa quantos vídeos ficaram sem voz.
- **No que ajuda:** o lote não fica parado esperando resposta no sábado.
- **O que muda:** **Sessão de games:** só o lote de 12/12 (prompt da rotina LOTE e skill). Nos lotes seguintes volta a regra de avisar e esperar. **Outras sessões:** nada.

## 2026-12-07 — Regra 32: o conteúdo leva à consultoria de IA da Balles Tech
- **O que é:** direção do dono: os vídeos também mostram quais IAs servem para cada empresa ou pessoa e levam à consultoria de IA da Balles Tech. Novo negócio `automacao-ia/negocios/consultoria-ia/` (oferta em escada: diagnóstico grátis → Mapa de IA → implantação → acompanhamento; preços a definir pelo dono) com 4 séries de pautas. O Video 2 do dia (12:15) passa a ser "IA no seu negócio", com CTA DIAGNÓSTICO de 2 a 3 vezes por semana. A tarefa diária das 04:40 foi atualizada.
- **No que ajuda:** a audiência de notícias vira cliente da Balles Tech, sem perder o alcance.
- **O que muda:** **Dono:** responde quem comentar DIAGNÓSTICO com o Direct pronto, traz as respostas e define os preços do Mapa de IA e do acompanhamento. **Sessão da Parte 1:** 1 vídeo por dia da série "IA no seu negócio". **Sessão principal:** nada muda.

## 2026-12-07 — V43 ajustada: tela dividida 65/35 (era 75/25)
- **O que é:** o dono ajustou a V43: "deixa cobrindo só uns 60% da tela, 65% na verdade." Imagens oficiais em cima com ~65 % (1080×1248); Pixel embaixo com ~35 % (1080×672). O resto da V43 não muda.
- **No que ajuda:** mais espaço para o Pixel sem perder o destaque do assunto.
- **O que muda:** **Dono:** aprova a prévia em baixa já no 65/35. **Sessão de games:** usa 1248/672 no `compor.py`/`montar_fundo_jogo.py` e na prévia. **Sessão principal e Claude do PC:** nada muda.

## 2026-12-07 — V43: tela dividida em todos os vídeos de games, 75/25 (V29 adotada)
- **O que é:** o dono decidiu: "Nós vamos manter a tela dividida em todos os vídeos ... cobrindo 75% da tela." A tela dividida vira o padrão dos games: imagens, GIFs e vídeos oficiais em cima (~75 % da altura), cena 3D do Pixel embaixo (~25 %), linha amarela e legenda na emenda. Acaba o layout "pixel" em tela cheia; jogo sem imagem oficial usa press kit oficial ou licença livre, nunca nada do YouTube. Vale a partir do lote de sábado, 12/12; os 21 vídeos de 07 a 13/12 não são refeitos. O teste V29 está encerrado e adotado.
- **No que ajuda:** um formato só, sem escolher layout por vídeo; mais tela para o assunto, que é o que prende o olho.
- **O que muda:** **Dono:** aprova a prévia em baixa do 75/25 antes do lote de 12/12. **Sessão de games:** faz a prévia na nuvem (V27), ajusta a proporção no `compor.py`/`montar_fundo_jogo.py` e usa `"layout": "dividida"` em todos os 21 do lote; procura material oficial para cada vídeo. **Sessão principal e Claude do PC:** nada muda (o render final segue no PC).

## 2026-12-07 — Volta a voz do dono nas notícias (a voz grátis ficou robótica)
- **O que é:** o dono ouviu a amostra da voz grátis e decidiu: "pode fazer com a minha voz mesmo, porque fica muito ruim, fica muito robótico, fica sem vida". A regra 31 e a tarefa das 04:40 voltam para a voz do dono na ElevenLabs (1 geração por vídeo), com vídeos de 30 a 38 s para economizar e aviso de saldo abaixo de 15 mil e de 5 mil. Formato BALLES e validação na conversa continuam. `automacao-ia/motor/voz_gratis.py` fica só para testes.
- **No que ajuda:** mantém a qualidade da voz; os vídeos curtos e os 3 vídeos gravados pelo dono na semana seguram o saldo até perto da renovação.
- **O que muda:** **Dono:** nada além de conferir os vídeos. **Sessão da Parte 1:** voz do dono, textos curtos, aviso de saldo. **Sessão principal:** o saldo da ElevenLabs volta a ser dividido com as notícias.

## 2026-12-07 — V42: novo teste TikTok 3 por dia (07 a 20/12), V24 encerrada sem conclusão
- **O que é:** o dono aprovou ("Aprovo sim o teste do TikTok.") a recomendação do especialista-tiktok. A V24 (TikTok 2/dia, 29/11 a 06/12) terminou sem conclusão confiável: a mediana subiu de 13 para 376 views por vídeo, mas as views por dia caíram de 961 para 426, com fatores de confusão (guerra saindo, 0 Shorts em 02 e 03/12, tela dividida e anúncios). Novo teste de 07 a 20/12: TikTok nos 3 horários da grade (10:00, 15:30 e 21:30, V40). Critério: mediana ≥ 300 e nenhum vídeo abaixo de 10 views → os 3 por dia ficam; se voltarem vídeos com menos de 10 views → reduzir para 2 e investigar no TikTok Studio. Voltar a 5 por dia está descartado. Análise final em 21/12 às 09:37 (Cuiabá), rotina trig_01U11MeNH9EncQJuW8nGE5b1.
- **No que ajuda:** troca o "até o dono decidir" por um teste com prazo e critério claros; a decisão de 21/12 sai de números, não de impressão.
- **O que muda:** **Dono:** nada até 21/12; nessa data decide com a análise. **Sessão de games:** todo post da grade leva `{"network":"tiktok"}` e `tiktokData.isAigc` true (skill games-fase-por-fase, seção TESTE TIKTOK 3/DIA); não pular o TikTok em nenhum dos 3 horários até 20/12. **Sessão do YouTube e Claude do PC:** nada muda.

## 2026-12-07 — Notícias de IA sem a voz do dono, com validação antes de postar; formato BALLES padrão
- **O que é:** decisão do dono (07/12, tarde): "pode fazer os vídeos sem a minha voz. Mas mande o vídeo aqui para mim antes de postar... vou validar a voz" e "vamos manter nesse formato por enquanto". A regra 31 (`docs/processos.md`) e a tarefa diária das 04:40 foram atualizadas: voz grátis edge-tts pt-BR-AntonioNeural (0 crédito), formato BALLES (`automacao-ia/motor/painel.py`), 30 a 38 s, CTA de seguir e de envio, entrega para validação. Windsor fica para depois. Automações 01 e 04 confirmadas como postadas.
- **No que ajuda:** resolve o fim dos créditos antes da renovação (P9) e congela o formato (P11), sem refações.
- **O que muda:** **Dono:** confere a voz e o vídeo na conversa antes de postar. **Sessão da Parte 1:** não gera voz na ElevenLabs para notícias; produz no BALLES. **Sessão principal e Claude do PC:** nada muda (o saldo da ElevenLabs fica para os games).

## 2026-12-07 — Revisão semanal da Parte 1 (Negócio e Automação): formato BALLES, créditos e 5 propostas
- **O que é:** revisão do `gestor-de-processos`, só na Parte 1. Sem regra nova e sem gasto. Registra que o dono aprovou em 07/12 o **formato BALLES** das notícias de IA (motor `automacao-ia/motor/painel.py`, logo B oficial da Balles Tech), depois do Plantão IA azul, e pediu os Videos 2 e 3 refeitos nele; se ele vira o padrão de todos os vídeos ainda é decisão do dono. Mudanças de baixo risco: (1) nota "Refeito em 07/12" nos `status.md` do 05, 07 e 08 (refações com 0 crédito extra); (2) saldo real do ElevenLabs (23.460) no `automacao-ia/pautas/PLANO_2_POR_DIA.md`, que ainda dizia ~57 mil; (3) 6 desvios na Auditoria, Indicadores da semana e propostas P9 a P13 em `docs/processos.md`; (4) 3 lições em `docs/aprendizados.md` e 1 item de gancho no `melhorias/backlog.md`.
- **No que ajuda:** o dono vê que o saldo acaba perto de 17/12 (antes da renovação, ~25/12), que a trava dos portões não cobre as notícias e que 07/12 teve 100% de retrabalho, a tempo de decidir.
- **O que muda:** **Dono:** decidir o formato padrão (P11), o plano de créditos (P9), o storyboard da Automação 03, a prévia do corte de cabelo e a reconexão do Windsor (P5). **Sessão da Parte 1:** nos vídeos refeitos, entregar o `final_painel.mp4`; registrar refação no `status.md`. **Sessão principal e Claude do PC:** nada muda (o saldo do ElevenLabs é o mesmo dos games: o aviso do lote de sábado vai disparar).

## 2026-12-07 — G10 feita: worker do PC em esteira (pós-processamento junto com o próximo render)
- **O que é:** o `render_fila/worker.py` passa o pós-Blender de cada pedido (compor/montagem, capa, Picsart, `pronto/` + git) para uma thread e já põe o próximo pedido no Blender. 1 Blender por vez, no máximo 1 pós-processamento em paralelo, git serializado por uma trava, `pronto/` na mesma ordem da fila. Falha no pós vira `status: "erro"` como antes. Ctrl+C espera o pós em andamento terminar. JSON, pastas e batimento não mudaram (vale para a Parte 1 e o tipo "longo"). Detalhes em `render_fila/LEIA.md`, seção "Esteira".
- **No que ajuda:** os ~10 min por pedido fora do Blender deixam de parar a GPU: cerca de 3 h 30 a menos num lote de 21 (de 12 h 47 para ~9 h 45, estimativa).
- **O que muda:** **Dono:** fechar a janela do renderizador e abrir de novo o `render_fila\iniciar_render.bat` com a fila vazia, fora do lote de sábado. **Sessões da nuvem (todas as partes):** nada; o `vigiar_render.py` lê igual. Um pedido pode ficar em `em_andamento/` uns minutos a mais depois do Blender enquanto o anterior termina de subir.

## 2026-12-07 — V41: G10, G11 e G12 aprovadas (status fecha sozinho, log de ALERTAs, trava de título e flag de IA, saldo do ElevenLabs no lote)
- **O que é:** o dono aprovou as 3 propostas da revisão semanal ("aprovo todas"). **G10:** worker do PC em paralelo no lote (feito por outro agente em `render_fila/worker.py`). **G11:** (a) novo `ferramentas/fechar_status.py`, chamado por um hook PostToolUse depois de `createScheduledPost`/`updateScheduledPost` na marca 8356514: acha a pasta pelo `legenda_post.txt` (ou pelo `YouTube: "<título>"` do status), marca o agendamento como `[x]` e grava a seção "Agendamento (fechar_status.py)" com post, data, hora UTC, redes e flags de IA; também roda à mão (`fechar_status.py <pasta> <post_id> <AAAA-MM-DDTHH:MM> --redes ... --flags ...`); (b) o `vigiar_render.py` grava cada ALERTA em `docs/alertas_render.log` (hora UTC, id, onde, post, motivo); (c) o `conferir_post.py` barra título do YouTube acima de 100 caracteres e YouTube sem `isAiGeneratedContent` true, mesmo em post só de YouTube sem `providers` (`regras_post.json`: `youtube_titulo_max`, `ia_obrigatoria`). **G12:** passo 0 do lote de sábado na skill games-fase-por-fase (GRADE FIXA): ler o saldo do ElevenLabs (`account_get_usage`, grátis), gravar no `serie-games/lote/<data>.md` e, abaixo de ~43 mil créditos, avisar o dono e esperar o ok antes da 1ª voz.
- **No que ajuda:** o `status.md` passa a bater com o que foi agendado sem ninguém lembrar; ALERTAs e posts adiados ficam medidos; nenhum post falha mais por título longo nem sai sem rótulo de IA; o lote não para no meio por falta de crédito.
- **O que muda:** **Dono:** nada a fazer; pode receber um aviso de saldo baixo no sábado antes das vozes. **Sessão de games:** atualizar o prompt da rotina LOTE (trig_01PNQfb4bgCF7rYwbYbQwYao) com o passo 0 do saldo (seção GRADE FIXA da skill); usar o texto do post igual ao `legenda_post.txt`; fazer commit do `status.md` fechado e, se houver, do `docs/alertas_render.log`. **Sessão do YouTube (cortes):** título ≤ 100 e `isAiGeneratedContent` true em todo post (a trava barra). **Claude do PC:** nada muda.

## 2026-12-07 — Revisão semanal da Parte 2 (30/11 a 06/12): regras marcadas, status conferidos e 3 propostas
- **O que é:** revisão do `gestor-de-processos`, só na Parte 2. Sem regra nova e sem gasto. Mudanças de baixo risco: (1) ⚠ com a regra atual em V2, V4, V5, V18, V24 e V29 na tabela de `docs/processos.md` (os testes V24 e V29 venceram em 06/12 sem decisão registrada); (2) os 28 `status.md` de games com post de 30/11 a 13/12 ganharam a seção "Conferência do gestor" com o post e a data do `historico.md` (os itens de QC e agendamento tinham ficado `[ ]`); (3) cabeçalho "Posts desde 04/12" no `serie-games/historico.md`, porque essas linhas tinham caído embaixo da tabela do 3º dia; (4) 5 linhas no `melhorias/decisoes_do_dono.md` com as decisões de 05 e 07/12 que estavam só no mural; (5) Indicadores da semana, 9 desvios na Auditoria, G8 e G9 marcadas como feitas, G3 atualizada e as propostas novas G10 (worker em paralelo no lote), G11 (status fecha sozinho + trava de título e flag de IA) e G12 (saldo do ElevenLabs antes do lote).
- **No que ajuda:** o registro volta a bater com o que foi publicado e com as decisões mais recentes; os números da semana (7 Shorts em 7 dias, lote de 21 em 12 h 47 no PC, ~92 % do plano do ElevenLabs só com a grade, Kwai com 57 parados) ficam à vista para o dono decidir.
- **O que muda:** **Dono:** decidir V24 (TikTok nos 3 horários?), V29 (tela dividida fica?), G3 (Kwai), G10, G11 e G12. **Sessão de games:** novos posts entram no fim da tabela "Posts desde 04/12" do histórico; continue fechando o `status.md` depois de agendar. **Sessão do YouTube e PC:** nada muda.

## 2026-12-07 — Games: tela dividida 65/35 aprovada (padrão a partir de 12/12)
- **O que é:** o dono aprovou a prévia 65/35 corrigida ("Aprovado", na sessão principal). Todos os vídeos de games usam a tela dividida 65/35 a partir do lote de sábado, 12/12.
- **No que ajuda:** o formato fica fixo para o lote inteiro, sem outra rodada de aprovação.
- **O que muda:** **Sessão de games:** o prompt da rotina LOTE pede 65/35 em 21 de 21 vídeos. **Outras sessões:** nada.

## 2026-12-07 — Games: trava de texto 3D vale também na tela dividida
- **O que é:** a sessão principal achou texto 3D cortado no topo da faixa do Pixel na prévia. A `conferir_texto3d.py` (sem título nem frase em 3D) passa a valer também no layout dividida.
- **No que ajuda:** nada de letra cortada na emenda, e o título não aparece duas vezes.
- **O que muda:** **Sessão de games:** cenas do lote de 12/12. **Outras sessões:** nada.

## 2026-12-07 — Games 65/35: Pixel na metade de cima da faixa
- **O que é:** pedido da sessão principal ao ver a prévia: o Pixel e o objeto ficam logo abaixo da linha amarela, e a legenda, o crédito e as fontes ficam todos acima dela, porque o rodapé fica sob a descrição e os botões do TikTok/Reels. Prévia refeita em `serie-games/previas/2026-12-07_dividida_65-35/`.
- **No que ajuda:** o Pixel não fica coberto pela interface do app.
- **O que muda:** **Sessão de games:** cenas novas com os objetos perto do Pixel. **Outras sessões:** nada.

## 2026-12-07 — Games: tela dividida passa para 65/35 (ajuste do dono)
- **O que é:** depois de ver a prévia 75/25, o dono pediu "65% na verdade": imagens em cima com 1080x1248 e o Pixel embaixo com 1080x672 (`"proporcao_topo": 0.65`). Nova prévia em `serie-games/previas/2026-12-07_dividida_65-35/`.
- **No que ajuda:** o jogo continua com a maior parte da tela, e o Pixel fica maior e menos coberto pelos botões do app.
- **O que muda:** **Sessão de games:** a partir do lote de 12/12, depois do ok do dono à prévia. **Outras sessões:** nada.

## 2026-12-07 — Games: tela dividida 75/25 no compor (prévia para o dono aprovar)
- **O que é:** decisão do dono na sessão principal: a tela dividida vale em todos os vídeos de games, com imagens oficiais em ~75 % da altura e o Pixel em ~25 %. O `compor.py` ganha `"proporcao_topo"` no `fundo_jogo.json`; a faixa do Pixel usa uma janela maior da cena 3D, reduzida, sem precisar renderizar de novo. Prévia em `serie-games/previas/2026-12-07_dividida_75-25/`.
- **No que ajuda:** o jogo de verdade ocupa a maior parte da tela; o Pixel continua aparecendo inteiro.
- **O que muda:** **Sessão de games:** a partir do lote de 12/12, depois do ok do dono à prévia; os 21 vídeos de 07 a 13/12 não mudam. **Outras sessões:** nada muda sem `"proporcao_topo"`.

## 2026-12-07 — Games: cartões de motion graphics aprovados pelo dono
- **O que é:** o dono viu a demonstração e respondeu "Aprovo". Os cartões (contador, checklist, janela, barras, fluxo e palavra em destaque) entram nos vídeos de games sem nova aprovação de formato.
- **No que ajuda:** o próximo lote já sai com os cartões, sem esperar uma rodada de aprovação.
- **O que muda:** **Sessão de games:** usar a partir do lote de sábado. **Outras sessões:** nada.

## 2026-12-07 — Games: cartões de motion graphics (contador, checklist, janela, barras, fluxo)
- **O que é:** pedido do dono na sessão de games ("dá para utilizar mais elementos como este", com um vídeo de referência). O `compor.py` ganha uma camada opcional `"cartoes"` no `grafismos.json` (`motor/cartoes.py`) e `"destaques"` para a palavra-chave da legenda em caixa azul.
- **No que ajuda:** os números e as listas do roteiro viram animação na tela, em vez de só texto parado; o vídeo fica com cara de motion graphics.
- **O que muda:** **Sessão de games:** usar nos vídeos novos (3 a 5 cartões por vídeo), a partir do próximo lote; o dono aprovou o formato pela demonstração ("Aprovo"), sem nova aprovação por vídeo. **Outras sessões:** nada muda sem `"cartoes"` ou `"destaques"`.

## 2026-12-07 — Games "só o Pixel": texto sem repetição e legenda fora do Pixel
- **O que é:** melhoria aprovada pelo dono na sessão de games depois do QC do lote de 06/12. No formato só com o Pixel em tela cheia, o texto fica com o compor (rótulo, pílula, legenda) e a cena 3D só mostra objetos, com etiqueta curta de até 12 caracteres. Novo `"layout": "pixel"` no `grafismos.json` (texto no alto, Pixel limpo embaixo) e o rótulo longo diminui sozinho para caber. Trava nova: `ferramentas/conferir_texto3d.py`.
- **No que ajuda:** a mesma frase não aparece mais 2 ou 3 vezes, o título não corta nas bordas e a legenda não cobre o Pixel.
- **O que muda:** **Sessão de games:** vale a partir do próximo lote; os 21 vídeos já agendados (07–13/12) não mudam. **Outras sessões:** o `compor.py` só muda com `"layout": "pixel"` ou `"posicoes"`; sem eles, só o rótulo longo que passava da borda fica menor.

## 2026-12-07 — Notícias de IA com autonomia total, entrega "Video N do dia"
- **O que é:** o dono autorizou de forma permanente o Claude a gerar os 3 vídeos por dia com a voz dele (ElevenLabs), sem aprovar roteiro, e cancelou a fase de aprovação até 20/12. A entrega vai na conversa: "Video 1 do dia" + "Legenda vídeo 1", e assim por diante. No 1º dia: 1 vídeo do Muse (como usar) + 2 notícias.
- **No que ajuda:** os vídeos ficam prontos antes do horário da manhã, sem esperar o dono acordar.
- **O que muda:** a tarefa das 04:40 produz direto. A postagem automática no Instagram depende de o dono passar a conta para profissional e conectá-la no Metricool (marca "Pessoal Face Gefferson Balles").

## 2026-12-07 — Notícias de IA: aprovação do dono até 20/12 (fase de aprendizado)
- **O que é:** o dono decidiu que, até domingo 20/12, todo vídeo de notícias de IA passa pela aprovação dele, para aprenderem juntos o que funciona. Depois disso, o Claude ganha autonomia (a confirmar em 21/12).
- **No que ajuda:** o formato fica definido com dados antes de rodar sozinho.
- **O que muda:** a rotina das 04:40 manda os 3 roteiros para aprovação. O registro do que funciona fica em `automacao-ia/pautas/APRENDIZADO_NOTICIAS.md`.

## 2026-12-07 — 3 vídeos por dia de notícias de IA (regra 31, substitui a 30)
- **O que é:** pedido do dono. Todo dia, às 04:40 (Cuiabá), uma tarefa agendada coleta as notícias de IA do dia anterior e gera 3 roteiros para postar às 07:30, 12:15 e 19:30 no Facebook pessoal e no Instagram.
- **No que ajuda:** o perfil ganha autoridade em IA e mais interação.
- **O que muda:** o plano de 2 por dia fica só como referência. A conta de créditos sobe para cerca de 2.500 por dia. A postagem continua manual: a Meta não permite agendar em perfil pessoal por ferramenta.

## 2026-12-07 — 2 vídeos por dia sobre IA (regra 30)
- **O que é:** pedido do dono. São 2 quadros diários: 12h "IA do Dia" (novidade ou ferramenta) e 19h "IA no Seu Negócio" (aplicação e serviço), com rodízio semanal de formatos e banco de pautas em `automacao-ia/pautas/PLANO_2_POR_DIA.md`. Os 2 primeiros são o Muse 2 (5 pedidos) e o Muse 3 (quanto custa e segurança), para 08/12.
- **No que ajuda:** frequência alta, com formato variado e funil para o NEGÓCIO.
- **O que muda:** os roteiros vão em lote no dia anterior. A conta de créditos fica no plano (cerca de 1.700 por dia).
## 2026-12-07 — Rodada semanal de melhoria: gancho "restrição/desafio" e conferências do analista
- **O que é:** o `doutor-de-gancho` ganha o tipo de gancho D, "Dá para [fazer X] sem [a coisa óbvia]?" (molde do viral de 19,4 mi da semana, só a estrutura). O `analista-de-desempenho`, mesmo sem números, passa a conferir a página certa do Facebook, o status de cada post no Metricool (ERROR/PENDING) e os dias com menos Shorts que a grade.
- **No que ajuda:** mais uma opção de gancho forte para os games e erros de publicação que aparecem no relatório em vez de passarem despercebidos.
- **O que muda:** nada no agendamento, nas rotinas ou nas regras do dono. Só o texto desses dois agentes.

## 2026-12-06 — Longo de cortes fixo às 12:00 e games da manhã às 10:00 (V40)
- **O que é:** o longo de cortes de lives de games (skill `cortes-kick`) sai todo dia às **12:00** no YouTube (era 13:00). Os Shorts de cortes das 12:00 vão para as **14:00** (18:00 e 21:00 iguais). O Short fixo de games das 13:00 vai para as **10:00** em todas as redes, num post só: é o melhor horário da manhã medido no Metricool em 06/12 para 07 a 13/12 (TikTok, YouTube e Facebook 10:00; Instagram sem dado, usa o do Facebook). Grade de games: 10:00, 15:30 e 21:30. Extras em horário livre, a pelo menos 1 h de um fixo; 10:00 deixa de ser sugestão. Atualiza os horários da V38/V39.
- **No que ajuda:** cada formato ganha o seu horário, sem dois posts do YouTube no mesmo minuto, e o Short da manhã sai no pico medido.
- **O que muda:** dono: vai mandar mais links de streamers para monitorar. Sessão de games: lote e posts com o fixo às 10:00 (ajusta o prompt da rotina). Sessão do YouTube: longo de cortes às 12:00 e Shorts de cortes às 14:00, 18:00 e 21:00 (ajusta os prompts das rotinas). PC: nada muda. Trava: `regras_post.json` não trava esses horários; conferir na auditoria semanal.

## 2026-12-06 — Lote de games no sábado, agenda da semana no domingo (V39)
- **O que é:** o lote semanal de games (21 vídeos da grade 13:00, 15:30 e 21:30) passa a ser feito no **sábado**, não mais no domingo. A rotina LOTE (trig_01PNQfb4bgCF7rYwbYbQwYao) foi para sábado às 13:47 (Cuiabá); 1º disparo em 12/12. Os renders finais rodam no PC no sábado à noite. No domingo às 08:41 a rotina trig_01UGdHrCgqFEVHzKCJHEmzXX manda ao dono a agenda da semana (grade fixa, extras e o que falta). Extras saem em qualquer horário livre, a pelo menos 1 h de um fixo (10:00 e 17:00 viram só sugestão). Atualiza o dia do lote da V35/V38.
- **No que ajuda:** o PC renderiza à noite, sem disputar o dia, e o dono começa a semana vendo tudo o que vai sair e o que falta.
- **O que muda:** dono: deixa o PC ligado no sábado à noite e lê a agenda no domingo de manhã. Sessão de games: produz o lote no sábado (ajusta o prompt da LOTE). Sessão principal: manda a agenda no domingo. PC: recebe os ~21 renders no sábado à noite.

## 2026-12-06 — Grade fixa de games: 3 por dia às 13:00, 15:30 e 21:30, tudo no lote (V38)
- **O que é:** todo dia, 3 Shorts de games às 13:00, 15:30 e 21:30 em TikTok, YouTube Shorts, Facebook, Instagram e Kwai, feitos e agendados com antecedência. O lote de domingo passa a fazer 21 vídeos (3 por dia), com a voz do dono (1 geração por vídeo). Extras (notícia, viral, longo, corte) entram além da grade em horário livre (10:00 ou 17:00). A notícia fixa das 15:30 (V35) sai. Rotinas B e C desligadas (não apagadas); A vira rotina de extra. O teste do TikTok (V24) terminou: até o dono decidir, TikTok nos 3 horários. Atualiza a V35.
- **No que ajuda:** nada fica para o próprio dia, então o render no PC não aperta o horário do post e a grade não falha. O que é quente entra por cima, sem tirar vídeo da grade.
- **O que muda:** dono: aprova o lote uma vez por semana e só encaixa extras. Sessão principal/de games: produz 21 no domingo (1ª semana 07 a 13/12) e ajusta o prompt da rotina A. PC: recebe ~21 renders no domingo. Trava: `conferir_post.py` já aceita TikTok às 15:30 (a regra V24 venceu em 06/12).

## 2026-12-06 — Projeto 3: canal Crônicas da Varinha (Harry Potter, PT + EN)
- **O que é:** projeto novo, numa sessão própria. É um canal dark e bilíngue sobre o universo Harry Potter: **Crônicas da Varinha** (PT) e **Chronicles of the Wand** (EN), com longos no YouTube e Shorts de funil. O Gemini faz a pauta e o roteiro, e o Claude checa, produz, pede o render ao PC e agenda. Foram criados a pasta `projeto3/cronicas-da-varinha/`, a skill `cronicas-da-varinha` e a seção "Parte 3" em `docs/processos.md`. A trava `conferir_post.py` ganhou o bloco `projeto3` em `regras_post.json`: as marcas novas valem só para este projeto, e nelas a trava confere o selo de IA e barra post de games/guerra.
- **No que ajuda:** o canal novo fica separado das Partes 1 e 2. Nenhum post dele cai na marca 8356514, e nenhum post de games cai na marca dele.
- **O que muda:** nada para as Partes 1 e 2 (a lista `projeto3.marcas` começa vazia). O dono cria a(s) marca(s) no Metricool e aprova o ritmo e o orçamento de voz/imagem antes de qualquer rotina. O PC vai receber pedidos com `"sessao": "projeto3"` quando o formato estiver combinado.

## 2026-12-05 — Vigia da live no PC manda batimento a cada hora
- **O que é:** o PC passou 6 h sem mandar corte e a nuvem não tinha como saber se ele estava gravando. Agora o vigia do PC grava `render_fila/cortes_live/status_gaules.json` a cada hora (picos, PGL descartados, enviados, erros, segmentos) e o `lote.sh` mostra esse batimento. Quando chega versão nova pelo git, ele sai sozinho e o `.bat` religa.
- **No que ajuda:** dá para diferenciar "PC parado" de "só teve partida da PGL".
- **O que muda:** nada para o dono se o vigia estiver aberto. Desta vez é preciso fechar e abrir a janela "Vigia da live do Gaules" (ou reiniciar o PC) para ele pegar a versão nova.

## 2026-12-05 — Câmera dinâmica com zoom de ênfase (regra 29)
- **O que é:** pedido do dono. Os vídeos ganham zoom: na gravação de tela, a câmera aproxima no ponto que a fala explica e volta antes da troca. Nos cartões, há um zoom curto na palavra-chave. Funções novas `camera` e `envelope` em `automacao-ia/motor/passo.py`. Já foi aplicado na Automação 04 (Muse).
- **No que ajuda:** o vídeo fica dinâmico e a pessoa vê exatamente onde clicar.
- **O que muda:** todo `compor.py` novo da Parte 1 define os focos (`FOCO`/`ENFASE`).

## 2026-12-05 — Cortes: cassino e pacote dentro do jogo passam (complemento da V37)
- **O que é:** o dono pediu para liberar também nudez e sexo explícito, ódio e aposta. Passa agora o cassino e a loot box DENTRO do jogo (o cassino do GTA, o pacote do FC). Continuam fora: aposta com dinheiro real (live de slots ou bet, patrocínio, link ou código de casa de aposta), porque o YouTube proíbe direcionar para aposta não aprovada; nudez e sexo explícito, que dão strike e remoção pelas regras do YouTube; e ódio contra grupos, que o Claude não publica.
- **No que ajuda:** mais clipes aproveitáveis (pacote do FC, cassino do GTA) sem risco de strike.
- **O que muda:** a skill cortes-kick e o lote do Gaules já seguem esse complemento da V37. (Corrigido em 06/12: o rótulo era "V38", mas a V38 é a grade fixa de games.)

## 2026-12-05 — Cortes de live: xingamento e insinuação passam no corpo, embalagem limpa (V37)
- **O que é:** regra nova do dono: "insinuação, xingamento pesado, cenas +18 de jogo pode passar, isso prende a atenção". Nos longos de cortes da Kick e nos Shorts de cortes do Gaules, **passam no corpo** insinuação, duplo sentido, xingamento pesado e cena violenta ou madura de jogo (tiroteio, sangue, biquíni, flerte, beijo no GTA). **Continuam fora:** nudez explícita, ato sexual mostrado (inclusive sexo do GTA), cassino/aposta, ódio ou ofensa a grupo e canal +18 da Kick. **Embalagem sem palavrão:** primeiros 15 s (abertura e 1ª peça do longo; 1º segundo do Short), título, capa e descrição. A trava `conferir_youtube.py` ganhou `--capa` e `--descricao` e bloqueia palavrão no título, na capa e na descrição.
- **No que ajuda:** mais clipes bons por longo (menos descarte) e mais retenção, sem perder anúncios nem atrasar a aprovação do YPP (palavrão na embalagem limita anúncios; nudez e sexo levam a restrição de idade).
- **O que muda:** **sessão do YouTube:** a curadoria segue o passo 3 novo da skill cortes-kick; a peça com xingamento não vai em 1º; roda a trava com `--capa` e `--descricao` antes de agendar. **Dono:** nada. **PC:** nada. Séries 3D (games/guerra) não mudam.

## 2026-12-05 — Longos de cortes: 1º clipe até 15 s (cartões encurtáveis)
- **O que é:** para cumprir a V36 (1º clipe até 15 s), o `montar_longo.py` aceita duas chaves opcionais no `longo.json`: `"titulo_card_s"` (duração do cartão de título; 0 = sem cartão) e `"card_s"` por peça (duração do cartão de capítulo). Sem elas, tudo fica como antes (2,5 s e 4,5 s). Primeiro uso: `cortes-02` (abertura 12,6 s + cartão da peça 1 de 2,4 s → 1º clipe aos ~15 s).
- **No que ajuda:** menos gente saindo no começo do longo, sem mexer nos longos antigos.
- **O que muda:** **sessão do YouTube:** confere o tempo até o 1º clipe em cada longo de cortes e ajusta as chaves. **PC:** nada muda (mesmo comando de montagem).

## 2026-12-05 — Vigia da live do Gaules passa a rodar no PC do dono
- **O que é:** decisão do dono. O computador da nuvem desliga quando a conversa fica parada, e o vigia caía junto (perdemos cerca de 2 h de live em 05/12). Agora o vigia roda no PC: `render_fila\instalar_vigia_live.bat` (uma vez) cria um clone próprio e 2 tarefas do Windows. Cada corte bom sobe no Picsart e chega à nuvem por `render_fila/cortes_live/`. O lote da nuvem (`lote.sh`) baixa e revisa os cortes.
- **No que ajuda:** a live é gravada o dia todo sem gastar token, e os 3 Shorts por dia ficam garantidos.
- **O que muda:** o dono roda o instalador uma vez e deixa o PC ligado durante a live. O vigia da nuvem só é religado se o PC não mandar cortes há mais de 6 h.

## 2026-12-05 — Cortes: título nunca em primeira pessoa
- **O que é:** pedido da sessão principal, com ok do dono: o título de corte narra o momento de fora ("DAVY JONES CHOROU NA LIVE"), nunca como se fosse o streamer falando. A linha "Imagens usadas com autorização dos criadores." continua obrigatória na descrição.
- **No que ajuda:** não parece que o canal se passa pelo streamer.
- **O que muda:** vale para os longos de cortes e para os Shorts de cortes (Gaules, Davy Jones).

## 2026-12-05 — G8 e G9 aprovados: Short sem silêncio no começo e 3 capas por longo
- **O que é:** o dono aprovou as duas propostas da V36. G8: `gaules_render.py` começa o corte no primeiro som (acima de −40 dB, no máximo 5 s de avanço) e roda `conferir_youtube.py --short` no fim. G9: cada longo de cortes sai com 3 títulos e 3 capas 1280x720 feitas com `ferramentas/capa_youtube.py` (quadro do rosto ou reação mais até 4 palavras). A capa A vai no agendamento, e B e C vão para o "Testar e comparar" do Studio.
- **No que ajuda:** o Short não perde gente no 1º segundo, e a capa passa a ser uma promessa clara, com teste A/B.
- **O que muda:** o Short da feijoada (hoje, 18:00) foi refeito sem o 1,8 s mudo e ganhou o link do longo de cortes (Metricool 455399988). No longo de cortes, o dono sobe as capas B e C no Studio (cerca de 2 min).

## 2026-12-05 — Diretrizes de conteúdo do YouTube (V36) + trava do título e do 1º segundo
- **O que é:** regra nova do dono, dada na sessão do YouTube. Toda ideia, título, capa, roteiro e orientação de produção para o YouTube segue 5 critérios: demanda dentro do nicho, título + capa como promessa única (com 2 a 3 variações para teste A/B), abertura direto ao ponto (Promessa + Prova + Plano), valor editorial com fatos checados e CTA para o próximo vídeo com leitura de dados. Checklist curto em `produto/youtube/DIRETRIZES_CONTEUDO.md`. Trava nova: `python3 ferramentas/conferir_youtube.py --titulo "<título>" --video <mp4> [--short]` bloqueia título com mais de 100 caracteres, silêncio ou tela preta no começo e tela preta no fim.
- **No que ajuda:** mais cliques (capa e título testados) e menos gente saindo no começo. A trava já achou um caso: o Short do Gaules de 05/12 (feijoada) abre com 1,8 s de silêncio.
- **O que muda:** **dono:** a cada longo, usa o "Testar e comparar" do Studio com as variações prontas (`GUIA_STUDIO.md`, seção 8). **Sessão do YouTube:** 3 títulos e 3 capas em cada longo de cortes, abertura com Promessa + Prova + Plano e a trava antes de agendar longos e Shorts do Gaules. **Sessão principal (games):** prova da pauta e 3 opções de título/capa no `status.md` e a trava com `--short` no QC. **PC:** nada muda.

## 2026-12-05 — Cortes do Gaules: filtro, PGL fora e análise em lote (economia de token)
- **O que é:** decisão do dono ("pode fazer a 1, 2 e a 3"). (1) O vigia só corta com risada forte (15 ou mais). (2) Ele reconhece o placar da PGL na tela e guarda à parte, sem avisar, os cortes em que a partida está em destaque (`raw/pgl/`). (3) O Claude não analisa mais corte por corte: analisa tudo de uma vez às 11:13, 17:13 e 20:13 (Cuiabá) com `ferramentas/live_cortes/lote.sh`, e `ligar_vigia.sh` religa o vigia se o container reiniciou.
- **No que ajuda:** hoje 4 de 5 cortes eram lance de jogo da PGL. Agora o filtro descarta esses cortes sem gastar token, e o Claude só "acorda" 3 vezes por dia.
- **O que muda:** os Shorts do Gaules continuam nos horários livres de 12h, 18h e 21h, só que são escolhidos em lote.

## 2026-12-05 — Vigia da live: chat lido a cada 3 s
- **O que é:** o vigia da live do Gaules lia o chat da Kick a cada 1,5 s e a Kick respondia "muitas requisições" (429). Agora lê a cada 3 s.
- **No que ajuda:** menos bloqueios do chat, então o pico de risada é medido com mais dados.
- **O que muda:** nada para o dono. O corte continua automático quando o chat dispara.

## 2026-12-05 — Notícia de games fica às 15:30 (V35 ajustada)
- **O que é:** decisão do dono. A sessão do YouTube passou o longo de cortes para as 13:00 e os Shorts de cortes para 12h, 18h e 21h. Por isso a notícia diária de games não vai para as 13:00 e fica às 15:30. O lote continua às 21:30.
- **No que ajuda:** nenhum post de games bate com os cortes no YouTube.
- **O que muda:** a rotina A segue às 15:30. A rotina C (13:00) sai em 06/12 junto com a B, que sai quando o lote estiver rodando.

## 2026-12-05 — Shorts de cortes ao vivo (Gaules) + longo de cortes às 13:00
- **O que é:** a sessão do YouTube assumiu o trabalho da "Sessão filha 2", aprovado pelo dono em 05/12 ("pode fazer tudo"). Ela vigia a live do Gaules na Kick (`ferramentas/live_cortes/`: grava 15 min e corta quando o chat dispara de risada) e faz Shorts de até 60 s com a reação do Gaules em destaque. A partida da PGL (CS2) nunca vai em destaque, por risco de reivindicação ou strike. Regra de ritmo: 3 Shorts por dia (12h, 18h e 21h).
- **No que ajuda:** mais Shorts com hype e com crédito ao streamer.
- **O que muda:** o longo de cortes diário passa para as 13:00 (as 12:00 ficam com os Shorts). Os 9 Shorts do Davy Jones (de 05/12 a 09/12) seguem agendados, e o do Macaco (07/12) foi para as 20:00 para não encostar no da polícia das 21:30.

## 2026-12-05 — Montador de longos: título do cartão não corta mais
- **O que é:** no cortes 01, o título comprido do cartão ("KSCERATO, CORONEL NO GTA RP") encostou na borda. O limite de largura do texto caiu de 1800 para 1680 px.
- **No que ajuda:** os títulos ficam inteiros na tela.
- **O que muda:** nada para as sessões.

## 2026-12-04 — Exceção: cortes autorizados de lives da Kick no YouTube principal
- **O que é:** o dono aprovou 1 longo de cortes por dia às 12:00 (sem +18) no canal principal ("todos autorizam"). É exceção à regra "não cortar vídeos de terceiros", só para streamers que autorizam.
- **No que ajuda:** mais horas assistidas de vídeo longo, que contam para a monetização.
- **O que muda:** toda descrição desses longos diz que as imagens são usadas com autorização e traz o link do canal de cada streamer. Corte de quem não autorizou continua proibido.

## 2026-12-04 — Longo de cortes da Kick todo dia às 12:00 (aprovado)
- **O que é:** o dono aprovou o formato do cortes-01 e pediu 1 longo de cortes por dia às 12:00. Rotina na skill `cortes-kick`: a sessão do YouTube faz a curadoria e a voz, o PC monta e o post sai no dia seguinte às 12:00.
- **No que ajuda:** soma horas de exibição em longos todos os dias.
- **O que muda:** o horário das 12:00 no YouTube fica reservado para os cortes; as outras sessões não postam no YouTube nesse horário.

## 2026-12-04 — Cortes: só clipes de 90 s ou mais
- **O que é:** o dono pediu "os clipes têm que ser mais longos". O `kick_clipes.py` passa a pegar só clipes de 90 s ou mais (o máximo da Kick é 180 s), do último mês, e o longo usa de 4 a 6 clipes quase inteiros.
- **No que ajuda:** os momentos ficam completos e retêm mais.
- **O que muda:** nada no ar ainda; o 1º longo de cortes está sendo refeito para o dono aprovar.

## 2026-12-04 — Worker do PC não trava mais com arquivo local no caminho
- **O que é:** pedido do dono ("sim, ajusta o worker"). O worker parou em 04/12 porque um `final.mp4` antigo, fora do git, impedia o merge. Agora ele move o arquivo que trava para `C:\Render\backup_conflitos\<data>\` (não apaga) e atualiza de novo.
- **No que ajuda:** o PC não fica dias sem pegar render por causa de um arquivo solto.
- **O que muda:** nada para o dono no dia a dia; se sentir falta de um arquivo, ele está nessa pasta de backup.

## 2026-12-04 — Cortes: canais escolhidos sozinhos + montador aceita clipe 16:9
- **O que é:** o dono autorizou: os canais da Kick são escolhidos sozinhos (`kick_clipes.py descobrir`), só em português, sem +18 e de qualquer game, com o GTA 6 na frente. O `montar_longo.py` passa a aceitar clipe 16:9 em tela cheia, com tarja de crédito do streamer e cartão "explica" (a nossa camada).
- **No que ajuda:** sempre há clipes para o longo diário e o vídeo conta como conteúdo transformado.
- **O que muda:** nada no ar até o dono aprovar o 1º longo de cortes.

## 2026-12-04 — Cortes de lives da Kick (em teste, aguardando o dono)
- **O que é:** `ferramentas/kick_clipes.py` lista os clipes de GTA 6 de canais da Kick (API pública de clipes), sem repetir os já usados, para os longos de cortes do YouTube. Pedido do dono. O formato escolhido é o compilado com a nossa camada: voz do dono, cartões "peça por peça" e crédito ao streamer.
- **No que ajuda:** aproveita o hype do GTA 6 para os longos, que são o que soma horas de exibição.
- **O que muda:** ainda nada no ar. Regras: nada de cena de sexo ou nudez, nada de live +18 e só canais em português. A rotina diária só liga depois de o dono aprovar o primeiro vídeo.

## 2026-12-04 — Análise de 13 vídeos de referência: 6 melhorias aprovadas (regras 26 a 28)
- **O que é:** o dono mandou 13 vídeos (edição com o Claude, Blender + IA, negócios de automação) e aprovou todas as 6 melhorias ("bora fazer todos"):
  1. Dono na câmera: roteiro → gravação → edição pelo Claude (regra 26). Guia e 3 roteiros em `automacao-ia/dono-na-camera/`.
  2. Negócio novo: anúncios animados para negócios locais (`negocios/anuncios-animados/`).
  3. Negócio novo: time de agentes por setor (`negocios/time-de-agentes/`).
  4. Storyboard antes da prévia (regra 27).
  5. Diagnóstico interativo do lead NEGÓCIO (regra 28; a página vem depois).
  6. O caminho vídeo → comentário → implementação foi confirmado pelas referências.
- **No que ajuda:** o rosto do dono dá confiança para vender. Ficam 2 produtos novos e menos retrabalho.
- **O que muda:** os próximos vídeos alternam animação e dono na câmera. IA de vídeo paga e geração local de vídeo ficam de fora (custo e placa de 6 GB).

## 2026-12-04 — Só games em todas as redes; guerra pausada; método do outlier (V34, Parte 2)
- **O que é:** decisão do dono: o canal vira de um tema só, games, em TikTok, YouTube Shorts, Facebook, Instagram e Kwai. A série de guerra fica pausada (nada apagado); a rotina dela foi desligada e os testes T2–T4 acabaram sem conclusão (lembrete de 10/12 cancelado). Dos relatórios "Como Crescer no YouTube" e "Efeito Outlier" entram nos games: nota de outlier no radar (views ÷ média do canal, priorizar ≥ 5x), título e capa decididos antes do roteiro (3 opções), nada de silêncio ou tela parada no 1º segundo nem despedida arrastada, e a "lição do vídeo" ao 3º dia no `serie-games/historico.md`.
- **No que ajuda:** o algoritmo entende o público do canal; a pauta vem de ideia já validada; cada vídeo ensina o próximo.
- **O que muda:** a trava `conferir_post.py` agora bloqueia post de guerra em qualquer rede da marca 8356514 (regra `guerra_pausada`). O `radar_viral.py` não busca mais guerra. Skills e 17 agentes ganharam um aviso de pausa; roteirista, critico-de-retencao e doutor-de-gancho ganharam o método. Para o dono: nada a fazer; a guerra só volta se ele pedir.

## 2026-12-04 — Games em lote semanal, 2 vídeos por dia (V35, Parte 2)
- **O que é:** decisão do dono. Domingo é o dia do lote: 7 vídeos de games com temas que não envelhecem, um para cada dia de segunda a domingo seguinte, todos às 21:30 (rotina nova no domingo às 08:23). A notícia quente continua diária e passa para as 13:00 a partir de 07/12. As rotinas B e C saem em 06/12 se o lote tiver agendado os posts. Voz do dono no ElevenLabs liberada no lote (1 geração por vídeo, ~14 por semana). Render final só no PC.
- **No que ajuda:** menos rotinas por dia, menos espera do PC espalhada pela semana e a semana garantida com antecedência.
- **O que muda:** a sessão de games produz o lote no domingo (seção LOTE SEMANAL da skill games-fase-por-fase). O PC recebe 7 renders no domingo: deixe-o ligado. As rotinas foram ajustadas pela sessão principal.

## 2026-12-02 — Vídeos longos do YouTube também no PC
- **O que é:** o renderizador do PC aceita o pedido novo `"tipo": "longo"`, e os longos 16:9 do YouTube passam a ser montados lá. O montador é `ferramentas/montar_longo.py` (só ffmpeg, com o mesmo formato aprovado em 25/11). Decisão do dono na sessão do YouTube.
- **No que ajuda:** cumpre a regra "final só no PC" e libera a nuvem.
- **O que muda:** a sessão do YouTube grava `longo.json` + voz e cria o pedido em `render_fila/pendente/`. O worker do PC reinicia sozinho com a versão nova; ele precisa de Python com Pillow e ffmpeg, que já estão instalados. Nas outras sessões, nada muda.
## 2026-12-02 — Roteiro magnético: gancho com nota, doutor-de-gancho e aviso do gancho (V33, Parte 2)
- **O que é:** pedido do dono ("roteiros magnéticos"). O `roteirista` passa a escrever gancho → loop aberto → re-hook a cada 8–12 s → payoff → CTA em pergunta, com 3 versões de gancho. O `critico-de-retencao` dá nota de 0 a 10 em 7 critérios (gancho, open loop, especificidade, ritmo, re-hooks, payoff, CTA) e só deixa seguir com gancho ≥ 8, nenhum < 7 e média ≥ 8 (até 2 rodadas). Agente novo `doutor-de-gancho`, que só reescreve gancho, título, 1ª frase e re-hooks. Aviso `python3 ferramentas/conferir_gancho.py <narração> --serie games|guerra`. Pesquisa e fontes em `melhorias/relatorios/2026-12-02_roteiro_magnetico.md`.
- **No que ajuda:** os vídeos que foram bem abriam com frase curta e número ("Quase um milhão de contas banidas em um único dia"). Os fracos abriam com frase longa sobre um lugar distante e terminavam com um CTA sem pergunta. Agora isso é conferido antes da voz.
- **O que muda:** vale só para os próximos vídeos (os 3 games de 02/12 seguem como estão). O CTA da guerra vira pergunta: "Você já sabia? Comenta general. Não sabia? Comenta recruta." As regras do dono continuam por cima: duração, T3/T4, fatos em 2 fontes sem exagero, guerra neutra e viral só como estrutura. As rotinas e os agendamentos não mudaram.

## 2026-12-02 — Agente novo: roteirista-magnetico (Parte 1, regra 25)
- **O que é:** pedido do dono ("roteiros magnéticos"). Agente de copy e roteiro para Negócio e Automação. Ele entrega 3 ganchos com nota, o roteiro com um motivo para ficar a cada 3 a 5 s e loops abertos, a autocrítica com nota e o pacote de copy (título, capa, legenda, mensagem do Direct). O `roteirista` da Parte 2 (guerra e games) não muda.
- **No que ajuda:** mais retenção e mais comentários, que viram leads do negócio.
- **O que muda:** os próximos roteiros da Parte 1 passam por ele antes de ir ao dono.

## 2026-12-01 — Render no PC depois da formatação: checklist de PC novo
- **O que é:** o PC foi formatado e reinstalado. O worker entrou em laço ("a nuvem assumiu") porque o Git novo não tinha nome e e-mail configurados. Corrigido (`PC Render`), a tarefa de login foi criada como administrador e o PC se chama BALLESTECH.
- **No que ajuda:** a próxima reinstalação segue o checklist novo em `render_fila/LEIA.md` e não trava.
- **O que muda:** `instalar_automatico.bat` deve ser rodado como administrador; `git config` é obrigatório em PC novo.

## 2026-12-01 — PDF avisa quando a ferramenta é paga (regra 23)
- **O que é:** combinado com o dono. Se o passo a passo de um vídeo exigir ferramenta paga (Claude Pro, plataforma paga etc.), o PDF avisa logo na 1ª página e o vídeo não diz "de graça". O Kit da Agenda não muda: ele usa só Google Agenda e WhatsApp Business, que são grátis.
- **No que ajuda:** ninguém se sente enganado, e a promessa do vídeo continua verdadeira.
- **O que muda:** é um item a conferir em todo PDF novo.

## 2026-12-01 — Automação: cada vídeo vira um negócio (regra 24)
- **O que é:** pedido do dono. Cada vídeo que chama para um serviço ganha uma pasta em `automacao-ia/negocios/<serviço>/`, com `oferta.md` (pacotes e preços sugeridos), `pautas.md` (mais vídeos para o mesmo cliente) e `clientes/`. Já estão abertas `agenda-salao/` (vídeo 02) e `atendimento-ia-whatsapp/` (vídeo 01).
- **No que ajuda:** quando chegar um cliente, a oferta já está pronta. E cada serviço vira uma série de conteúdos que atrai mais clientes.
- **O que muda:** o vídeo novo só fica pronto com a pasta do negócio criada ou atualizada. O dono avisa "veio um cliente pelo vídeo X" e o Claude monta a proposta a partir da pasta.

## 2026-12-01 — Palavra NEGÓCIO confirmada (regra 23)
- **O que é:** o dono confirmou NEGÓCIO no Direct do @geffersonballes como a palavra de quem quer a automação de verdade.
- **No que ajuda:** separa quem quer o brinde (AUTOMAÇÃO) de quem quer contratar (NEGÓCIO).
- **O que muda:** todo PDF e toda mensagem de Direct da Automação terminam com "me manda NEGÓCIO".

## 2026-11-30 — Automação: o "Comenta AUTOMAÇÃO" entrega um PDF que ensina (regra 23)
- **O que é:** pedido do dono. Cada vídeo da Automação promete um PDF curto com o passo a passo real e os textos prontos. O PDF termina chamando para a automação de verdade no negócio ("me manda NEGÓCIO"). O 1º é o Kit da Agenda, com 8 páginas, da Automação 02.
- **No que ajuda:** o comentário vem por um motivo concreto, o que dá mais engajamento. E o PDF leva a pessoa para o produto principal.
- **O que muda:** o CTA do vídeo passou a ser "Quer o passo a passo completo em PDF, com os textos prontos? Comenta AUTOMAÇÃO". O dono envia o PDF no Direct com a mensagem pronta do `kit_comenta_automacao.md`.

## 2026-11-30 — Automação: vídeos 2D do modelo "Passo a passo" compostos na nuvem
- **O que é:** o dono liberou ("pode fazer, pode dar sequência") a composição na nuvem dos vídeos 2D do novo modelo, que não usam Blender. A regra "render final só no PC" continua valendo para cenas 3D.
- **No que ajuda:** o vídeo fica pronto em minutos e não depende do PC.
- **O que muda:** o 1º vídeo nesse modelo é a Automação 02, "A agenda que se preenche sozinha". O roteiro está esperando a aprovação do dono.

## 2026-11-30 — Automação: novo modelo de edição "Passo a passo de tela" (Parte 1, regra 22)
- **O que é:** o dono mandou um Reel de referência e pediu o mesmo modelo de edição para os vídeos de automação, principalmente de automatizar serviços. A descrição está em `automacao-ia/MODELO_EDICAO_PASSO_A_PASSO.md`: gancho de 3 frases, 5 a 6 passos numerados em cartões e CTA de comentário.
- **No que ajuda:** formato comprovado, mais rápido de produzir (2D) e fácil de repetir.
- **O que muda:** os próximos roteiros da Automação já saem nessa estrutura. A marca, o @ e as telas da referência nunca são copiados.

## 2026-11-30 — Exceção: Automação 01 renderizada na nuvem (PC sendo formatado)
- **O que é:** o dono autorizou o render final do vídeo 01 da Automação na nuvem, em qualidade padrão ("Sim, qualidade padrão"). As configurações são 1080x1920, 16 amostras, sem ray tracing e sem desfoque de movimento, porque a qualidade do PC levaria cerca de 10,5 min por quadro (cerca de 11 dias). O pedido saiu da fila do PC (em_andamento, status nuvem_excecao).
- **No que ajuda:** o vídeo sai em cerca de 10 a 14 h, sem esperar o PC voltar.
- **O que muda:** vale só para este vídeo. Os demais vídeos 3D seguem "só PC".

## 2026-11-30 — Exceção ampliada: GTA 6 seis estrelas e GTA 6 outdoor também na nuvem (PC estragou)
- **O que é:** o dono liberou ("Pode renderizar o vídeo das 6 estrelas do GTA 6, porém com a mesma qualidade… Pode levar o tempo que for necessário. E um vídeo de game sobre um outdoor do GTA 6") mais 2 renders finais na nuvem, com a MESMA qualidade do PC (sem PASSO, 1080, amostras do PC). `excecao_render_nuvem.json` agora aceita uma lista de slugs (drone, seis_estrelas, billboard) e vale até 02/12 12:00 UTC. Os 2 pedidos saíram da fila do PC.
- **No que ajuda:** os games não ficam parados enquanto o PC está quebrado, sem perder qualidade.
- **O que muda:** a sessão de games renderiza esses 2 aqui; post adiado para pronto + 15 min se passar do horário. Os demais vídeos seguem "só PC".

## 2026-11-30 — Exceção pontual: render do drone x navio na nuvem (PC estragou)
- **O que é:** o dono autorizou ("Apenas para esse próximo vídeo pode renderizar na nuvem, pois o computador estragou") o render FINAL na nuvem só do vídeo de guerra drone x navio (post 30/11 18:00). A trava `bloquear_render_nuvem.py` ganhou a leitura de `ferramentas/excecao_render_nuvem.json` (slug + validade): libera só comandos com esse slug até 01/12 03:00 UTC e depois volta a barrar sozinha. O pedido saiu da fila do PC (em_andamento, status nuvem_excecao).
- **No que ajuda:** o post de hoje não atrasa e a exceção não vira regra.
- **O que muda:** só a sessão de guerra renderiza este vídeo na nuvem. Todos os outros (inclusive games das 21:30) seguem "só PC" até o dono decidir.

## 2026-11-30 — Testes da guerra no YouTube (V32): datas alinhadas com a sessão de guerra
- **O que é:** a sessão de guerra começou os testes no vídeo de 30/11 às 18:00. As datas da V32 foram ajustadas: T2 de 30/11 a 07/12 (dia par EDUCATION, dia ímpar NEWS_POLITICS, 4 contra 4; NEWS_POLITICS volta em 08/12), T3 de 30/11 a 09/12, T4 de 30/11 a 06/12.
- **No que ajuda:** a regra escrita bate com o que a rotina faz; a comparação de 10/12 não mistura dias.
- **O que muda:** nada na produção; só as datas nos documentos (processos, skill, config, roteirista, narrador, backlog).

## 2026-11-30 — V32: testes do YouTube na guerra (categoria, voz, gancho e título)
- **O que é:** o dono aprovou os testes T2, T3 e T4 do relatório `melhorias/relatorios/2026-11-30_youtube_guerra.md`
  ("Pode passar. Eu aprovo sim a troca de categoria."). T2 (01 a 08/12): categoria do YouTube da guerra pela data
  do post, dia ímpar NEWS_POLITICS e dia par EDUCATION (V2 suspensa só nesses dias). T3 (01 a 10/12): Antonio a +0 a
  +5 % (padrão +3 %), pausas entre as cenas, sem a abertura fixa "Peça por peça. Se você…"; nunca a voz do dono.
  T4 (01 a 07/12): 1ª frase ligada à vida de quem assiste e título com nome forte e buscado, sempre verdadeiro.
  Aplicado na skill tiktok-peca-por-peca, em `tiktok-geopolitica/config.md` e nos agentes roteirista e narrador.
  A trava `conferir_post.py` agora reconhece a guerra com EDUCATION pelo texto e pelas hashtags (e, sem eles, pela
  própria EDUCATION, que os games não usam) e continua barrando TikTok na guerra.
- **No que ajuda:** descobre por que a guerra fica em 1 a 21 views no YouTube, sem gastar nada.
- **O que muda:**
  - **Dono:** nada a fazer até 10/12. Os prints do Studio pedidos no relatório ajudam a leitura.
  - **Sessão principal (guerra):** confira a data do post para a categoria; edge-tts com `--rate=+3%`; roteiro sem a
    abertura fixa; título com nome buscado; anote categoria, rate e 1ª frase no `status.md`.
  - **Especialista de alcance:** em 10/12 compara as views (lembrete no backlog).
  - **Claude do PC:** nada muda.

## 2026-11-30 — Prévia relâmpago testada: 33 min
- **O que é:** o teste da P8 na Automação 01 fez 512 quadros em 360x640 em 33 min. A prévia boa levava de 1 h 50 a 3 h.
- **No que ajuda:** o dono vê a prévia no mesmo dia.
- **O que muda:** a sessão da Parte 1 manda primeiro a prévia relâmpago (`previa_rapida.mp4`).

## 2026-11-30 — V31: games e guerra escolhem a pauta sozinhos pelo radar viral
- **O que é:** regra nova do dono ("Você já pode fazer essa automação sozinho aí, tá? Para vídeos, pegar o que é viral
  e fazer"). As rotinas de games (A, B e C) e de guerra escolhem a pauta sem pedir licença: o TOP do
  `radar_viral/<data>.md` nos nossos temas; já feito ou na fila → o próximo; sem radar → caçadores de sempre. Pedido do
  dono segue na frente. Os portões não mudam (fatos em 2 fontes com veto, conformidade, V28, V24/V25, render final só
  no PC, 1 geração de voz, nada pago sem ok). Copiar só tema e estrutura. Trava leve nova:
  `python3 ferramentas/pauta_repetida.py "<tema>"` avisa tema dos últimos 14 dias ou na fila (só aviso). Aplicada nas
  skills games-fase-por-fase, tiktok-peca-por-peca e radar-viral, nos agentes editor-de-pauta e noticias-games e em
  `melhorias/decisoes_do_dono.md`. Junto: o agente `gestor-de-processos` deixou de auditar o "plano B na nuvem"
  (revogado em 29/11); agora audita só PC, o vigia e os alertas a cada 30 min.
- **No que ajuda:** a rotina não para esperando o dono escolher o tema, e não repete assunto.
- **O que muda:**
  - **Dono:** não precisa mais aprovar o tema. Formato novo (V28) continua indo para você.
  - **Sessão principal (games e guerra):** no passo 1, pegue o TOP do radar, rode `pauta_repetida.py` e siga.
  - **Sessão do YouTube (radar 07:30):** o TOP 5 precisa vir em ordem, com série e nota, porque agora vira pauta direto.
  - **Claude do PC:** nada muda.
## 2026-11-30 — Propostas P4 a P8 aprovadas pelo dono
- **O que é:**
  - **P4:** a trava `ferramentas/conferir_fontes.py` exige a tabela "## Números e fontes" no roteiro.md. Todo número do
    `subst` do compor.py precisa estar nela, com 2 fontes, "exemplo*" ou "cálculo". Ela roda junto com
    `conferir_portoes.py` nas etapas voz_final e render_final.
  - **P5:** o dono reconecta o Facebook e liga o Instagram no Windsor.
  - **P6:** o worker retoma sozinho o pedido que ficou em andamento no próprio PC.
  - **P7:** variável `AMOSTRAS_PC` no perfil QUALIDADE=pc. O padrão continua 64 até o teste lado a lado (64 x 32)
    depois do render atual.
  - **P8:** `bash ferramentas/previa_rapida.sh <pasta>` faz uma prévia em 360x640, com 4 amostras e passo 3. Não apaga
    nada: a prévia anterior fica com o sufixo _anterior.
- **No que ajuda:** número sem fonte não passa; render volta sozinho; prévia no mesmo dia; render final mais curto
  (depois do teste).
- **O que muda:**
  - **Dono:** abrir os 2 links do Windsor.
  - **Sessão da Parte 1:**
    - todo roteiro novo traz a tabela de fontes;
    - a prévia começa pela relâmpago;
    - nada muda no pedido de render.
  - **Claude do PC:** nada.

## 2026-11-30 — Revisão semanal (Parte 1): auditoria, indicadores e propostas P7 e P8
- **O que é:** primeira revisão semanal do gestor de processos.
  - A auditoria ganhou 5 linhas, entre elas as paradas do render no PC e a prévia incompleta.
  - Os indicadores da Automação 01 e do corte de cabelo foram atualizados.
  - P1 a P3 estão marcadas como feitas.
  - Entraram duas propostas: P7 (render final mais rápido) e P8 (prévia relâmpago).
- **No que ajuda:** mostra onde o tempo foi gasto nesta semana: cerca de 15 h de render no PC, 6 h delas paradas, e 12 h
  de espera pela aprovação de uma prévia.
- **O que muda:**
  - **Dono:** aprove ou recuse P5 a P8.
  - **Sessão:** push de processo só depois de `conferir_mural.py` passar.

## 2026-11-30 — Revisão semanal da Parte 2: guerra com 1 vídeo por dia nos docs e propostas G5 a G7
- **O que é:** revisão do `gestor-de-processos` (games, guerra, Metricool, Kwai, render no PC). A descrição da skill
  `tiktok-peca-por-peca` e o `tiktok-geopolitica/config.md` ainda diziam "2 a 2,5 min", "2 por dia", post às 10:00
  e TikTok. Agora a descrição diz 75–90 s, 1 vídeo por dia às 18:00, sem TikTok; as linhas antigas ganharam um aviso
  ⚠ (nada apagado). Nenhuma regra mudou: só o texto foi alinhado a V24 e V25. Entraram em `docs/processos.md` 9
  desvios, os indicadores da semana e as propostas G5 (o script escreve o `status.md`), G6 (fila do PC pela hora do
  post) e G7 (formato novo só vai ao PC depois da prévia aprovada). Duas lições novas no `produto/MANUAL_DA_AUTOMACAO.md`.
- **No que ajuda:** a sessão de guerra não lê mais "2 por dia" nem "10:00" como regra. O dono vê onde estão a
  espera, o retrabalho e o custo.
- **O que muda:**
  - **Dono:** aprove ou recuse G5, G6 e G7. G6 mexe no worker compartilhado com a Parte 1.
  - **Sessão de guerra:** nada novo; segue 1 por dia, às 18:00, sem TikTok.
  - **Sessão de games:** nada novo por enquanto. Rode o vigia com `--post` enquanto espera o PC.
  - **Claude do PC:** nada muda.

## 2026-11-30 — Worker do PC: uma cópia só e sem "pedido largado" falso
- **O que é:** o Claude do PC achou 4 cópias do `render_fila/worker.py` rodando ao mesmo tempo. Elas reescreviam o mesmo
  `.git/FETCH_HEAD`, e uma leitura falsa fazia o worker achar que a nuvem tinha assumido o pedido. Ele largava o render
  (03:07 e 07:17 UTC, no vídeo 01 da Automação).
  Correção:
  1. O worker segura a porta local 47613, e só uma cópia roda. As outras esperam 10 min e tentam de novo.
  2. As conferências usam `refs/remotes/origin/<branch>` em vez do `FETCH_HEAD`.
  3. O worker só larga um pedido se confirmar 2 vezes, com 20 s e novo fetch entre as leituras.
- **No que ajuda:** um render de horas não para mais por leitura falsa. Vale para games, guerra e Parte 1.
- **O que muda:**
  - **Dono:** pode fechar as janelas extras do Renderizador. Se ficar mais de uma, as extras só esperam.
  - **Claude do PC:** nada a fazer; o worker se reinicia sozinho com a versão nova.
  - **Sessões da nuvem:** nada muda nos pedidos.

## 2026-11-30 — Parada do PC no render e proposta P6
- **O que é:** o PC parou 2 h 28 min no render da Automação 01. Religado, o worker não retomou sozinho, e o pedido foi
  devolvido à mão para `render_fila/pendente/`. O PC retomou dos quadros prontos (952/1534). A proposta P6 entrou no
  registro: o worker retoma o próprio pedido de `em_andamento/` ao ligar.
- **No que ajuda:** depois de uma queda, o render volta sem ninguém mexer.
- **O que muda:**
  - **Dono:** deixe o PC em "nunca suspender" durante render longo. Aprove ou recuse a P6.
  - **Sessão:** se o batimento parar, além de avisar o dono, confira se o pedido precisa voltar para `pendente/`.

## 2026-11-30 — Legenda com frase de busca, menos hashtags e gancho com palavra-chave
- **O que é:** rodada semanal do `melhoria-continua` (Parte 2). A legenda passa a abrir com uma frase de busca
  e leva 4–6 hashtags específicas: nicho da série + tema + #pecaporpeca. Saem #fyp #foryou #paravoce #viral
  #tiktokbrasil #shorts #reels #aprendanotiktok, e o #shorts fica só no título do YouTube. O `roteirista` e o
  `critico-de-retencao` passam a exigir a palavra-chave do tema na 1ª frase e no 1º quadro, e a fonte dita ou na
  tela quando houver número de crise na guerra.
- **No que ajuda:** os vídeos passam a ser achados pela busca, sem cara de repost, e caem menos na regra do TikTok
  contra informação de crise não verificada. Motivo: 12 de 15 vídeos com 0–9 views no TikTok desde 25/11.
- **O que muda:**
  - **Sessões de games e guerra:** seguem o novo `tiktok-geopolitica/hashtags.md`. As hashtags de nicho
    (#games #gamer / #geopolitica #guerra) continuam, porque a trava `conferir_post.py` usa essas para saber a série.
  - **Dono:** nada muda; horários, redes e o teste do TikTok 2/dia seguem iguais.

## 2026-11-29 — Radar viral diário + desmontar viral
- **O que é:** pedido do dono ("precisamos bombar e viralizar também"). Nova skill `radar-viral`, rodada às 07:30 na
  sessão do YouTube. O `ferramentas/radar_viral.py` lê o YouTube público (vídeos da semana com mais views: games
  ≥ 1 mi, guerra ≥ 300 mil, tecnologia ≥ 500 mil, lives fora) e grava o TOP 5 DO DIA em `radar_viral/AAAA-MM-DD.md`
  e os padrões em `radar_viral/padroes.md`. Quando o dono manda o arquivo de um viral, o
  `ferramentas/desmontar_viral.py` gera a ficha de estilo em `referencias/estilos/<nome>/`.
- **Regras:** copiar só a estrutura (nunca imagem, voz, personagem ou texto de terceiros); não baixar vídeo de
  terceiros do YouTube ou do TikTok; formato novo só vai ao ar com aprovação do dono.
- **No que ajuda:** as pautas passam a partir do que já está bombando, sem ninguém procurar à mão.
- **O que muda:**
  - **Dono:** pode mandar o arquivo de um viral ("olha esse viral") e aprova a ficha antes de um formato novo ir ao ar.
  - **Sessão do YouTube:** roda o radar às 07:30, faz commit e push e manda 1 linha com os 2 melhores temas à
    sessão principal.
  - **Sessões de games e guerra:** leem `radar_viral/<data de hoje>.md` antes de escolher a pauta e preferem um tema
    do TOP 5 quando couber na série. Pedido direto do dono e notícia urgente continuam na frente.
  - **Claude do PC:** nada muda.

## 2026-11-29 — Trava dos portões lê só as colunas Data e Decisão
- **O que é:** `ferramentas/conferir_portoes.py` agora procura "aprovado" só na coluna Decisão e a data só na coluna Data do
  `status.md`. Antes, o texto "dono escreveu aprovado" da coluna "Pronto quando" liberava um roteiro pendente.
- **No que ajuda:** a trava não deixa passar etapa pendente.
- **O que muda:** nada para o dono. Na sessão da Parte 1, as decisões das linhas "(dono)" devem ser exatamente
  "aprovado", "pendente" ou "volta".

## 2026-11-29 — Render pulando quadros (PASSO=2) não conta mais como prévia; travas levadas para a master
- **O que é:** o dono decidiu fechar a brecha: `PASSO=2` sozinho era o antigo plano B na nuvem. Agora só `preview` ou
  PCT≤50 contam como prévia em `ferramentas/bloquear_render_nuvem.py`. As travas e regras também foram levadas para a
  branch `master`, para valerem nas conversas novas.
- **No que ajuda:** nenhum vídeo final escapa para a nuvem; conversa nova já nasce com as regras e travas.
- **O que muda:** prévia na nuvem usa `preview` ou PCT≤50. Conversas novas na `master` já têm CLAUDE.md e hooks.

## 2026-11-29 — Render da Parte 1 no PC pela fila, portões do dono e ficha de status (P1, P2, P3)
- **O que é:**
  - **P1:** o `render_fila/worker.py` aceita pedidos `"tipo": "parte1"` (Negócio e Automação). O worker renderiza a cena
    da pasta, roda o `compor.py` e o `compor.py capa`, sobe no Picsart e devolve a url. O formato dos pedidos de games
    e guerra continua igual.
  - **P2:** `ferramentas/conferir_portoes.py <pasta> <producao|voz_final|render_final>` bloqueia a etapa se faltar a
    aprovação do dono (com data) no `status.md`.
  - **P3:** modelo `docs/modelo_status.md`.
  - O pedido de render só é criado por `ferramentas/pedir_render_pc.py <pasta>`, que confere os portões antes.
- **No que ajuda:** o dono não cola mais comando no PC. Não se gasta crédito nem render em vídeo sem aprovação. O
  tempo de espera passa a ser medido.
- **O que muda:**
  - **Dono:** nada a fazer no PC além de deixar o worker ligado (`iniciar_render.bat`). Continua aprovando roteiro e
    prévia.
  - **Sessão da Parte 1:**
    - antes de voz de teste ou cena, rodar `conferir_portoes.py <pasta> producao`;
    - antes do ElevenLabs, rodar `voz_final`;
    - o final vai por `pedir_render_pc.py`.
  - **Claude do PC:** o worker se reinicia sozinho com a versão nova.
  - **Sessão principal:** nada muda nos pedidos de games e guerra.

## 2026-11-29 — Travas automáticas (hooks) no Claude Code — G2 feita
- **O que é:** o dono aprovou as 5 recomendações do relatório `melhorias/relatorios/2026-11-29_claude_code_setup.md`.
  O `.claude/settings.json` ganhou hooks que rodam sozinhos (todos por `ferramentas/hook.sh`, que acha `python3` ou
  `python` e roda o script uma vez só):
  - **Metricool** (`ferramentas/conferir_post.py`, regras em `ferramentas/regras_post.json`): antes de criar ou mudar
    um post, barra blogId ≠ 8356514, falta de `isAigc`/`isAiGeneratedContent`/`isAiGenerated` na rede usada, guerra com
    TikTok e, até 06/12, games com TikTok fora das 13:00 e 21:30. Post que não dá para classificar passa com aviso;
  - **Render** (`ferramentas/bloquear_render_nuvem.py`): barra `blender … range` completo de games/guerra na nuvem.
    Prévia passa (`preview`, PCT≤50 ou PASSO≥2). Não mexe com empreendedorismo/ nem automacao-ia/; no PC (Windows) nunca barra;
  - **ElevenLabs** (`ferramentas/trava_elevenlabs.py`, voz, imagem e vídeo, as duas partes): barra `generations_count` > 1
    (sem o campo, o padrão da voz é 2 e da imagem é 4) e o mesmo texto já gerado em 24 h (registro local
    `ferramentas/.geracoes.json`, fora do git). Com o ok do dono: `echo ok > ferramentas/.liberar_geracao` libera UMA chamada;
  - **git push** (`ferramentas/antes_do_push.py`): roda o `conferir_mural.py` e barra o push se faltar entrada no mural.
    O `conferir_mural.py` agora vigia também o `.claude/settings.json`;
  - **Sintaxe** (`ferramentas/checar_sintaxe.py`): depois de editar um `.py`, avisa se houver erro de sintaxe (não barra).
  Também: `controle-de-qualidade` e `roteirista` com a duração certa (games 60–80 s, guerra 75–90 s); skills e
  `render_fila/LEIA.md` sem o plano B na nuvem e sem a marca 8049742 como uso (trechos antigos marcados "revogado em 29/11").
- **No que ajuda:** marca errada, post duplicado, guerra no TikTok, falta do selo de IA, render final na nuvem, crédito
  gasto duas vezes e push sem mural deixam de depender de alguém lembrar. O QC para de reprovar vídeo certo.
- **O que muda:**
  - **Sessões de games e guerra:** se um hook barrar, leia o motivo e corrija (ele diz como). Regra mudou? O gestor
    atualiza `ferramentas/regras_post.json`. Hooks novos valem em sessões novas (ou depois de reabrir a sessão).
  - **Sessão de empreendedorismo (Parte 1):** só a trava do ElevenLabs e a do push valem para ela; render e Metricool não.
  - **Dono:** pedidos de "gerar de novo" no ElevenLabs passam a precisar do seu ok na conversa.
  - **Claude do PC:** o worker já puxa o git sozinho; para o Claude do PC carregar os hooks, feche e abra o
    `iniciar_claude.bat` uma vez. A trava de render nunca barra no Windows.

## 2026-11-29 — Fundo do jogo: opção de tela dividida ("layout": "dividida")
- **O que é:** `compor.py` ganhou o layout opcional `"layout": "dividida"` no `fundo_jogo.json`: em cima (1080x960), as
  imagens/vídeos oficiais; embaixo (1080x960), a cena 3D do Pixel recortada em `"cena_y_centro"`; linha amarela na
  emenda e legenda logo acima dela. `montar_fundo_jogo.py` ganhou `"tamanho"` e o encaixe `"caber"` (objeto inteiro).
- **No que ajuda:** pedido do dono ("tela dividida"); o objeto oficial aparece inteiro e o Pixel/a ação aparecem grandes.
- **O que muda:** **Sessões de games:** é só uma opção (o padrão continua o cartão do Pixel); sem o campo, nada muda
  (md5 conferido). **Dono:** aprova a `folha_contato_dividida.jpg` do PS5 antes de qualquer pedido no PC.

## 2026-11-29 — Fundo do jogo: material oficial já vertical primeiro
- **O que é:** `montar_fundo_jogo.py` ganhou `"versao": 3` com dois encaixes para material vertical: `"cortar"` +
  `"recorte"` (janela 9:16 de um print vertical) e `"estender"` (4:5/3:4 de fundo liso, com a cor da própria borda
  completando a tela). Horizontal só em "inteiro" e no máximo ~25 % dos cortes.
- **No que ajuda:** o dono pediu "imagens da mesma resolução do celular": tela cheia, objeto inteiro, sem faixa desfocada.
- **O que muda:** **Sessões de games:** buscar antes as versões mobile/retrato oficiais (skill games-fase-por-fase).
  **Dono:** nada.

## 2026-11-29 — Fundo do jogo: encaixe inteiro é o padrão
- **O que é:** `montar_fundo_jogo.py` ganhou o encaixe "inteiro" (`"versao": 2` no `fundo_jogo.json`): a foto/trailer
  aparece inteira sobre uma cópia desfocada e escura dela mesma, com Ken Burns de no máximo 5 % e sem zoom de HUD.
  O modo antigo segue como `"encaixe": "cortar"` (e é o que vale sem `"versao"`, como na demo do CS2).
- **No que ajuda:** o dono viu no PS5 takes com zoom grande e o console/controle cortados.
- **O que muda:** **Sessões de games:** fundo novo com `"versao": 2`; ao refazer um fundo, troque o nome em `"saida"`
  para o PC não usar o cache. **Dono:** nada.

## 2026-11-29 — Render no PC reabre sozinho (instalar_automatico.bat)
- **O que é:** três arquivos novos em `render_fila/`:
  - `instalar_automatico.bat`, para rodar uma vez no PC. Ele tira a suspensão e a hibernação na tomada e cria duas
    tarefas agendadas do Windows: uma abre o renderizador ao entrar na conta, a outra confere a cada 10 min se ele
    está aberto e, se não estiver, abre;
  - `vigia_pc.ps1`, a conferência que a tarefa roda;
  - `desinstalar_automatico.bat`, que desfaz tudo.
- **No que ajuda:** em 28–29/11 o PC parou de noite e o pedido do glitch do GTA 6 ficou mais de 1 h sem ser pego.
  Agora o PC não suspende, e a janela fechada ou o worker caído voltam sozinhos em até 10 min.
- **O que muda:**
  - **Dono (PC):** rodar `render_fila\instalar_automatico.bat` uma vez. O atalho em `shell:startup` deixa de ser
    necessário. Ainda é preciso entrar na conta do Windows depois de reiniciar.
  - **Sessões da nuvem:** nada muda; o vigia da nuvem continua avisando se faltar batimento, que é o caso de Blender
    congelado.

## 2026-11-29 — Vigia do render (G1 feita)
- **O que é:** proposta G1, aprovada pelo dono. Tem três partes:
  - `ferramentas/vigiar_render.py`, só leitura: diz OK (progresso e previsão), ESPERANDO ou PLANO B, com o texto
    pronto do aviso ao dono;
  - o `render_fila/worker.py` grava tudo em UTC com "Z" e um batimento a cada ~10 min (quadros feitos/total);
  - se a nuvem assumir o pedido, o worker termina o Blender e não sobe nada. Se ele terminar depois do plano B,
    grava só `pronto/<id>__pc.json`.
- **No que ajuda:** a noite de 28 para 29/11 (6 h parado sem ninguém ver) não se repete. Com 30 min sem batimento,
  o vigia já manda fazer o plano B. O aviso ao dono sai sempre com o mesmo texto.
- **O que muda:**
  - **Sessão da nuvem:** enquanto espera o render, rodar `python3 ferramentas/vigiar_render.py <id> --post <horário>`
    a cada ~5 min. Com exit 2, fazer o plano B na hora, gravar `pronto/<id>.json` com status "plano_b" e mandar
    o aviso (PushNotification + linha na conversa). O "criado" do pedido vai em UTC com "Z".
  - **Dono (PC):** o worker se atualiza sozinho quando a fila está vazia. Se o `iniciar_render.bat` estiver aberto,
    não precisa fazer nada. Se não estiver, abra-o.
  - **Claude do PC:** nada muda.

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

## 2026-11-29 — agente especialista-tiktok
- **O que é:** agente novo `.claude/agents/especialista-tiktok.md`, que entende do algoritmo do TikTok. Ele lê os
  números do Metricool (marca 8356514), do Windsor (quando estiver ligado) e os prints do TikTok Studio. Separa o que é
  FATO do que é HIPÓTESE e cita a fonte de tudo. O 1º diagnóstico está em `melhorias/relatorios/2026-11-29_tiktok_algoritmo.md`.
- **No que ajuda:**
  - explica por que um vídeo não foi entregue: se teve desempenho baixo ou se ficou fora do Para Você;
  - mostra o efeito do volume de posts, do horário, da duração, do gancho e da legenda;
  - nunca recomenda comprar views nem esconder o selo de IA.
- **O que muda:**
  - **Dono:** pode chamar o agente quando o TikTok "não entregar". Precisa mandar os prints do TikTok Studio pedidos
    no relatório e aprovar ou recusar o plano de ação.
  - **Sessões:** nada muda. O agente só propõe e não altera rotinas, skills nem agendamentos.

## 2026-11-29 — Gestor de processos também para games e guerra (Parte 2)
- **O que é:** o mesmo agente `gestor-de-processos` agora tem duas partes. A Parte 2 cobre as séries de games
  ("Fase por Fase") e de guerra ("Peça por Peça"), a publicação no Metricool (marca 8356514), o Kwai, o YouTube longo
  e o render no PC do dono. Ela fica na sessão principal e não mexe na Parte 1 (Negócio e Automação), nem a Parte 1
  nela. Junto vieram:
  - a Parte 2 de `docs/processos.md`: 23 regras vigentes (sem as revogadas), o fluxo de cada série, a 1ª auditoria,
    os indicadores e as propostas G1 a G4;
  - a trava `ferramentas/conferir_mural.py` passa a vigiar também `render_fila/LEIA.md` e `kwai/LEIA.md`, aceita a
    base como 1º argumento (ex.: `HEAD~1`) e usa `HEAD~1` quando a base não existe;
  - uma linha no `melhoria-continua`: ele cuida de conteúdo e métricas; processo é com o gestor;
  - avisos ⚠ em 15 trechos de regra revogada nas skills de games e de guerra, nos dois `config.md`, em
    `decisoes_do_dono.md` e no manual. Nada foi apagado.
- **No que ajuda:**
  - as regras que valem hoje ficam numa tabela só, em vez de espalhadas em 6 arquivos com decisões revogadas no meio;
  - quem lê a skill não segue mais regra velha (por exemplo, marca 8049742 ou guerra com 2 a 2,5 min);
  - custo de crédito, tempo de render, retrabalho e toques do dono passam a ter número.
- **O que muda:**
  - **Dono:** aprove ou recuse as propostas G1 a G4 (Parte 2). Regra nova continua sendo dita na conversa.
  - **Sessões de games, de guerra e do YouTube:** onde a skill tiver ⚠, vale a regra atual. Antes de push que mexa em
    skill, agente, CLAUDE.md, `render_fila/LEIA.md`, `kwai/LEIA.md` ou `ferramentas/`, escreva aqui e rode
    `python3 ferramentas/conferir_mural.py`.
  - **Claude do PC:** nada muda.

## 2026-11-29 — Limite do render no PC: 3 h → 6 h
- **O que é:** o pedido pode ficar até 6 h em `render_fila/em_andamento/` antes do plano B na nuvem (ou menos, se faltar menos de 4 h para o post). Decisão do dono, aplicada pela sessão de games em LEIA.md, CLAUDE.md e skills.
- **No que ajuda:** evita mandar para a nuvem um vídeo que o PC ainda está terminando.
- **O que muda:** sessões de games e guerra esperam até 6 h; o aviso ao dono continua obrigatório na troca.

## 2026-11-29 — Teste de 7 dias: TikTok com 2 vídeos por dia
- **O que é:** de 29/11 a 06/12 o TikTok recebe só games C (13:00) e guerra da tarde (18:00). Os outros 3 vídeos do dia seguem em YouTube, Facebook, Instagram e Kwai.
- **No que ajuda:** testa se o volume de 5 posts/dia está derrubando a entrega (queda de 25/11).
- **O que muda:** rotinas games A, games B e guerra da manhã tiram o TikTok do post; em 07/12 o especialista-tiktok compara e o dono decide.

## 2026-11-29 — TikTok só com games
- **O que é:** guerra sai do TikTok. No teste até 06/12, o TikTok recebe games C (13:00) e games B (21:30); games A (15:30) sai sem TikTok.
- **No que ajuda:** um tema só na conta (o algoritmo entende melhor o público) e menos posts por dia.
- **O que muda:** sessão de guerra tira o TikTok dos 2 posts; sessão de games tira o TikTok só da rotina A.

## 2026-11-29 — Guerra: 1 vídeo por dia (18:00)
- **O que é:** a série de guerra passa de 2 para 1 vídeo por dia, às 18:00, em YouTube, Facebook, Instagram e Kwai (sem TikTok). Decisão do dono na sessão de guerra.
- **No que ajuda:** menos posts competindo entre si e mais tempo de render para cada vídeo.
- **O que muda:** rotina da manhã desligada (não apagada); a da tarde começa às 13:20 de Cuiabá. Total do dia: 3 games + 1 guerra.

## 2026-11-29 — Render só no PC, sem nuvem
- **O que é:** acabou o plano B na nuvem. Se o PC suspender ou o Blender travar, o vigia dá ALERTA, o dono é avisado e a sessão espera o PC terminar.
- **No que ajuda:** todo vídeo sai em 30 FPS reais e 1080p, sem gastar horas de render na nuvem.
- **O que muda:** sessões de games e guerra não renderizam mais na nuvem; avisam o dono (no máximo a cada 1 h) e adiam o post se não der tempo.

## 2026-11-29 — Alerta do render repete a cada 30 min
- **O que é:** enquanto o render estiver parado (PC suspenso, Blender travado etc.), o aviso ao dono (PushNotification + linha na conversa) se repete a cada 30 min, e não mais a cada 1 h. Decisão do dono na sessão de guerra.
- **No que ajuda:** o dono vê os avisos no PC e reage mais rápido.
- **O que muda:** sessões de games e guerra repetem o alerta 2 vezes por hora (CLAUDE.md, LEIA, skills).

## 2026-11-29 — Worker reinicia o Blender congelado
- **O que é:** se o Blender ficar 20 min sem fazer quadro novo, o worker do PC o encerra e recomeça do quadro seguinte (até 3 vezes). Sugestão da sessão de games, aplicada na Parte 2.
- **No que ajuda:** Blender travado deixa de parar a fila; só vira ALERTA se travar 3 vezes ou o PC dormir.
- **O que muda:** nada para as sessões; o dono só precisa reabrir o renderizador uma vez para pegar a versão nova.

## 2026-11-29 — Games: formato "fundo do jogo"
- **O que é:** os vídeos de games passam a ter fundo com imagens e trechos oficiais do jogo/aparelho do assunto, com o Pixel num cartão pequeno e crédito na tela. Decisão do dono na sessão de games.
- **No que ajuda:** o espectador reconhece o jogo na hora; gancho visual mais forte.
- **O que muda:** a sessão de games baixa o fundo oficial e cria `fundo_jogo.json`; o compor.py liga o modo sozinho. Risco aceito pelo dono: Content ID/direitos autorais (pode limitar monetização de algum vídeo).

## 2026-11-29 — Fundo do jogo: só sites oficiais
- **O que é:** esclarecimento — o fundo nunca usa trechos baixados do YouTube (os termos proíbem); só material dos sites oficiais. Os vídeos de games continuam no YouTube Shorts.
- **No que ajuda:** evita violar os termos do YouTube.
- **O que muda:** nada nas redes; só a origem do fundo.

## 2026-11-29 — Prévia na nuvem, final no PC + aprovação do formato novo
- **O que é:** testes e prévias podem ser renderizados na nuvem em qualidade baixa para o dono ver; o vídeo final aprovado é sempre renderizado completo no PC. Vídeos no formato "fundo do jogo" (ou outro layout novo) vão para o dono aprovar antes de agendar. Decisões do dono na sessão de games.
- **No que ajuda:** o dono aprova rápido sem ocupar o PC, e nenhum formato novo vai ao ar sem ele ver.
- **O que muda:** sessão de games manda o vídeo ao dono e espera o ok antes de agendar os vídeos do formato novo.

## 2026-11-29 — Teste "tela dividida" nos games (até 06/12)
- **O que é:** os vídeos de games da semana usam a tela dividida — imagens oficiais em cima, Pixel em 3D embaixo, linha amarela na emenda e legenda logo acima dela —, em todas as redes. Decisão do dono na sessão de games.
- **No que ajuda:** o espectador vê o jogo de verdade e o Pixel explicando ao mesmo tempo; testa se segura mais que o formato atual.
- **O que muda:** a sessão de games monta `fundo_jogo.json` com `"layout": "dividida"` e manda cada vídeo ao dono antes de postar. Guerra continua no formato atual.

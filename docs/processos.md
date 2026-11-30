# Registro de processos

Duas partes, cada uma mantida pela sua sessão:
- **Parte 1 — Negócio Peça por Peça e Automação Peça por Peça** (sessão própria, perfil pessoal do dono).
- **Parte 2 — Games e Guerra** (sessão principal): séries "Fase por Fase" e "Peça por Peça", Metricool (marca 8356514),
  Kwai, YouTube longo e render no PC do dono. Fica no fim deste arquivo.

# Parte 1 — Negócio Peça por Peça e Automação Peça por Peça

Mantido pelo agente `gestor-de-processos` (`.claude/agents/gestor-de-processos.md`). Toda mudança de processo também
entra em `docs/mural-de-mudancas.md` (trava: `ferramentas/conferir_mural.py`). Lições ficam em `docs/aprendizados.md`.

## Regras vigentes

| # | Regra | Desde | Origem | Onde está aplicada | Trava |
|---|---|---|---|---|---|
| 1 | O Claude pode ler e gravar em toda a pasta "Área de Trabalho" do OneDrive (conector Microsoft 365). Excluir arquivo só com confirmação do dono. | 27/11 | dono (CLAUDE.md) | CLAUDE.md | não (permissão do conector) |
| 2 | Superpowers só na fase do produto (lendo o pacote antes), nunca na produção diária. | 25/11 | dono | CLAUDE.md, melhorias/decisoes_do_dono.md | não |
| 3 | Todo número tem 2 fontes. Valor que varia vai como faixa. Exemplo vai marcado com *. A fonte aparece na tela. | 27/11 | dono | empreendedorismo/LEIA.md, automacao-ia/LEIA.md, compor.py (chip_fonte) | não. Proposta P4 |
| 4 | Selo "Conteúdo gerado com IA" sempre na tela, mais o rótulo de IA ligado no Reel. | 24/11 | dono | motor/visual.py, LEIA (configurações do Reel) | não |
| 5 | Imagens só com licença livre para uso comercial: Pixabay, Unsplash (com crédito) ou Agência Brasil. Google Imagens não. Nenhuma marca em destaque. | 27/11 | dono | empreendedorismo/LEIA.md, BANCOS_DE_MIDIA.md, agente pesquisador-de-imagens | não |
| 6 | Voz: testes e prévias com edge-tts (grátis). O ElevenLabs (voz do dono) só entra na versão final aprovada, com 1 geração. Avisar se o saldo estiver abaixo de 15 mil créditos. | 27/11 | dono | empreendedorismo/LEIA.md (VOZ) | não |
| 7 | Qualidade acima do tempo de render: 3D em 1080x1920 cheio, 3D na maior parte das cenas e 2D só por cima. | 27/11 | dono | empreendedorismo/LEIA.md, motor/estudio3d.py | não |
| 8 | O 1º quadro já mostra o gancho completo. Toda entrega leva capa.jpg. | 27/11 | dono | empreendedorismo/LEIA.md | não |
| 9 | Postar como Reel, sempre manual pelo dono, no perfil pessoal. Entrega no lote semanal: pasta da semana no OneDrive e .txt com links do Picsart, título e legenda. | 27/11 | dono | empreendedorismo/LEIA.md, COMO_AGENDAR.md, entregas/ | não |
| 10 | Configurações do Reel: rótulo de IA, Monetização, story, playlist "Negócio Peça por Peça", Turbinar desligado. Produto de afiliado só se tiver relação com o tema. Lembrete em toda entrega. | 28/11 | dono | empreendedorismo/LEIA.md | não |
| 11 | A série é desvinculada da sessão principal: não mandar resumo nem mensagem para outras sessões. | 27/11 | dono | PROXIMA_SESSAO.md, melhorias/decisoes_do_dono.md | não |
| 12 | Automação: CTA "Comenta AUTOMAÇÃO", formatos alternados (vídeo 3D, carrossel, imagem), render final no PC do dono com QUALIDADE=pc. | 28/11 | dono | automacao-ia/LEIA.md, motor/estudio3d.py | não |
| 13 | Ramo `claude/nifty-noether-jtt32a`, com fetch + merge antes de cada push. Sem PR e sem force-push. | 27/11 | dono | instrução da sessão | não |
| 14 | Nunca mostrar o valor de chave de API nem pedir para o dono colar chave no chat. | 27/11 | dono | instrução da sessão | não |
| 15 | Responder sempre em português. | 28/11 | dono | instrução da sessão | não |
| 16 | Nada que gaste dinheiro ou crédito sem aprovação do dono na conversa. Não apagar nada sem perguntar. | 29/11 | dono | CLAUDE.md, agente gestor-de-processos | não |
| 17 | Regra nova do dono vai para o agente gestor-de-processos, que registra, aplica, trava e escreve no mural. Toda mudança de processo ganha entrada no mural. | 29/11 | dono | CLAUDE.md | **sim**: `ferramentas/conferir_mural.py` |
| 18 | Quando um render trocar entre o PC e a nuvem (plano B ou volta), avisar o dono na hora: notificação no celular e uma linha na conversa, com vídeo, de onde para onde, motivo e novo horário. Vale para qualquer sessão. | 29/11 | dono (via outra sessão, CLAUDE.md) | CLAUDE.md, render_fila/LEIA.md | não |
| 19 | Render final das séries da Parte 1 vai pela fila do PC (`render_fila/`, pedido `tipo: parte1`), criado só por `ferramentas/pedir_render_pc.py`. | 29/11 | dono (P1) | render_fila/worker.py, render_fila/LEIA.md | **sim**: o pedido só é criado se os portões passarem |
| 20 | Portões do dono: roteiro aprovado antes de voz de teste e cena; prévia aprovada antes do ElevenLabs; render final só com roteiro, prévia e voz final registrados. | 29/11 | dono (P2) | agente gestor-de-processos, status.md | **sim**: `ferramentas/conferir_portoes.py` |
| 21 | Toda entrega tem `status.md` no modelo `docs/modelo_status.md`, com data, decisão e motivo em cada etapa. | 29/11 | dono (P3) | docs/modelo_status.md | **sim**: `conferir_portoes.py` bloqueia sem status.md |

## Fluxo atual (resumo)

Pauta (`pauteiro-empreendedorismo`) → roteiro com 2 fontes por número → **dono aprova o roteiro** → voz de teste edge-tts, palavras.py e alinhar.py (legendas.json) → tex.py e cena.py (3D) → prévia 540x960 com passo 2 na nuvem e compor.py previa → **dono aprova a prévia** → voz final no ElevenLabs (1 geração) e realinhar → render final 1080x1920 (PC com QUALIDADE=pc ou nuvem) → compor.py final, capa.jpg e QC → Picsart e .txt da semana no OneDrive → **dono posta** (Reel, playlist, configurações) → métricas pelo Windsor → retrospectiva do gestor-de-processos.

## Auditoria

| Data | Entrega | Desvio | Correção |
|---|---|---|---|
| 29/11 | Bastidores Balles Tech (02) | Voz, legendas e render completos (74,8 s) feitos antes de o dono aprovar a pauta e o roteiro. O vídeo foi reprovado e ~1 h de produção foi para o lixo. | Na automação 01 o roteiro já passou pelo dono antes da voz. Proposta P2 formaliza esse portão. |
| 29/11 | Açaí (01) | O 1º quadro mostrava "R$ 0,00" e o Facebook usou como miniatura. | Corrigido: regra 8 (27/11), aplicada no Pix e na automação 01. |
| 29/11 | Pix x maquininha | Não há `status.md` na pasta. As aprovações (roteiro, prévia, voz final) não ficaram registradas com data e motivo, só aparecem no git log. | Criado `status.md` retroativo a partir do git. Modelo de status para as próximas: proposta P3. |
| 29/11 | Automação 01 | Também não havia `status.md`. | Criado `automacao-ia/producao/01-whatsapp-22h/status.md`. |
| 29/11 | Pesquisa de imagens | O agente `pesquisador-de-imagens` e o BANCOS_DE_MIDIA usam `PIXABAY_API_KEY`/`UNSPLASH_ACCESS_KEY`, mas o ambiente "Tutoriais" tem `PIXABAY_KEY`/`UNSPLASH_KEY`. A busca falharia em silêncio. | Baixo risco, aplicado: o agente e os docs aceitam os dois nomes. |
| 29/11 | Pix (render) | Duas correções de compatibilidade com Blender 4.2 e Blender 5 no PC (nome do EEVEE, fcurves). Houve confusão com o Blender da Steam. | O motor já aceita as duas versões. O caminho do Blender 4.2 está no automacao-ia/LEIA.md. Lição em aprendizados. |
| 29/11 | Sessão | Respondi em inglês uma vez (28/11). | Regra 15 registrada. |

## Indicadores

Fonte: `git log` (horário do commit, fuso da nuvem). "Corrido" inclui a noite. O tempo de espera pelo dono não está
registrado: o `status.md` passa a guardá-lo (P3).

| Entrega | Início → fim | Ciclo | Commits | Voltas / rodadas | Custo | Resultado | Toques manuais do dono |
|---|---|---|---|---|---|---|---|
| 01 Açaí no iFood | 27/11 15:20 → 18:45 | 3 h 25 | 4 | 0 voltas no conteúdo; miniatura ruim depois de postar | sem registro de créditos | postado pelo dono (confirmado 29/11); métricas: sem dados (Windsor: Facebook desconectado, Instagram não ligado) | aprovar, postar |
| 02 Bastidores Balles Tech | 27/11 17:54 → 19:00 (reprovado) | 1 h 06 | 4 | 2 correções de dado (fechamento, custo por cliente), depois reprovado | voz grátis; render na nuvem | **descartado (100 % retrabalho)** | passar dados, avaliar |
| Pix x maquininha | 27/11 19:20 → 28/11 21:06 | 25 h 46 corrido | 11 | 1 volta no gancho; 1 ajuste no ranking; 2 correções de Blender | ElevenLabs 1 geração; render na nuvem | postado pelo dono em 28/11; métricas: sem dados | aprovar roteiro, gancho e prévia; postar; configurar o Reel |
| Automação 01 WhatsApp 22h | 28/11 21:46 → em andamento | — | 4 | 2 rodadas da demo de qualidade (1ª sem diferença visível); roteiro aprovado de 1ª | voz grátis até agora; prévia na nuvem (~1 h para 765 quadros a 540p) | — | aprovar roteiro; vai colar o comando de render no PC |

Render (medido): nuvem ≈ 1 min por quadro (24 amostras, 1080p, 4 núcleos); PC ≈ 1,3 s por quadro (16 amostras), cerca de 37x mais rápido. O custo do perfil QUALIDADE=pc na GPU ainda não foi medido.

## Propostas

| # | Problema | Proposta | Ganho | Esforço | Status |
|---|---|---|---|---|---|
| P1 | O render final no PC depende de o dono colar comandos no Claude do PC e devolver os quadros: são 2 a 3 toques manuais por vídeo, mais espera. A nuvem leva ~1 min por quadro, contra 1,3 s no PC. A fila `render_fila/` (worker.py) já roda no PC para games e guerra, mas só entende o formato de cena deles. | Automatizar: o worker passa a aceitar um pedido "genérico", com cena, argumentos, variáveis (QUALIDADE=pc) e o compor.py da própria pasta. A nuvem só cria o .json em `render_fila/pendente/`, e o PC renderiza, compõe e devolve o link do Picsart sozinho. | Zero toques do dono no render. O final sai em ~1 h no PC em vez de ~30 h na nuvem. A prévia também pode ir para o PC (~10 min). | médio (mexe no worker.py compartilhado; testar com 1 pedido) | **feita** (aprovada pelo dono 29/11) |
| P2 | O bastidores foi produzido inteiro e reprovado (~1 h perdida). O gancho do Pix voltou depois da narração de teste. | Padronizar 2 portões com trava: (a) o dono aprova pauta e roteiro **antes** de voz e cena; (b) o dono aprova a prévia **antes** do ElevenLabs. `ferramentas/conferir_portoes.py` bloqueia render final e ElevenLabs se o `status.md` não tiver as aprovações com data. | Elimina produção descartada e protege os créditos. | baixo | **feita** (aprovada pelo dono 29/11) |
| P3 | Nenhuma entrega de produção tinha `status.md`. Tempo de espera pelo dono, decisões e motivos não estão registrados, então não dá para medir o gargalo. | Modelo `docs/modelo_status.md` (etapa, entrada, saída, pronto quando, data, decisão, motivo, custo). O gestor confere ao fim de cada etapa. | Indicadores reais (espera, custo) e auditoria automática. | baixo | **feita** (aprovada pelo dono 29/11) |
| P4 | A regra "2 fontes por número" é conferida só de olho. | Trava `ferramentas/conferir_fontes.py`: todo número do `narracao_tts.txt` precisa aparecer no `roteiro.md` com 2 fontes. | Evita postar número sem fonte num perfil monetizado. | médio | proposta |
| P5 | As métricas dos vídeos estão "sem dados": no Windsor, o Facebook está desconectado e o Instagram não está ligado. | O dono reconecta as duas contas (2 links já enviados). Depois, relatório semanal automático na revisão de segunda. | Decidir pauta e formato com número, não com palpite. | baixo (5 min do dono) | proposta |
| P6 | Em 30/11 o PC parou 2 h 28 min (03:07–05:35Z) e, religado, o worker não retomou o pedido que estava em `em_andamento/`. Foi preciso devolvê-lo à mão para `pendente/`. | Ao ligar, o `worker.py` procura em `em_andamento/` um pedido com `worker` igual ao nome do próprio PC e o retoma (a cena pula os quadros prontos). Lembrete de energia "nunca suspender" no LEIA da fila. | Sem toque manual depois de queda ou suspensão; menos horas paradas. | baixo (mexe no worker compartilhado; testar com pedido falso) | proposta |

# Parte 2 — Games e Guerra (sessão principal)

Mantida pelo `gestor-de-processos` na sessão principal. Fontes: `melhorias/decisoes_do_dono.md` (vale a decisão mais
recente), `CLAUDE.md`, as skills `games-fase-por-fase` e `tiktok-peca-por-peca` (as seções "decisão do dono" do fim
valem acima do texto antigo), `render_fila/LEIA.md`, `kwai/LEIA.md`, `tiktok-geopolitica/config.md`,
`serie-games/config.md`, os `status.md`, `render_estado.txt`, `render_fila/pronto/*.json`, os `historico.md` e o
`git log`. Aprendizados: `produto/MANUAL_DA_AUTOMACAO.md`. Conteúdo e métricas: agente `melhoria-continua`
(`melhorias/backlog.md`).

## Regras vigentes (Parte 2)

Só o que vale hoje (29/11). Regra revogada não entra; a revogação aparece em "Origem" quando ajuda.

| # | Regra | Desde | Origem | Onde está aplicada | Trava |
|---|---|---|---|---|---|
| V1 | Publicar só na marca do Metricool **geffersonballes1 (blogId 8356514)**, fuso America/Cuiaba. Nunca 8049742 (ballestech), 8357037 (laycmballes) nem 8368938 (marca 4). | 26/11 | dono, decisoes 25/11 e 26/11 (decisão final; revoga a ballestech, o post na laycmballes e o canal de futebol na marca 4) | skills (MARCAS), produto/youtube/historico.md | **sim** (29/11): hook `ferramentas/conferir_post.py` barra blogId ≠ 8356514 |
| V2 | Um post por vídeo, nas duas séries, com 4 redes: TikTok + YouTube Shorts + Facebook Reel (página Peça por Peça) + Instagram Reel (@pecaporpeca95). YouTube: games GAMING, futebol SPORTS, guerra NEWS_POLITICS. | 25/11 | dono, decisoes 25/11 (revoga "guerra só no TikTok" e "Instagram não", de 23/11) | skills (MARCA E REDES, YOUTUBE NA GUERRA, INSTAGRAM) | em parte (29/11): `conferir_post.py` barra TikTok fora da regra (V24); as outras 3 redes, não |
| V3 | Publicação automática (`autoPublish` true), sem aprovação do dono a cada post. Portões obrigatórios: fatos ⛔, conformidade ⛔ e QC ⛔. Se um reprovar, não agenda e avisa o dono. | 23/11 | dono, decisoes 23/11 | skills (passo 7), agente publicador | não |
| V4 | 3 vídeos de games + 2 de guerra por dia. Games às 13:00, 15:30 e 21:30; guerra às 10:00 e 18:00. Guerra pronta depois do horário vai para "assim que ficar pronto" (+~15 min). | 24/11 e 26/11 | dono, decisoes 24/11 e 26/11 | serie-games/config.md, tiktok-geopolitica/config.md, skill de guerra | não |
| V5 | Games A (15:30) é a notícia de games do dia (prioridade GTA 6), pelo agente `noticias-games`. Pauta pedida pelo dono (`pautas_do_dono.md`) vem antes do radar. | 25/11 | dono, decisoes 25/11 e 26/11 | skill de games (VÍDEO DE NOTÍCIA), agente noticias-games | não |
| V6 | Voz: **games = voz clonada do dono** no ElevenLabs (eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, nunca repetir a chamada; sem crédito → Antonio e aviso ao dono). **Guerra = Antonio** (edge-tts `pt-BR-AntonioNeural`, +12 %), sem ElevenLabs. | 25/11 e 26/11 | dono, decisoes 25/11; "voz do dono em tudo" (26/11) cancelada no mesmo dia | skills (VOZ), serie-games/config.md | em parte (29/11): hook `ferramentas/trava_elevenlabs.py` barra `generations_count` > 1 e o mesmo texto em 24 h (voz e Antonio: não) |
| V7 | Duração: **guerra 75 a 90 s** (190–230 palavras, 6–8 cenas); games 60 a 80 s. | 26/11 | dono, decisoes 26/11 (revoga 2–2,5 min da guerra) | skill de guerra (DURAÇÃO), serie-games/config.md | não (portão QC ⛔ manual). 29/11: `controle-de-qualidade` e `roteirista` corrigidos para 60–80 / 75–90 s |
| V8 | Selo "Conteúdo gerado com IA" sempre na tela, mais a declaração de IA nas redes (`isAigc`, `isAiGeneratedContent`, `isAiGenerated`). | 24/11 | dono, decisoes 24/11 | compor.py (selo automático), skills (passo 7) | selo: automático no compor.py; flags do post: **sim** (29/11), `conferir_post.py` |
| V9 | Pedido de like no fim de todo vídeo (games na voz do dono, guerra no Antonio) e áudio com voz tratada, trilha por clima e efeitos (trilha −16 dB, efeitos ×0,3). | 24/11 | dono, decisoes 24/11 | compor.py, motor/audio.py | automático no compor.py |
| V10 | **Anti-borda** em todo vídeo novo (vinheta suave + grão). Na cena, nada de faixa de cor única no topo ou na base. | 26/11 | dono, alerta do Facebook 26/11 | compor.py (automático), skills (ANTI-BORDA) | automático no compor.py |
| V11 | Visual: guerra no estilo B (miniatura realista, `REALISTA=1`); games no estilo C (cartoon com o mascote Pixel) em **nível 2** (contorno, luz de contorno, cor viva, fundo desfocado). | 23/11 e 25/11 | dono, decisoes 23/11 e 25/11 | lowpoly.py, cartoon.py (`modo_cartoon()` já aplica o nível 2) | automático no motor |
| V12 | Marca no fim de todos os vídeos: PEÇA POR PEÇA. "Fase por Fase" é só o nome interno dos games. | 25/11 | dono, decisoes 25/11 | compor.py (`marca_canal`) | automático no compor.py |
| V13 | Render **somente** no PC do dono (worker reinicia o Blender sozinho se congelar 20 min, até 3x) (`render_fila/`, 1080x1920, 30 fps). **Sem plano B na nuvem** (dono, 29/11): o vigia dá ALERTA (20 min sem pegar, 30 min sem batimento, 6 h, erro, pouco tempo para o post), a sessão avisa o dono (repetindo a cada 30 min enquanto durar) e espera; post adiado se preciso. | 28/11, revisada 29/11 | dono | CLAUDE.md, render_fila/LEIA.md, skills (SÓ PC) | **sim**: vigia + hook `ferramentas/bloquear_render_nuvem.py` (barra `blender … range` completo de games/guerra na nuvem) |
| V14 | Toda troca de render PC → nuvem (ou volta ao PC) é avisada ao dono na hora: notificação no celular (PushNotification, se houver) + uma linha na conversa, com vídeo, de onde para onde, motivo e novo horário. Vale para qualquer sessão. | 28/11 | dono, CLAUDE.md | CLAUDE.md, render_fila/LEIA.md, skills | em parte: o `vigiar_render.py` imprime o texto pronto do aviso quando dá PLANO B; mandar continua com a sessão (G1 feita) |
| V15 | Kwai: postagem manual pelo dono. Todo vídeo novo de games e guerra entra em `kwai/fila.json` com 🛒 produto sugerido de tecnologia/informática ligado ao tema (termo do Kwai Shop). Entrega do arquivo original pelo chat, com a legenda pronta (o dono não baixa o Picsart no iPhone). Vídeo que só faz sentido no TikTok fica fora. | 25/11 e 27/11 | dono, decisoes 25/11; kwai/postados.md 27/11 | kwai/LEIA.md, kwai/postados.md, skills (KWAI) | não |
| V16 | Nada de cortes de vídeos de terceiros (nem gameplay ou trailer) e nada de arte, personagem ou logo de jogo. Futebol: proibido cortar jogos; sem escudo, logo ou rosto real; vai no YouTube do Peça por Peça (SPORTS). | 23/11 a 26/11 | dono, decisoes 23/11, 25/11 e 26/11 | skill de games (conformidade), revisor-de-conformidade | portão ⛔ de conformidade (manual) |
| V17 | Checagem: cada número ou data com 2 fontes; fonte única vira "segundo X" ou sai. Guerra com tom neutro (atribuir posições). | 23/11 | skills (portão ⛔ do verificador-de-fatos) | skills (passo 2), verificador-de-fatos | portão ⛔ (manual) |
| V18 | YouTube: meta do nível 1 (500 inscritos + 3.000 h em longos); longos semanais montados dos Shorts, agendados sem rascunho, às 08:00 e 20:00. Proibido comprar views ou inscritos. | 25/11 e 26/11 | dono, decisoes 25/11; produto/youtube/historico.md 26/11 | produto/youtube/ | não |
| V19 | A série de empreendedorismo é desvinculada da sessão principal: não acompanha, não comenta, não troca mensagem. | 27/11 | dono, decisoes 27/11 | decisoes_do_dono.md, este registro (Parte 1 separada) | não |
| V20 | Nada que gaste dinheiro ou crédito sem o "ok" do dono na conversa. Não apagar nada sem perguntar; no OneDrive, ler e gravar na Área de Trabalho está liberado, excluir só com confirmação. | 29/11 | dono, CLAUDE.md | CLAUDE.md, agente gestor-de-processos | em parte (29/11): `trava_elevenlabs.py` pede o ok do dono antes de repetir geração paga |
| V21 | Superpowers só na fase do produto (ler o pacote antes), nunca na produção diária. | 25/11 | dono, decisoes 25/11 | CLAUDE.md | não |
| V22 | Ramo `claude/nifty-noether-jtt32a` para todas as sessões, com fetch + merge antes de cada push. Sem PR e sem force-push. | 25/11 | dono, decisoes 25/11 (sessões separadas) | instrução das sessões | não |
| V23 | Regra nova do dono vai para o `gestor-de-processos`. Toda mudança de processo ganha entrada no mural. | 29/11 | dono, CLAUDE.md | CLAUDE.md, agente gestor-de-processos | **sim**: `ferramentas/conferir_mural.py`, automático antes de todo `git push` do Claude (hook `antes_do_push.py`, 29/11); vigia também `.claude/settings.json` |
| V24 | **TikTok só games, 2/dia** (teste 29/11 a 06/12): só games C (13:00) e games B (21:30) vão ao TikTok; games A sai sem TikTok; **guerra fora do TikTok** (segue YouTube, Facebook, Instagram, Kwai). | 29/11 | dono, diagnóstico especialista-tiktok | skills (TESTE TIKTOK / GUERRA FORA DO TIKTOK) | **sim** (29/11): `conferir_post.py` (regras em `ferramentas/regras_post.json`, validade do teste 06/12) |
| V25 | **Guerra: 1 vídeo por dia**, às 18:00, em YouTube Shorts, Facebook, Instagram e Kwai (TikTok sem guerra). Rotina da manhã desligada; a da tarde começa 13:20 Cuiabá para caber na fila do PC. | 29/11 | dono, na sessão de guerra | skill tiktok-peca-por-peca (UM VÍDEO POR DIA), trigger trig_018ZKVhcPBmQZssDAimkcPya | não |
| V26 | **Games: formato "fundo do jogo"** — fundo com imagens/trechos oficiais do próprio assunto (CS2 → Valve/Steam; GTA 6 → site/Newswire da Rockstar; PS5 → Sony), só dos sites oficiais (nada baixado do YouTube), Pixel num cartão pequeno à esquerda e crédito na tela; os vídeos seguem no YouTube Shorts. Substitui o limite antigo (≤3 s por trecho, ≤8 s no total). Dono aceitou o risco de Content ID. | 29/11 | dono, na sessão de games | skill games-fase-por-fase (FUNDO DO JOGO), compor.py (fundo_jogo.json) | não |
| V27 | **Prévia na nuvem, final no PC:** renders de TESTE/prévia podem ser feitos na nuvem em qualidade baixa para o dono aprovar; a versão aprovada é renderizada completa no PC (o "só PC" vale para o vídeo final). | 29/11 | dono, na sessão de games | CLAUDE.md (Render), render_fila/LEIA.md, skills | **sim** (29/11): `bloquear_render_nuvem.py` deixa passar `preview` e PCT≤50 (PASSO≥2 sozinho bloqueado desde 29/11, dono) |
| V28 | **Formato novo → aprovação antes de postar:** vídeo no formato "fundo do jogo" (ou outro layout novo, como a tela dividida em teste) vai para o dono aprovar antes de agendar. | 29/11 | dono, na sessão de games | skill games-fase-por-fase (FUNDO DO JOGO) | não |
| V29 | **Teste "tela dividida" nos games** (29/11 a 06/12, todas as redes): metade de cima = imagens/vídeos oficiais do assunto (de preferência verticais, objeto inteiro, nada baixado do YouTube); metade de baixo = cena 3D do Pixel; linha amarela na emenda; legenda logo acima da emenda. Técnica: `fundo_jogo.json` com `"layout": "dividida"`. Cada vídeo vai ao dono aprovar antes de postar (V28). | 29/11 | dono, na sessão de games | skill games-fase-por-fase (TELA DIVIDIDA), compor.py, montar_fundo_jogo.py | não |
| V30 | **Radar viral diário + desmontar viral:** às 07:30, na sessão do YouTube, a skill `radar-viral` roda `ferramentas/radar_viral.py` (YouTube público, vídeos da semana por views: games ≥ 1 mi, guerra ≥ 300 mil, tecnologia ≥ 500 mil, lives fora; não baixa vídeo) e grava o TOP 5 DO DIA em `radar_viral/AAAA-MM-DD.md` e os padrões em `radar_viral/padroes.md`. As sessões de games e guerra leem o TOP 5 antes da pauta (pedido direto do dono e notícia urgente na frente). Viral mandado pelo dono → `ferramentas/desmontar_viral.py` → ficha em `referencias/estilos/<nome>/`. Copiar só a estrutura (nunca imagem, voz, personagem ou texto de terceiros); não baixar vídeo de terceiros do YouTube ou TikTok; formato novo só vai ao ar com aprovação do dono (V28). | 29/11 | dono, sessão do YouTube ("precisamos bombar e viralizar também") | skill radar-viral, skills games-fase-por-fase e tiktok-peca-por-peca (passo 1), rotina 07:30 da sessão do YouTube | em parte: o `radar_viral.py` não baixa vídeo por construção; leitura do TOP 5 e cópia só da estrutura, não |

## Fluxo atual (resumo, Parte 2)

- **Radar viral (07:30, sessão do YouTube):** `radar_viral.py` → TOP 5 em `radar_viral/<data>.md` + `padroes.md` → commit e push → 1 linha à sessão principal. Viral do dono → `desmontar_viral.py` → ficha em `referencias/estilos/<nome>/` → dono aprova.
- **Games:** pauta (`pautas_do_dono.md` → TOP 5 do radar viral → `noticias-games` na A, `cacador-de-tendencias` na B e na C) → fatos ⛔ → roteiro 60–80 s → crítica e português → conformidade ⛔ → voz do dono no ElevenLabs (1 geração) → palavras e legendas → cena cartoon nível 2 e prévias → pedido na fila do PC (vigia; ALERTA = aviso ao dono, sem nuvem) → compor (capa, selo, like, trilha, anti-borda) → QC ⛔ → Picsart → Metricool 8356514 (trava `conferir_post.py`; TikTok só 13:00/21:30 até 06/12) → historico + Kwai → commit e push.
- **Guerra:** pauta (`pautas_do_dono.md` → TOP 5 do radar viral → `cacador-de-noticias` → `editor-de-pauta`) → fatos ⛔ → roteiro 75–90 s → crítica e português → conformidade ⛔ → voz Antonio (edge-tts) → palavras e legendas → cena estilo B e prévias → pedido na fila do PC (vigia; ALERTA = aviso ao dono, sem nuvem) → compor → QC ⛔ → Picsart → Metricool 8356514 sem TikTok às 18:00 (ou assim que ficar pronto; trava `conferir_post.py`) → historico + Kwai → commit e push.
- **Render no PC:** `render_fila/pendente/<id>.json` → worker do PC pega (`em_andamento/`) → render 1080x1920 a 30 fps → Picsart → `pronto/<id>.json` com `url`, `min_render` e `status` → a sessão baixa e faz o QC.
- **Kwai:** vídeo agendado → `kwai/fila.json` com produto → `gerar_doc.py` → OneDrive → arquivo pelo chat → **dono posta no app** → `kwai/postados.md`.
- **YouTube longo:** Shorts publicados → longo semanal montado na sessão do YouTube → Metricool sem rascunho → `produto/youtube/historico.md`.

## Auditoria (Parte 2)

| Data | Entrega | Desvio | Correção |
|---|---|---|---|
| 29/11 | Skills e configs | 15 trechos com regra revogada escritos como vigentes: games §7 (blogId 8049742, só TikTok + YouTube), "like (Antonio)" nos games, descrição e meta da guerra (2–2,5 min, 3 por dia), roteiro de 330–420 palavras e QC de 1:50–2:50 (um vídeo de 85 s seria reprovado), "REDES 23/11: guerra só TikTok", config de games ("Instagram: NÃO", "TikTok + YouTube"), config de guerra (imagens do ElevenLabs, plano grátis), decisoes ("Instagram: não"), manual (2–2,5 min). | Baixo risco, aplicado: cada trecho ganhou um aviso ⚠ com a regra atual. Nada foi apagado. A limpeza completa é a proposta G2. |
| 29/11 | Todas as regras | Das 23 regras vigentes, só V23 tem trava. V8 (selo), V9, V10, V11 e V12 são cumpridas pelo código. Marca, redes, flags de IA, duração, voz e Kwai são conferidos só de olho. | Propostas G1 e G2. |
| 29/11 | Status das entregas | 9 de 31 pastas de produção não têm `status.md` (6 de games e 3 de guerra, de 23 a 25/11). Os `status.md` que existem não têm data e hora de cada etapa, nem registro de aprovação. Os tempos só aparecem em `render_estado.txt`. | Proposta G4 (modelo de status). Não criei status retroativo para não inventar dado. |
| 29/11 | Inspetores nucleares (25/11) | O `status.md` diz "voz Antonio, post 18:00, só TikTok", mas o vídeo foi refeito com a voz do dono (ElevenLabs, ~158 s) e saiu às 20:00 nas 4 redes. Na época a regra da guerra era Antonio. Não há registro no repositório da aprovação desse gasto de crédito. | Aprovação não registrada. Proposta G4: o status guarda a decisão do dono, com data, quando houver gasto. |
| 29/11 | Pedestres do GTA 6 (25/11) | A narração saiu no Antonio (permissão do ElevenLabs bloqueada no agente) e o like na voz do dono: vozes misturadas. Render refeito. | Já corrigido no vídeo (re-render). Lição já está no backlog. |
| 29/11 | Fila do PC | Em `render_fila/*.json`, `criado` está em UTC e `inicio`/`fim` em horário de Cuiabá (bloqueio naval: criado 14:52, início 14:40). Assim não dá para medir a espera nem conferir os 20 min do plano B. | Proposta G1 (o worker é compartilhado com a Parte 1, então precisa de ok). |
| 29/11 | Jogo do Ano (games, post 29/11 13:00) | Em `em_andamento/` desde 22:05 UTC de 28/11. O limite de 3 h vence às 01:05 UTC (21:05 em Cuiabá). Nenhum vigia automático confere o limite. | Avisado no resumo à sessão principal. Proposta G1. |
| 29/11 | Kwai | Todos os vídeos agendados entraram na fila (29 itens; a LIVE ficou fora, como manda a regra). Só 5 foram postados (17 %), todos em 27/11. | Proposta G3. |
| 29/11 | Metas por dia | Games: 2 de 3 em 23/11, 24/11 e 28/11. Guerra: 0 de 2 em 24/11. | Para o `melhoria-continua` e a sessão principal acompanharem. |
| 29/11 | Travas (G2) | Das 29 regras, só V13 e V23 tinham trava. QC reprovaria todo vídeo certo (2:00–2:50); roteirista pedia 380–480 palavras; skills e LEIA do render ainda mandavam plano B na nuvem. | Feito com o ok do dono: 5 hooks + 1 aviso de sintaxe; V1, V8, V13, V23, V24 e V27 com trava; V2, V6 e V20 em parte. QC, roteirista, skills e LEIA corrigidos. |
| 29/11 | Gestor de processos | Duas sessões criaram o gestor ao mesmo tempo. A versão da Parte 1 dizia "games e guerra: não mexa". | Agente reescrito com duas partes, sem mudar as regras da Parte 1. |

## Indicadores (Parte 2)

Fonte: pastas de produção (data da pasta), `historico.md`, `render_estado.txt`, `render_fila/pronto/*.json`,
`status.md`, `kwai/` e `git log`, até 29/11 00:00 UTC.

| Indicador | Valor | Observação |
|---|---|---|
| Vídeos por dia — games (meta 3) | 23/11: 2 · 24/11: 2 · 25/11: 4 · 26/11: 5 · 27/11: 3 · 28/11: 2 → **média 3,0** | 18 vídeos em 6 dias (inclui a LIVE e o teste de futebol) |
| Vídeos por dia — guerra (meta 2) | 23/11: 3 · 24/11: 0 · 25/11: 2 · 26/11: 3 · 27/11: 2 · 28/11: 2 → **média 2,0** | 12 vídeos em 6 dias |
| Render na nuvem — games | **147 min por vídeo** (11 vídeos, de 121 a 168 min) | 540x960, PASSO=2. VAR e inspetores ficaram fora (registro parcial) |
| Render na nuvem — guerra | **82 min por vídeo** (6 vídeos, de 58 a 111 min) | |
| Render no PC do dono | **23,0 min** (bloqueio naval, 2.691 quadros) e **26,3 min** (teste dos pedestres, 1.883 quadros) | 1080x1920 e 30 fps reais: ~6x mais rápido que a nuvem, com o dobro de quadros |
| Espera na fila da nuvem | 3 de 11 vídeos de games esperaram 32, 40 e 148 min a trava de render | No PC: não dá para medir (horários misturados, ver Auditoria) |
| Plano B acionado | 0 (2 pedidos prontos no PC e 1 em andamento desde 28/11) | |
| Créditos do ElevenLabs — games | **16.371 créditos em 13 vídeos com registro, média 1.259 por vídeo** (de 1.039 a 1.393) | No ritmo de 3 por dia, ~113 mil por mês, ~91 % do plano (~124 mil). Anti-cheat e pedestres: sem registro |
| Créditos do ElevenLabs — guerra | Inspetores nucleares (25/11), narração refeita com a voz do dono, ~158 s: **~2.900 créditos (estimativa** por segundo dos games) | Único vídeo de guerra com ElevenLabs. Retrabalho: o Antonio já estava pronto |
| Decisões revertidas (marca, voz, canal) | **8 revogações em 23–26/11; 3 desfeitas no mesmo dia** (post na laycmballes, canal de futebol na marca 4, voz do dono na guerra) | Marca: 8049742 → 8356514. Canal: guerra só TikTok (23/11) → 4 redes (25/11). Instagram: não → sim. Duração da guerra: 2–2,5 min → 75–90 s |
| Posts refeitos ou com mídia trocada | **8 posts com mídia trocada** pela anti-borda (26/11); **2 vídeos re-renderizados** por troca de voz (pedestres e inspetores); 1 vídeo trocado pela v2 (defesa antiaérea, 23/11); 1 retomada parcial (jogo comprado, anti-borda) | |
| Toques manuais do dono — decisões na conversa | ≈3 (23/11) · ≈5 (24/11) · ≈13 (25/11) · ≈9 (26/11) · 0 (27/11) · 2 (28/11) | Contagem das linhas de `decisoes_do_dono.md` da Parte 2 |
| Toques manuais do dono — Kwai | 5 posts em 27/11; **24 vídeos esperando** | Sem registro de tempo por post |
| Toques manuais do dono — Meta Business Suite | sem registro | Proposta G4: anotar no status |
| Toques manuais do dono — PC | instalar o worker, trocar o Blender (3 voltas na fila em 28/11 até o 4.2) | |
| Horas do dono | sem registro | Proposta G4 |

## Propostas (Parte 2)

| # | Problema | Proposta | Ganho | Esforço | Risco | Status |
|---|---|---|---|---|---|---|
| G1 | Render na nuvem leva 147 min por vídeo de games e 82 de guerra, contra 23–26 min no PC. 3 de 11 vídeos de games ficaram até 148 min na fila. O plano B (20 min / 3 h / erro) e o aviso ao dono dependem de alguém olhar a pasta, e os horários do `.json` estão misturados (UTC e Cuiabá). | **Automatizar:** `ferramentas/vigiar_render.py`, só leitura, que diz "ok", "esperando" ou "PLANO B" com o texto do aviso pronto (vídeo, de onde para onde, motivo, novo horário). As rotinas rodam o vigia a cada ~5 min enquanto esperam. O worker passa a gravar tudo em UTC e um batimento (último quadro feito). | Plano B e aviso nunca esquecidos; espera medida; ~2 h de máquina a menos por vídeo de games enquanto o PC estiver ligado. | baixo (vigia) + baixo-médio (worker, testar com 1 pedido) | baixo. O worker é compartilhado com a Parte 1: precisa do ok do dono | **feita** (aprovada pelo dono 29/11): `ferramentas/vigiar_render.py`, worker com UTC + batimento + desistência no plano B, LEIA e skills atualizados |
| G2 | 15 trechos de regra revogada nas skills e configs. 8 revogações em 4 dias, 3 no mesmo dia. As regras de publicação estão espalhadas em 6 arquivos e nada confere o post antes de agendar. | **Eliminar + padronizar:** reescrever as 2 skills com um bloco único "Regras vigentes" no passo 0 (apontando para esta tabela) e levar o texto revogado para um histórico no fim, sem apagar. Trava `ferramentas/conferir_post.py`, rodada antes do `createScheduledPost`: blogId 8356514, as 4 redes, flags de IA, autoPublish, duração da série e a voz certa no status. | Fim do risco de post na marca errada (duplicado) e de QC reprovar vídeo certo. Menos texto para cada sessão ler. | médio (~1 h + teste da trava) | baixo-médio: as skills são usadas por 3 sessões. Fazer fora do horário de produção, com entrada no mural | **feita** (aprovada pelo dono 29/11, com as 5 recomendações do relatório `melhorias/relatorios/2026-11-29_claude_code_setup.md`): hooks em `.claude/settings.json` — `conferir_post.py` + `regras_post.json`, `bloquear_render_nuvem.py`, `trava_elevenlabs.py`, `antes_do_push.py` (mural) e `checar_sintaxe.py` (só avisa), todos via `ferramentas/hook.sh` (python3 ou python); QC e roteirista com a duração certa; skills e `render_fila/LEIA.md` sem plano B na nuvem e sem a marca 8049742 como uso. O bloco único "Regras vigentes" nas skills ficou para depois |
| G3 | Kwai: 29 vídeos na fila e só 5 postados (17 %) desde 25/11. Cada post exige mandar o arquivo pelo chat e postar no app. 24 vídeos parados. | **Eliminar ou padronizar (o dono escolhe):** (a) um envio por dia, num horário fixo, com 3 vídeos prontos (arquivo, legenda e produto), até zerar a fila; ou (b) pausar o Kwai e tirar o passo das rotinas até existir integração. | (a) fila zerada em ~8 dias com 1 toque por dia; (b) 1 etapa a menos por vídeo nas rotinas. | baixo | (b) perde o alcance do Kwai, que hoje não tem números | proposta |
| G4 | Sem data e hora por etapa, sem registro de aprovação nem de crédito em 9 de 31 entregas. Os créditos de games estão em ~91 % do plano. | **Padronizar:** modelo de `status.md` (etapa, início, fim, decisão do dono com data, créditos, toques manuais). Antes de cada geração no ElevenLabs, ler o saldo (consulta grátis) e avisar o dono abaixo de 15 mil. | Indicadores reais de espera e custo; o gasto fora da regra aparece na hora. | baixo | baixo | proposta |

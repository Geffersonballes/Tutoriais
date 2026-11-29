# TikTok @geffersonballes1 — diagnóstico de alcance (29/11/2026)

Feito pelo agente `especialista-tiktok` (`.claude/agents/especialista-tiktok.md`). Fonte dos números:
Metricool, marca 8356514, rede TikTok, lido em 29/11 (o Windsor `tiktok_organic` está desconectado).
Horários convertidos para Brasília (o Metricool devolve em UTC+1; conferido com o `historico.md`).
**Nada foi mudado** em rotinas, skills ou agendamentos: tudo abaixo é proposta.

## 1. Números por vídeo (acumulado até 29/11)

O Metricool trouxe views, curtidas, comentários, compartilhamentos e duração. **Tempo médio, % de
conclusão e origem do tráfego (Para Você x seguidores x busca) vieram vazios** para todos os vídeos
(a API não entrega esses campos para esta conta). Os valores de tempo médio e conclusão abaixo são os
do Windsor de 26/11 (quando existiam). Os 5 vídeos de 28/11 aparecem como **publicados** no TikTok
(`getScheduledPosts`), mas o Metricool ainda não tem números deles.

| Publicado (BRT) | Série | Vídeo | Dur. | Views | Curt. | Coment. | Compart. | Tempo médio* | Até o fim* |
|---|---|---|---|---|---|---|---|---|---|
| 22/11 23:48 | — | "Você sabia???" (manual) | 165 s | 333 | 36 | 0 | 1 | — | — |
| 23/11 07:45 | guerra | Defesa antiaérea | 151 s | 360 | 21 | 0 | 0 | 20,2 s | 1,1% |
| 23/11 13:11 | guerra | Estreito de Ormuz | 125 s | 306 | 8 | 1 | 0 | 7,1 s | 0,5% |
| 23/11 15:31 | games | GTA 6 se pagou em um dia | 75 s | 600 | 36 | 0 | 0 | 11,6 s | 2,8% |
| 23/11 18:03 | guerra | Pontes | 76 s | 270 | 14 | 0 | 0 | 15,1 s | 3,0% |
| 23/11 23:10 | games | Servidor do CS2 | 59 s | 398 | 25 | 1 | 0 | 13,3 s | 2,8% |
| 24/11 20:31 | games | GTA 6 a 30 FPS | 75 s | 428 | 37 | 0 | 1 | 13,4 s | 1,3% |
| 24/11 22:03 | games | GTA 6 na Twitch | 77 s | 502 | 26 | 0 | 1 | 12,5 s | 2,0% |
| 25/11 10:05 | guerra | **Rede elétrica** | 129 s | **1.120** | 52 | 0 | **11** | 5,5 s | 0,3% |
| 25/11 12:07 | games | LIVE (manual, pelo app) | 62 s | 545 | 15 | 0 | 0 | 7,8 s | 0,6% |
| 25/11 13:08 | games | Anti-cheat | 70 s | 652 | 15 | 0 | 1 | 13,5 s | 2,9% |
| 25/11 15:32 | games | Pedestres do GTA 6 | 62 s | **9** | 3 | 1 | 2 | — | — |
| 25/11 20:07 | guerra | Inspetores nucleares | 156 s | **9** | 1 | 0 | 1 | — | — |
| 25/11 21:33 | games | PS5 mais caro pela IA | 74 s | **7** | 2 | 0 | 0 | — | — |
| 26/11 10:04 | guerra | Estoque de mísseis | 90 s | **1** | 0 | 0 | 0 | — | — |
| 26/11 11:33 | games | VAR / impedimento | 74 s | **1** | 1 | 0 | 0 | — | — |
| 26/11 13:09 | games | Matchmaking | 74 s | 253 | 17 | 0 | 1 | — | — |
| 26/11 15:33 | games | GTA 6 pirata de PC | 75 s | **1** | 0 | 0 | 0 | — | — |
| 26/11 18:05 | guerra | Drones na Líbia | 89 s | **4** | 0 | 0 | 0 | — | — |
| 26/11 21:32 | games | GTA 6 com 212 GB | 74 s | **3** | 0 | 0 | 0 | — | — |
| 26/11 22:05 | guerra | Israel e o TNP | 89 s | **3** | 0 | 0 | 0 | — | — |
| 27/11 10:04 | guerra | Ebola e guerra | 89 s | **0** | 1 | 0 | 0 | — | — |
| 27/11 13:04 | games | Jogo comprado que morre | 77 s | **2** | 1 | 0 | 0 | — | — |
| 27/11 15:33 | games | GTA 6 matando consoles | 76 s | **1** | 0 | 0 | 0 | — | — |
| 27/11 18:06 | guerra | Refinaria na mira | 89 s | 70 | 11 | 0 | 0 | — | — |
| 27/11 21:32 | games | Lucia no GTA 6 | 75 s | 124 | 12 | 0 | 0 | — | — |
| 28/11 (5 vídeos) | ambas | Moldávia, caixa sem disco, Jason/Lucia, bloqueio naval, Major CS2 | — | sem dado | | | | | |

\* Windsor, 26/11. Depois disso não há dado de retenção em nenhuma ferramenta conectada.

Conta (Metricool, evolução): seguidores 25 (22/11) → 38 (24/11) → **97 (25/11)** → 97 (26/11) → 97 (27/11).
Saldo diário: +13 (24/11), +60 (25/11), −1 (26/11), 0 (27/11).

## 2. O que os dados mostram

### FATOS
1. **Houve uma quebra brusca na tarde de 25/11.** Os 11 vídeos publicados até 25/11 13:08 tiveram
   **270 a 1.120 views (mediana 428, média 501)**. Dos 15 publicados de 25/11 15:32 a 27/11 21:32,
   **12 ficaram com 0 a 9 views (mediana 3, média 33)**; só 3 passaram de 10 (matchmaking 253,
   Lucia 124, refinaria 70).
2. **Não é diferença de horário.** Os vídeos de 0–9 views saíram em todos os horários (10:00, 11:30,
   13:00, 15:30, 18:00, 21:30, 22:00); os 3 que escaparam saíram às 13:09, 18:06 e 21:32.
3. **Não é games x guerra.** Antes da quebra: games média 521 views, guerra média 514 (empate).
   Depois: games média 45, guerra média 15 — as duas séries caíram juntas.
4. **Seguidores pararam:** +60 em 25/11 (efeito da rede elétrica, que sozinha trouxe 41) e
   depois −1 e 0.
5. **Volume:** 23/11 teve 5 posts e todos receberam 270–600 views. 25/11 teve 6, 26/11 teve 7, 27/11 teve 5.
6. **Retenção era fraca já antes da quebra** (Windsor 26/11): tempo médio 5,5–20 s em vídeos de 59–157 s;
   0,3% a 3% assistiram até o fim.
7. **Legendas:** todas abrem com 6–8 hashtags genéricas (#fyp #foryou #paravoce #viral #tiktokbrasil
   #shorts, às vezes #reels) antes das específicas.
8. **Na mesma tarde de 25/11 mudou a forma de publicar:** "Pedestres do GTA 6" (15:30) foi o 1º post pela
   marca nova 8356514 no Metricool e o 1º publicado junto em TikTok + YouTube + Facebook + Instagram.
   Todos os vídeos de antes (exceto 2 manuais) saíram pela marca antiga 8049742. O `isAigc` já estava
   ligado desde 23/11, então o rótulo de IA não mudou nessa data.

### O que isso quer dizer
Vídeo de **baixo desempenho** ainda recebe o lote de teste do Para Você (centenas de views, como os
270–650 de 23 a 25/11). **Vídeo com 0 a 9 views em 2 dias não foi distribuído** — esse padrão é o do
aviso **"Não qualificado para o feed Para Você"** (por vídeo) ou de restrição na conta, que o TikTok
mostra no TikTok Studio. Isso não é canibalização (que baixaria as views, não as zeraria).

### HIPÓTESES (em ordem de probabilidade, com o teste que confirma ou derruba)
- **H1 — Vídeos marcados como inelegíveis para o Para Você ou conta com restrição.** Motivos oficiais
  possíveis aqui: "informação não verificada sobre crises/eventos" ou "em checagem" (os de guerra são
  notícia quente: Ebola, Líbia, Moldávia); "tentar manipular para ganhar curtidas" (o pedido fixo
  "Gostou? Deixa o seu like!" — pouco provável sozinho, porque já existia em 24/11 e não derrubou);
  "não original". *Teste:* aviso no vídeo e Ferramentas > Status da conta no TikTok Studio (prints da seção 5).
- **H2 — O salto para 6–7 posts/dia publicados por API, no mesmo minuto em 4 redes, a partir de uma
  conexão nova no Metricool, foi lido como comportamento automatizado/spam.** O TikTok proíbe
  "automação para burlar sistemas" (não proíbe agendador oficial). Sem fonte que prove o efeito.
  *Teste:* a origem do tráfego dos vídeos de 0–9 views (se for 0% Para Você) e 3 dias postando pelo app.
- **H3 — "Posta demais" (a hipótese do dono) como canibalização simples.** Os dados **não sustentam**
  como causa principal: 23/11 teve 5 posts e todos foram bem; a queda foi de ~400 para ~3, não de 400
  para 200; e não há política oficial que puna volume (Buffer: o ganho por post só achata).
- **H4 — Atraso do Metricool.** Pouco provável: os mesmos dados atualizaram matchmaking, refinaria e
  Lucia, e a rede elétrica subiu de 839 (26/11) para 1.120. *Teste:* conferir 3 vídeos no app.

### A hipótese do dono se confirma?
**Em parte.** "O algoritmo não está entregando" — **confirmado**: desde a tarde de 25/11, 12 de 15
vídeos praticamente não foram mostrados no Para Você. "Porque posto demais" — **não confirmado como
causa**: o volume subiu na mesma época, mas o tamanho da queda (para 0–9 views) aponta para bloqueio
de distribuição por vídeo/conta, que só o TikTok Studio mostra. Reduzir a frequência ainda é
recomendado (ação 2), mas como teste controlado, não como cura garantida.

## 3. O que vale hoje (pesquisa 29/11)
- **Frequência:** Buffer (11,4 mi de posts, 150 mil contas, 2025): 2–5 posts/semana dão o maior salto
  por post (+17% vs 1/semana); acima disso, retorno decrescente, mediana ~500 views/post independente da
  frequência. Metricool 2024: contas de 501–2.000 seguidores postam 2–3/semana em média. O "1–4 por dia"
  atribuído ao TikTok não tem fonte primária encontrada. Não há regra oficial de intervalo mínimo; separar
  por 4–6 h é prática de mercado (HIPÓTESE).
- **IA, voz sintética e "não original":** rótulo obrigatório para conteúdo realista; o TikTok não rebaixa
  conteúdo só por ser IA (nenhuma política oficial encontrada), mas desde nov/2025 o usuário pode pedir
  menos IA no Para Você. É inelegível "material não original ou reaproveitado sem nada novo". Nossos
  vídeos são roteiro e animação próprios — o risco é a voz sintética genérica + estrutura repetida
  parecerem produção em série (HIPÓTESE).
- **Notícia de crise:** "informação não verificada sobre crises e grandes eventos cívicos" e conteúdo em
  checagem são inelegíveis (Community Guidelines, vigentes desde 24/09/2026).
- **Mais de 60 s:** o algoritmo premia % assistida, não duração. Creator Rewards paga só vídeos >1 min,
  mas pede ≥10 mil seguidores e ≥100 mil views em 30 dias (fontes de mercado) — a conta tem 97. Hoje a
  duração deve servir à retenção, não ao programa.
- **API (Metricool) x app:** não existe estudo independente; fornecedores dizem de "20–50% a menos"
  (sem metodologia) a "nenhum efeito". Fato: pela API não se usa som em alta do app. Só um A/B próprio decide.

## 4. PLANO DE AÇÃO (em ordem de impacto — só proposta; o dono decide)

| # | Ação | Evidência | Ganho esperado | Esforço | Risco |
|---|---|---|---|---|---|
| 1 | **Abrir o TikTok Studio e ver o motivo** (aviso "Não qualificado para o feed Para Você" nos vídeos de 0–9 views + Status da conta). Se houver aviso, **pedir revisão (recurso)** em cada vídeo. | 12 de 15 vídeos com 0–9 views desde 25/11 15:32; padrão de inelegibilidade (Community Guidelines/FYF). | Descobre a causa real em minutos; recurso aceito devolve o vídeo ao Para Você. | 10 min do dono. | Nenhum. |
| 2 | **TikTok com 2 vídeos/dia por 7 dias (teste)**, com ≥5 h de intervalo: **1 de games às 12:00** (tema pesquisável: GTA 6, CS2) e **1 de guerra às 18:00** (só tema de impacto no dia a dia, tipo rede elétrica/mísseis/preço; sem notícia de crise ainda não confirmada). Os outros 3 do dia continuam em YouTube, Facebook, Instagram e Kwai. | Buffer: retorno decrescente acima de poucos posts; 23/11 (5 posts) foi bem, então é teste, não certeza. Picos do público (Metricool): 10h, 12h, 18h; sábado/domingo ~40% mais fracos. | Mais views por vídeo e menos "cara de automação"; se as views voltarem a 200+, confirma volume; se não, aponta H1. | Baixo: mudar o destino de 3 posts/dia (depois do ok). | Perder 3 chances/dia no TikTok (hoje valem ~3 views cada). |
| 3 | **Gancho dos 3 primeiros segundos:** começar no momento mais forte (a imagem da resposta + a pergunta falada no 1º segundo), sem vinheta, título parado nem selo cobrindo a ação; texto na tela com a palavra-chave. | Tempo médio 5,5–20 s e 0,3–3% até o fim já antes da queda; oficial: assistir até o fim é sinal forte. | O maior ganho de longo prazo: cada +10% de quem passa dos 3 s aumenta o lote seguinte (HIPÓTESE quanto ao tamanho). | Médio (roteirista + compor). | Baixo. |
| 4 | **Legenda e SEO:** 1ª linha = frase de busca ("Como o anti-cheat pega trapaceiro no CS2"); a mesma palavra-chave na fala e na tela; 3–5 hashtags específicas; **tirar #fyp #foryou #paravoce #viral #shorts #reels**. | Oficial: legenda/hashtag pesam pouco na recomendação, mas a busca usa texto; #shorts/#reels denunciam cross-post. Nenhuma origem "Busca" medida ainda. | Views contínuas pela busca (vídeos explicativos são feitos para isso). | Baixo (modelo de legenda). | Nenhum. |
| 5 | **Teste API x app:** por 3 dias, o dono posta 1 dos 2 vídeos do TikTok **à mão pelo app** (com som do próprio vídeo, mesmo texto, `Conteúdo gerado por IA` ligado) e o outro segue pelo Metricool. | Sem estudo sério; a LIVE postada pelo app teve 545 views, no mesmo nível dos de API da época — amostra de 1. | Resposta objetiva para H2. | 5 min/dia do dono. | Nenhum. |
| 6 | **Primeira hora à mão:** responder todo comentário nos primeiros 30–60 min, fixar 1 comentário com pergunta do tema, responder dúvida boa com vídeo (como o do TNP). | Oficial: comentários e seguir são sinais; prática de mercado para a 1ª hora. | Mais sinais no lote de teste; pautas vindas do público. | 10–15 min por post do dono. | Nenhum. |
| 7 | **Trocar o "Gostou? Deixa o seu like!" no TikTok** por uma pergunta do tema ("Qual jogo você quer desmontado?"). | Guidelines: conteúdo que tenta manipular para inflar curtidas pode ficar inelegível; risco pequeno, mas troca é barata. | Remove um motivo possível de inelegibilidade e gera comentários. | Baixo (texto no compor). | Baixo; mexe em decisão do dono de 24/11 → precisa do ok dele. |
| 8 | **Duração:** testar 2–3 vídeos de games com 40–55 s; guerra fica em 75–90 s só se a curva de retenção mostrar que o meio segura. Não mirar Creator Rewards (>1 min) até ~10 mil seguidores. | Conclusão de 0,3–3% em 60–157 s; Creator Rewards exige 10 mil seguidores. | Mais % assistida → mais distribuição. | Médio (roteiro mais curto). | Perder detalhe/explicação. |
| 9 | **Guerra de notícia quente:** citar a fonte na tela ("segundo a OMS / Reuters") e evitar número não confirmado de crise em andamento. | Guidelines: informação não verificada sobre crise = inelegível. | Menos risco de inelegibilidade nos vídeos de guerra. | Baixo (já existe `checagem.md`). | Nenhum. |

Nunca: comprar views/seguidores, grupos de engajamento, follow-unfollow, apagar e repostar em massa,
tirar o selo de IA ou o `isAigc`.

Como medir o resultado em 7 dias: views por vídeo (meta: voltar a ≥200 de mediana), % de Para Você na
origem do tráfego, tempo médio e % até o fim por vídeo, seguidores/dia.

## 5. O que o dono precisa mandar (prints do TikTok Studio)
App: Perfil > ☰ (três linhas) > **TikTok Studio** (ou tiktok.com/tiktokstudio no computador).
1. **Ferramentas > Status da conta** (ou "Verificação da conta"): a tela inteira.
2. Em **3 vídeos de 0–9 views** (Ebola e guerra 27/11, VAR 26/11, Pedestres do GTA 6 25/11): abrir o
   vídeo > **Ver dados/Análises** > aba **Visão geral** (views, tempo médio, assistiu inteiro, novos
   seguidores) e qualquer aviso **"Não qualificado para o feed Para Você"** — tocar no aviso e printar o motivo.
3. Nos mesmos 3 vídeos e em **2 que foram bem** (Anti-cheat 25/11, Rede elétrica 25/11): aba
   **Visualizadores/Tráfego > Origem do tráfego** (Para Você, Perfil, Seguindo, Pesquisa) e a **curva de retenção**.
4. **Análises > Visão geral** (últimos 28 dias) e **Análises > Seguidores > Atividade dos seguidores** (horas).
5. **Caixa de entrada > Atividade/Notificações do sistema**: qualquer aviso de violação desde 25/11.
6. Um vídeo de 28/11 (bloqueio naval ou caixa sem disco): views e origem do tráfego, já que o Metricool ainda não tem.

## Fontes
- TikTok — Community Guidelines, Integrity and Authenticity (vigente 24/09/2026): https://www.tiktok.com/community-guidelines/en/integrity-authenticity
- TikTok — For You feed standards: https://www.tiktok.com/community-guidelines/en/fyf-standards
- TikTok — How TikTok recommends videos #ForYou: https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/
- TikTok — Recommendation system (transparência): https://www.tiktok.com/transparency/recommendation-system/
- TikTok — About AI-generated content: https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
- TikTok Newsroom — mais controle sobre conteúdo de IA (nov/2025): https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content?lang=en ; TechCrunch: https://techcrunch.com/2025/11/18/tiktok-now-lets-you-choose-how-much-ai-generated-content-you-want-to-see/
- TikTok Newsroom — Creator Rewards Program: https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en ; requisitos (mercado): https://buffer.com/resources/tiktok-creativity-program/
- Engadget — Content Check no TikTok Studio: https://www.engadget.com/social-media/tiktok-content-check-tells-creators-if-their-videos-will-be-blocked-from-for-you-pages-110015168.html
- Buffer — frequência (11,4 mi de posts): https://buffer.com/resources/how-often-should-you-post-on-tiktok/ ; algoritmo 2026: https://buffer.com/resources/tiktok-algorithm/
- Metricool — Estudo TikTok 2024: https://metricool.com/wp-content/uploads/TikTok-Study-2024-Metricool.pdf
- Hootsuite — algoritmo do TikTok 2026: https://blog.hootsuite.com/tiktok-algorithm/
- TechCrunch (2020) — explicação oficial dos sinais: https://techcrunch.com/2020/06/18/tiktok-explains-how-the-recommendation-system-behind-its-for-you-feed-works
- API x app (vendedores, sem estudo independente): https://www.ayrshare.com/docs/help-center/product/does_using_an_api_affect_post_views_or_engagement ; https://www.blotato.com/blog/does-api-posting-hurt-reach

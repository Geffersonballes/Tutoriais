# Melhoria contínua — semana de 23 a 29/11/2026 (rodada de 30/11, Parte 2)

Escopo: games, guerra, YouTube, Facebook, Instagram e Kwai. Empreendedorismo e automação-IA ficaram de fora.

## 1. Números

### De onde vieram
- **TikTok:** Metricool, marca 8356514, lido em 29/11 pelo `especialista-tiktok`
  (`melhorias/relatorios/2026-11-29_tiktok_algoritmo.md`). Nesta rodada a ferramenta de análise do Metricool
  (`getAnalyticsDataByMetrics`) **não estava disponível** para o agente, só a de posts agendados. Por isso não
  há números mais novos que os de 29/11, e os 5 vídeos de 28/11 e os 4 de 29/11 continuam **sem dados**.
- **Windsor (30/11):** a única conta ligada é `facebook_organic`, com as páginas "Dez Minutinhos" e
  "Balles Tech". A conta "geffersonballes" está **inativa (pede novo login)**. YouTube, Instagram e a página do
  Facebook do Peça por Peça **não estão ligados** → **YouTube, Facebook, Instagram: sem dados.**
- **Kwai:** postagem manual, sem API → sem dados.
- Status de publicação (Metricool `getScheduledPosts`, 28–29/11): todos os posts de 28/11 e 29/11 estão
  PUBLISHED nas redes previstas. O post do PS5 de 100 milhões (446781763, 29/11 21:30 de Cuiabá) estava PENDING
  na hora da leitura, antes do horário marcado (normal).

### TikTok, 23–27/11 (views acumuladas até 29/11)
| | Vídeo | Série | Publicado | Views | Curt. | Compart. |
|---|---|---|---|---|---|---|
| Top 1 | Rede elétrica | guerra | 25/11 10:05 | **1.120** | 52 | 11 |
| Top 2 | Anti-cheat | games | 25/11 13:08 | **652** | 15 | 1 |
| Top 3 | GTA 6 se pagou em um dia | games | 23/11 15:31 | **600** | 36 | 0 |
| Pior | Ebola e guerra | guerra | 27/11 10:04 | **0** | 1 | 0 |
| Pior (empate) | Estoque de mísseis · VAR/impedimento · GTA 6 pirata de PC · GTA 6 matando consoles | ambas | 26–27/11 | **1** cada | 0–1 | 0 |

Fora da tabela: LIVE (postada à mão pelo app) 545; matchmaking 253, Lucia 124 e refinaria 70 foram os únicos
que escaparam da queda depois de 25/11 15:30. Seguidores: 25 → 97 (+60 só em 25/11, 41 deles pela rede
elétrica), depois parados.

Retenção (Windsor de 26/11, último dado que existe): tempo médio 5,5–20 s em vídeos de 59–157 s; 0,3–3 %
até o fim. Nenhuma ferramenta ligada trouxe retenção depois disso.

### Por quê (provável)
- **Top 3:** os três saíram **antes da quebra de 25/11 15:30**, quando todo vídeo recebia o lote de teste do
  Para Você. Dentro desse grupo, ganharam os temas de **impacto no dia a dia** (rede elétrica: 850 mil no
  escuro, 11 compartilhamentos) e os **muito buscados** (anti-cheat, GTA 6).
- **Pior 3:** não é o tema nem o horário: os de 0–1 views saíram em todos os horários e nas duas séries. É o
  padrão de **vídeo não distribuído** (aviso "Não qualificado para o Para Você" ou restrição da conta), que
  começou junto com a marca nova no Metricool, 6–7 posts/dia e o mesmo minuto em 4 redes. O de Ebola soma
  um risco a mais: notícia de crise sem fonte na tela.
- **Duração, estilo visual, capa:** não dá para separar com estes dados (todos com capa de 600 ms e o estilo
  da série; sem retenção depois de 26/11).

## 2. Referências (radar viral de 29/11 + pesquisa de 30/11)
- **Temas que bombaram na semana:** GTA 6 domina os games (gameplay longo, "coisas que você nunca reparou",
  "Rockstar está surtando", Lucia); na guerra, a Ucrânia atacando (ponte da Crimeia, navios) e Irã x EUA.
  Pauta boa para nós: "detalhes do GTA 6 explicados" e "como funciona" do que está no noticiário.
- **Gancho:** a promessa precisa vir no 1º ou 2º segundo e ser **dita ou escrita**, não só mostrada
  (imagem de jogo é poluída). YouTube Shorts dá mais peso ao título para a busca; no TikTok a legenda pesa menos,
  mas o texto falado e o da tela entram na busca.
- Fontes (blogs de ferramenta, usar como direção): vidIQ, Influencers Time (roteiro de Shorts de games),
  Eklipse (Shorts para gamers), dev.to "Hook Engineering 2026".

## 3. Backlog
Prioridade nova (impacto ÷ esforço) no topo de `melhorias/backlog.md`. Na frente: métricas (item 12, ainda
sem números de YouTube/FB/IG), distribuição do TikTok e regravar a narração dos NPCs.

## 4. Aplicado sem pedir (baixo risco)
- `tiktok-geopolitica/hashtags.md` + as duas skills: legenda com frase de busca na 1ª linha e 4–6 hashtags
  específicas; sem #fyp #foryou #paravoce #viral #tiktokbrasil #shorts #reels #aprendanotiktok (#shorts fica
  só no título do YouTube). As hashtags de nicho que a trava `conferir_post.py` usa continuam.
- `roteirista` e `critico-de-retencao`: palavra-chave buscável na 1ª frase e no 1º quadro; fonte na fala ou
  na tela para número de crise na guerra.
- **Motor visual:** nada nesta rodada. Melhoria visual precisa de prévia, e `render_fila/em_andamento` tem um
  render (Parte 1) aberto no PC, então não houve prévia na nuvem.

## 5. Propostas que esperam o ok do dono
1. Ligar no Windsor o YouTube, o Instagram e a página do Facebook do Peça por Peça, e refazer o login da
   conta "geffersonballes" (só se não custar nada a mais no plano).
2. Liberar a análise do Metricool (`getAnalyticsDataByMetrics`) para o `analista-de-desempenho` e o
   `melhoria-continua`. É configuração de agente, então vai para o `gestor-de-processos`.
3. Mandar os prints do TikTok Studio (status da conta, origem do tráfego e aviso de "não qualificado"),
   pedidos em 29/11. Eles dizem a causa real da queda.
4. No TikTok, trocar o "Gostou? Deixa o seu like!" por uma pergunta do tema. Isso mexe na decisão de 24/11.
5. Testar 2–3 vídeos de games com 40–55 s, que é menos que os 60–80 s de V7.
6. Fazer o teste API x app: por 3 dias, o dono posta à mão 1 dos 2 TikToks do dia.

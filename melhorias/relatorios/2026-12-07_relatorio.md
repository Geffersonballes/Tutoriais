# Melhoria contínua — semana 29/11 a 06/12/2026 (Parte 2, só games desde a V34)

## 1. Números
**Sem dados de desempenho (2ª semana seguida).** Nada foi chutado.
- Windsor (`get_connectors`, 06/12 20:44 Cuiabá): só `facebook_organic`, com as páginas "Dez Minutinhos" e
  "Balles Tech" (outros projetos; nenhum post do canal na semana). `tiktok_organic`, `youtube` e `instagram`: sem conta
  ligada. A página Peça por Peça do Facebook: não ligada. A conta "geffersonballes" pede novo login.
- Metricool (marca 8356514): este agente só tem `getScheduledPosts` (status dos posts), sem `getAnalyticsDataByMetrics`.
- Sem views, retenção, curtidas ou seguidores, não há top 3 nem pior 3 nesta rodada.

### O que o Metricool mostra (status)
- Shorts de games publicados: 29/11 = 3 (13:00, 15:30, 21:30), 30/11 = 1, 01/12 = 2, 02/12 = 0, 03/12 = 0, 04/12 = 1,
  05/12 = 2 (+1 corte 21:15), 06/12 = 1 (15:30). Guerra: 29/11 10:00 e 30/11 18:00 (antes da pausa V34).
- Longos: 02/12 19:00 (guerra parte 2), 04/12 21:37 (cortes #01), 06/12 13:00 (cortes #02), 06/12 19:00 (games parte 2).
- Shorts de cortes no YouTube: 6 publicados de 05 a 06/12.
- Erro: 04/12 21:00 longo de cortes no YouTube, "invalid or empty video title" (título de 114 caracteres). Refeito
  21:37 com 87. A trava `ferramentas/conferir_youtube.py` já barra > 100.
- Hashtags de 30/11 cumpridas em todos os posts de games de 01 a 06/12.
- 07–09/12: grade cheia (10:00, 15:30, 21:30) em TikTok, YouTube, Facebook e Instagram; 10–13/12 aguardam o PC.

## 2. Referências (radar_viral 05–06/12 e `radar_viral/padroes.md`; o olheiro não pôde ser chamado como agente nesta rodada)
- Restrição/desafio + GTA 6 é o gancho mais forte da semana: "GTA 6 Sem Infringir Nenhuma Lei!" (19,4 mi em 19 h).
  Já virou pauta nossa (07/12 15:30 "Dá para zerar o GTA 6 sem cometer crime?").
- Polícia, furtividade, roubo e "carro dos sonhos": todos com 2,5 a 10 mi. Também já estão no lote (polícia 07/12,
  carro 07/12, assalto 08/12, furtividade 08/12).
- "Testei todos os X" (cheats): 6,9 mi. "Tudo mudou na nova atualização": 2,5 mi em 5 dias.

## 3. Aplicado (baixo risco)
- `doutor-de-gancho`: tipo de gancho D "restrição/desafio" (só a estrutura, com fatos do checagem.md).
- `analista-de-desempenho`: conferir a página certa do Facebook, o status de cada post e os buracos na grade.
- `serie-games/config.md`: hashtags base no padrão de 30/11 (saíram #curiosidades e #aprendanotiktok).
- `tiktok-geopolitica/hashtags.md`: resultado da medição (não deu para medir) e o número do episódio sem "#".
- `melhorias/backlog.md`: prioridade de 07/12 e itens #17 e #18.
- Motor visual: não mexi. O PC tem ~12 renders de 10–13/12 na fila e a prévia na nuvem não era indispensável.

## 4. Propostas (precisam do ok do dono)
1. Ligar no Windsor as contas TikTok, YouTube, Instagram e a página Peça por Peça do Facebook (grátis no plano atual?
   Se o Windsor cobrar por conta nova, é custo e precisa do ok).
2. Dar ao `analista-de-desempenho` e ao `melhoria-continua` a leitura de análise do Metricool (#15 → gestor-de-processos).
3. Para o gestor-de-processos (processo, não é do dono aprovar aqui): conferir o status ~1 h depois de cada post (#17)
   e os dias sem Shorts (#18).

## Complemento (sessão principal, 07/12): números pelo Metricool, analytics da marca 8356514
YouTube Shorts (views / duração média vista em s), 29/11 a 03/12; os Shorts de 04 a 06/12 ainda não apareciam:
- Top: Red Dead 2 recorde 1229 / 21 · 100 mi de PS5 1039 / 25 · glitch da bolsa GTA 6 1002 / 24 · 6 estrelas GTA 6 987 / 37 · Jogo do Ano 983 / 17
- Pior (games): trilha Billboard 183 / 11 · Major CS2 517 / 23. Guerra (pausada): drone x navio 3 · Malvinas 5 · longo guerra parte 2 0
TikTok (views), 29/11 a 06/12:
- Top: cheats 436 · 6 estrelas 421 · trilha Billboard 400 · perfil criminoso 393
- Pior: Red Dead 126 · PS5 134 · Jogo do Ano 143 · corte Pé Grande 151 (12 h)
Leitura: o YouTube Shorts entrega cerca de 5x o TikTok. A retenção mais alta foi a das 6 estrelas (37 s), um tema de mecânica do GTA 6 explicada.

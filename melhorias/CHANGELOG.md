# Changelog do sistema

## 23/11/2026
- Capa com título nos primeiros 1,3 s (vira capa da grade do TikTok) + checklist de post no QC.
- Série 2 "Fase por Fase" (games) com agentes de tendências; proporção 3 games + 2 geopolítica por dia
  (motivo: 303 views vs 1 view no canal gamer do YouTube).
- Hashtags de alcance em todos os posts (`tiktok-geopolitica/hashtags.md`).
- Estilo C cartoon 3D com mascote original Pixel (`motor/cartoon.py`) para a série de games.
- Produção da manhã antecipada para 06:20 (render real ~2h20).
- Sistema de melhoria contínua: agentes `melhoria-continua` e `olheiro-de-referencias`, backlog e changelog.
- Geopolítica sai do YouTube (fica só no TikTok); YouTube só games. Motivo: GTA 6 1,1 mil views vs Ormuz 3 e Pontes 2 no canal gamer.
- Canal do YouTube verificado: posts enviam videoCoverMilliseconds 600 (capa com título).

## 30/11/2026 (melhoria-continua, Parte 2 — relatório `melhorias/relatorios/2026-11-30_relatorio.md`)
- **Hashtags** (`tiktok-geopolitica/hashtags.md` + skills games-fase-por-fase e tiktok-peca-por-peca): a legenda
  abre com uma frase de busca e leva 4–6 hashtags (2 de nicho da série + 2–3 do tema + #pecaporpeca). Saíram
  #fyp #foryou #paravoce #viral #tiktokbrasil #shorts #reels #aprendanotiktok; o #shorts fica só no título do
  YouTube. **Por quê:** 12 de 15 vídeos no TikTok com 0–9 views desde 25/11 15:30 (mediana 3, contra 428 antes).
  Hashtag genérica não distribui, e #shorts/#reels marcam repost. Ficaram as hashtags de nicho que a trava
  `conferir_post.py` usa.
- **Roteirista e crítico de retenção:** palavra-chave buscável na 1ª frase e no 1º quadro, e fonte dita ou na
  tela para número de crise na guerra. **Por quê:** tempo médio de 5,5–20 s e 0,3–3 % até o fim (Windsor, 26/11),
  e a regra do TikTok contra informação de crise não verificada (o Ebola teve 0 views).
- **Backlog:** prioridade da semana no topo e itens novos 14 (Windsor sem YouTube/IG/FB do Peça por Peça), 15
  (análise do Metricool fora dos agentes) e 16 (distribuição do TikTok).
- **Motor visual:** não mexi, porque não houve prévia possível (render aberto no PC em `render_fila/em_andamento`).

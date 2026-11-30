# Configuração da série

| Item | Valor | Status |
|---|---|---|
| Nome da série | Peça por Peça (provisório) | definir |
| TikTok para publicar | Metricool, marca `geffersonballes1` (blogId 8356514, desde 25/11; antes `ballestech` 8049742), TikTok `geffersonballes1` + YouTube + Facebook (página Peça por Peça) | ✅ conectado |
| YouTube Shorts | ✅ de volta desde 25/11 (decisão do dono): todo vídeo de guerra vai também ao YouTube Shorts — `youtubeData` type short, category NEWS_POLITICS, madeForKids false, isAiGeneratedContent true, título com #shorts. Os antigos sobem pela sessão do YouTube. **Teste T2 (V32, 30/11 a 07/12):** categoria alterna pela data do post: dia ímpar NEWS_POLITICS, dia par EDUCATION (nunca GAMING); de 08/12 volta NEWS_POLITICS até o dono decidir. **Teste T4 (30/11 a 06/12):** título com um nome forte e buscado, sempre verdadeiro | ✅ decidido |
| Horários dos posts | 10:00 (produção da manhã), 18:00 (da tarde), 13:00 do dia seguinte (da noite) | ✅ aprovado (⚠ desatualizado: desde 29/11 é **1 vídeo por dia, às 18:00**, sem TikTok — V24/V25 em `docs/processos.md` e skill tiktok-peca-por-peca, "UM VÍDEO DE GUERRA POR DIA") |
| TikTok para métricas | Windsor `tiktok_organic`, conta "Gefferson Balles" | conectado (só leitura) |
| Fuso | America/Cuiaba | ok |
| Voz | **pt-BR-AntonioNeural** (Microsoft, via edge-tts, gratuita), `--rate=+12%`. **Teste T3 (V32, 30/11 a 09/12):** `--rate=+3%` (faixa +0 a +5 %), pausa de ~0,5 s entre cenas, sem a abertura fixa "Peça por peça. Se você…"; nunca a voz do dono | ✅ escolhida pelo dono |
| ElevenLabs | Plano gratuito — **não usar** na rotina (decisão do dono) | — (desde 25/11 o dono tem o plano Creator, só para a voz dos games; a guerra continua sem ElevenLabs) |
| Visual | Estilo B: ilustrações 3D realistas em miniatura (ElevenLabs gpt-image-2.5-sunburst, 9:16 2K, referência `assets/estilo/referencia_B.png`) animadas por `motor/ilustrado.py` | ✅ aprovado (⚠ desatualizado: os vídeos de guerra são feitos em vídeo no Blender, `REALISTA=1`, sem imagens do ElevenLabs — ver skill tiktok-peca-por-peca, passo 4) |
| Plano B visual | Blender 4.2 LTS low-poly (`motor/lowpoly.py`) | reserva |
| Custo por vídeo | ~16 imagens × 518 + voz ~2.200 ≈ 10.500 créditos ElevenLabs (≈ US$ 1,05) | estimativa |
| Fonte | Montserrat (OFL), em `assets/fonts/` | ✅ |
| CTA padrão | GENERAL / RECRUTA | ok |
| Frequência | 2 vídeos/dia (desde 24/11; a série 2 de games ficou com 3) — produções às 06:20 (post 10:00) e 14:20 (post 18:00) | ✅ aprovado (⚠ desatualizado: desde 29/11 é 1 vídeo/dia; rotina da manhã desligada, a da tarde começa 13:20 Cuiabá — V25) |
| Publicação | Metricool `createScheduledPost` com **`autoPublish: true`** — publicação 100 % automática no TikTok e no YouTube, autorizada pelo dono em 23/11/2026 | ✅ aprovado |

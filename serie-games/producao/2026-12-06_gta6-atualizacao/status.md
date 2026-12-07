# Status — 2026-12-06_gta6-atualizacao (games A, notícia; post 06/12 15:30 Cuiabá = 19:30 UTC; SEM TikTok)
- Prova da pauta (V36): radar_viral/2026-12-06 tema 3 — TGG "Tudo Mudou na NOVA Atualização do GTA 6" 2,47 mi em 5 dias (pico, notícia).
- [x] Pauta: `pauta_repetida.py` OK (nada em 14 dias nem na fila). Patch mais recente confirmado: TU 930.087.001 de 30/11 (nenhum mais novo até 06/12). O "117 correções" só foi candidato no radar de 30/11, nunca produzido.

## Título + capa (V34/V36 — 3 opções, antes do roteiro)
1. **O que mudou na nova atualização do GTA 6?** — capa: O QUE MUDOU / NA ATUALIZAÇÃO DO GTA 6? (1º quadro: Pixel + caixa de atualização "117")
2. GTA 6 corrigiu 117 erros — menos um — capa: 117 ERROS CORRIGIDOS / MENOS UM
3. A atualização do GTA 6 consertou a chuva (e esqueceu o dinheiro) — capa: CONSERTOU A CHUVA / ESQUECEU O DINHEIRO
Escolha: **opção 1**, porque é a frase que a pessoa busca, a promessa é respondida peça por peça e o gancho "uma coisa ficou de fora" segura até o fim. 2 e 3 ficam para o "Testar e comparar" do Studio.

- [x] Checagem (checagem.md): VGC, Shacknews, Pure Xbox, TechPowerUp, Insider Gaming, Notebookcheck, Destructoid. 30 FPS no Xbox = "segundo a Pure Xbox". **APROVADO**
- [x] Conformidade: sem arma, tiro, sangue; glitch citado sem ensinar
- [x] Roteiro 8 blocos, 167 palavras, método magnético (gancho 10 palavras com número checado + "uma ficou de fora" = loop aberto pago no bloco 6; re-hook a cada peça; CTA em pergunta). `conferir_gancho.py --serie games`: ok. `conferir_fontes.py`: ok
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.124 créditos, flow pCfJ06K1SHOZVqDKmiFG) → narracao.mp3 (64,6 s; vídeo ≈ 69 s com o like) — NÃO regerar
- [x] palavras.py (168/168) + alinhar.py → legendas.json (8 blocos). Whisper ouviu "história" repetida (~27,8 s) e um "pá" antes de "o glitch" (~53,2 s): conferir no final.mp4
- [x] Cena tiktok-geopolitica/motor/cena_gta6_atualizacao.py (estilo C, Pixel, visual nível 2, 6 zonas; cartoon.py intocado); tudo na janela 630–1590 da tela dividida
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 15 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma/tiro/sensual; crédito "Imagens: Rockstar Games"; `broll/jogo/fundo_atualizacao_v1.mp4` no Picsart (url_fundo). Linha de fontes curta (≤ 35 caracteres) para caber no quadro
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2. Corrigido: textos vermelhos maiores ("1 FICOU DE FORA", "TRAVADA", "RÁPIDO DEMAIS", "PAROU", "AINDA FUNCIONA"), chave inglesa desceu (cobria "SÓ CONSERTO"), insetos do CTA maiores
- [ ] Render final SÓ no PC: render_fila/pendente/2026-12-06_gta6-atualizacao.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-06_gta6-atualizacao --post 2026-12-06T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 06/12 15:30 (YouTube + FB + IG, SEM TikTok, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills 270x480 deixam textos 3D finos; folha montada à mão (sem legenda/pílulas do compor); o mesmo print (dirigindo) cobre 12,0–16,4 s

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456709319, post em 06/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

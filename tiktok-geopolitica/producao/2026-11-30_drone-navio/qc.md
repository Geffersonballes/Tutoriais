# QC — 2026-11-30_drone-navio (Peça por Peça, guerra)

**Resultado: APROVADO** (30/11). Folha de contato (1 quadro/s, 0–87 s): `folha_contato.jpg`.

| Item | Resultado |
|---|---|
| Arquivo | 1080x1920, 30 fps, h264 + AAC 44,1 kHz, 2643 quadros, **88,1 s** |
| Duração (V7, guerra 75–90 s) | OK, 88,1 s (folga de 1,9 s até o teto) |
| Tela preta / quadro corrompido | OK. `blackdetect` sem ocorrências; `freezedetect` sem trechos parados; nenhum quadro quebrado na folha |
| Áudio | OK. Integrado **−14,0 LUFS**, LRA 2,0 LU, pico verdadeiro **−1,4 dBFS** (sem estouro) |
| Sincronia da legenda | OK. Quadros exatos conferidos com `legendas.json` (3,0 / 3,3 / 4,3 / 40,1 / 56,6 / 81,7 s): diferença ≤ 0,1 s. A narração dentro do final.mp4 está em 0,000 s de `narracao_com_like.wav` (correlação em 5, 40 e 75 s). Início de cada bloco no áudio x legenda: diferença ≤ 0,2 s |
| Texto da legenda | Sem erro de digitação; substituições aplicadas (5,5 metros, 2024, 250 mil, 70, 2 milhões). Legenda a ~63 % da altura: fora dos 15 % de baixo, centrada, não tapa o navio |
| Texto cortado | Nenhum. Capa, pílulas, rótulos (inclusive "O DESEQUILÍBRIO"), fontes e CTA cabem inteiros |
| Selo "Conteúdo gerado com IA" | OK, no canto superior esquerdo do começo ao fim |
| Fontes dos números | OK. Todo número na tela tem linha "Fontes:" (5,5 m; FEV/2024; US$ 250 mil; US$ 70 mi; US$ 2 mi) |
| Capa (capa.jpg e 1º quadro) | OK. "DRONE DE PRAIA / X NAVIO / DE GUERRA" legível reduzida a 270 px |
| Gancho (3 s) | OK. Jet ski + navio com explosão/fumaça já em 2–3 s |
| Abertura (T3/T4) | OK. Abre em "Sabe o jet ski da praia?…", sem "Peça por peça. Se você…" |
| Fim | OK. CTA completo "JÁ SABIA? COMENTE GENERAL / NÃO SABIA? COMENTE RECRUTA" (77–82 s); tela "GOSTOU DO CONTEÚDO? / DEIXA O LIKE" de 82 s ao fim, fala do like termina em 86,0 s; nenhuma frase cortada |
| Título x vídeo | OK. "Drone x navio de guerra: como um barco-robô afunda um gigante" é respondido (alvo, drone, disfarce, enxame, custo) |
| Movimento com PASSO=2 | Aceitável. A cena 3D anda a 15 qps efetivos (grafismos a 30); câmera lenta, sem salto visível. Pode dar leve tremor nos anéis e na fumaça |

## Defeitos menores (backlog)
1. 45–47 s ("Mas a conta assusta"): o navio fica cortado na borda direita, embaixo da coluna de botões do Shorts/Reels/Kwai.
2. 57–59 s ("No Mar Vermelho…"): uma faixa de areia grande corta o canto inferior direito e o navio fica pequeno; plano pouco claro até as pílulas entrarem em 60 s.
3. Linha "Fontes:" a ~80 % da altura e muito pequena (~22 px): legível em tela cheia, quase ilegível no celular; a mais longa chega perto da coluna de botões da direita.
4. A legenda mostra a vírgula da fala ("5,5 metros,", "2024,").
5. Duração 88,1 s, a 1,9 s do teto de 90 s: sem folga se o like ou as pausas crescerem.

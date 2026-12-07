# Status — 2026-12-09_minecraft-mundos-infinitos (lote semanal 06/12, VÍDEO 7; post quarta 09/12 10:00 Cuiabá = 09/12 14:00 UTC; COM TikTok)

Prova da pauta (V36): grade do lote 06/12 (`serie-games/lote/2026-12-06.md`, nº 7, aprovada pelo dono: "Pode produzir os 19, com TikTok em todos"); tema perene de mecanismo ("Como ___ funciona?", Minecraft está na lista de jogos da série). Primeiro tema fora do GTA na semana.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como o Minecraft cria mundos infinitos?** — capa: MUNDOS INFINITOS / NO MINECRAFT? (1º quadro: Pixel acenando ao lado de um morro de blocos que cresce, "?" surgindo)
2. **O mapa do Minecraft é 7 vezes maior que a Terra** — capa: 7x MAIOR / QUE A TERRA (1º quadro: globo pequeno ao lado de uma placa quadrada de blocos)
3. **Um número cria o seu mundo inteiro no Minecraft** — capa: 1 NÚMERO / = 1 MUNDO (1º quadro: semente brilhando que vira um morro de blocos)
- **Escolhida: opção 1**, porque é a frase da grade e a pergunta que as pessoas buscam; o gancho usa o número da opção 2 (7x a Terra) e o payoff responde a promessa ("não é infinito, só na sensação"). A 3 vira a peça 1. As 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como o Minecraft cria mundos infinitos? #shorts" (47 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 7. `pauta_repetida.py "Como o Minecraft cria mundos infinitos?"`: OK (nada parecido em 14 dias nem na fila)
- [x] Checagem (checagem.md): Minecraft Wiki (Seed, Chunk, World generation, World border, Far Lands), Game Developer (Caleb Compton), Alan Zucconi, Dawnosaur, Wikipedia (Perlin noise, Terra), Ken Perlin/NYU, Sportskeeda, minecraft.net (Caves & Cliffs Part II); cada afirmação em 2+ fontes. Fora: seed de texto 32 bits, bugs de bits, Far Lands no Bedrock, post do Notch. **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, mob agressivo ou violência; cena 3D só com objetos genéricos (cubos de desenho, semente, globo, troféu, disquete, termômetro, gota, onda, parede listrada); nenhum bloco/personagem/logotipo do Minecraft na cena 3D
- [x] Roteiro 6 blocos, 190 palavras; gancho 11 palavras ("Como o Minecraft cria um mapa sete vezes maior que a Terra?"); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 9 (pergunta da busca + número "7x a Terra" + "não é mágica"), open loop 8 ("a última engana todo mundo"), especificidade 9 (seed, 18 quintilhões, Perlin/Tron/Oscar, 16 x 16, 30 milhões, Far Lands), ritmo 8, re-hooks 8 (peças 1–4 a cada ~13 s), payoff 8 ("infinito, só na sensação" volta ao título), CTA 8 → média 8,3; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.232 créditos, flow RSi0OjXQptgMLq1XrytZ) → narracao.mp3 (70,6 s; vídeo ≈ 74,8 s com o like) — NÃO regerar
- [x] palavras.py (187/190) + alinhar.py → legendas.json (6 blocos, 10 não casadas interpoladas). O Whisper ouviu "dos centros" em ~56,5 s (texto: "do centro") e "há mais de doze"; conferir no QC do final
- [x] Cena tiktok-geopolitica/motor/cena_minecraft_mundos_infinitos.py (estilo C, Pixel, visual nível 2, 5 zonas; base cena_gta6_keys_reais.py; cartoon.py intocado); tudo na janela 630–1590 da tela dividida. Abertura sem tela parada (Pixel acena, morro de cubos cresce e "?" em 0,12 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 12 cortes "caber", 11 prints) só com imagens OFICIAIS de minecraft.net (prints da Caves & Cliffs Part II, a atualização da nova geração de mundo, + galeria oficial da loja e página About), crédito "Imagens: Mojang Studios"; as Diretrizes de Uso da Mojang (minecraft.net/en-us/usage-guidelines, "Videos, streams, and screenshots") permitem capturas do jogo em vídeo, inclusive monetizado. Recusados: zumbis/espada (SURVIVE, OV_6), aranha (OV_5), key art com logotipo, banner com Steve/Alex. `broll/jogo/fundo_minecraft_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa MUNDOS INFINITOS / NO MINECRAFT?, 4 rótulos, 14 pílulas, 4 linhas de fontes medidas (633 a 716 px, dentro dos 1080), CTA SIM / NÃO, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + crédito + pílula; embaixo = recorte da cena + linha de fontes)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-09_minecraft-mundos-infinitos.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-09_minecraft-mundos-infinitos --post 2026-12-09T10:00`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 09/12 10:00 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam textos 3D pequenos (no 1080 do PC devem ler bem); folha montada à mão (legenda/pílulas do compor simuladas); morros de cubos e torre cruzam a linha de fontes (não são cartões); possível "dos centros" na voz em ~56,5 s; vídeo ≈ 74,8 s (dentro de 60–80)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456949059, post em 09/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

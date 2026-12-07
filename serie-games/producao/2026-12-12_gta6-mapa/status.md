# Status — 2026-12-12_gta6-mapa (lote semanal 06/12, VÍDEO 18; post sábado 12/12 21:30 Cuiabá = 13/12 01:30 UTC; COM TikTok)

Prova da pauta (V36): tema perene da grade do lote 06/12 (nº 18, aprovado pelo dono: "Pode produzir os 19, com TikTok em todos"); o tamanho do mapa é a dúvida nº 1 do GTA 6 desde as prévias (Game Informer 29/09, Edge 30/10, Bloomberg 16/10) e segue em alta depois do lançamento (19/11/2026), com contagens de fãs de prédios e interiores saindo em novembro.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Por que o mapa do GTA 6 parece maior do que é?** — capa: SÓ 2x / O GTA 5? (1º quadro: Pixel ao lado de dois mapas de desenho, um pequeno "GTA 5" e outro só o dobro, com uma lupa mostrando prédios lá dentro)
2. **O mapa do GTA 6 cresceu para dentro** — capa: CRESCEU / PARA DENTRO (1º quadro: prédio de desenho que abre como casa de boneca)
3. **4 truques que fazem o GTA 6 parecer gigante** — capa: 4 TRUQUES (1º quadro: mapa com 4 alfinetes)
- **Escolhida: opção 1 como título, com a capa da opção 1 (SÓ 2x / O GTA 5?)**, porque o título é a pergunta da grade e a capa traz a surpresa checada (a Rockstar fala em "cerca do dobro", não em 5x). O vídeo cumpre a promessa em 4 truques (cidade, ruas, interiores e telhados, regiões) + virada (Rob Nelson: talvez ninguém no time conheça tudo). A 2 e a 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Por que o mapa do GTA 6 parece maior do que é? #shorts" (54 caracteres).
- Ângulo: DENSIDADE x TAMANHO (cidade, ruas estreitas, interiores, telhados e becos, 6 regiões). NÃO repete as Keys (08/12: inspiração, viagem, luz), a água (10/12) nem os detalhes (02/12: areia, clima, vento, suor, som). As Keys aparecem só como nome de uma das 6 regiões.

## Etapas
- [x] Pauta: grade do lote 06/12, nº 18. `pauta_repetida.py "Por que o mapa do GTA 6 parece maior do que é?"`: OK (nada parecido em 14 dias nem na fila) → tema APROVADO, sem troca pelo reserva
- [x] Checagem (checagem.md): VGC, GamingBolt (Game Informer e Bloomberg), IBTimes, TweakTown, FRVR (Edge), Insider Gaming, Beebom, Destructoid, MP1st, Dexerto, PC Guide, GamesRadar; cada afirmação em 2+ fontes. Fora: horizonte e estradas sinuosas como "truque" (nenhuma fonte), km² (só estimativas de fãs), 1.563 prédios/28 % (contagem de fã), 70 %/700+ (vazamento), "GTA 4+5+RDR2 somados" e "3x RDR2". **APROVADO**
- [x] Conformidade: sem arma, tiro, sangue, droga nem crime; objetos genéricos (mapas de desenho, lupa, prédios, casinhas, rua, carrinho, prédio "casa de boneca", seta, tijolos, ilha, mangue, fábrica, montanha, névoa)
- [x] Roteiro 7 blocos, 196 palavras; gancho 10 palavras com número checado ("O mapa do GTA seis é só uns dois GTA cinco."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 (2x x "parece maior" = contraste), open loop 8 ("no fim nem a Rockstar conhece tudo"), especificidade 9 (2x Los Santos, 11x, ruas estreitas, centenas de interiores, 6 regiões com nome), ritmo 8, re-hooks 8 (truques 1–4 a cada 10–12 s, "Mas aí vem a virada"), payoff 8 ("cresceu para dentro"), CTA 8 (CIDADE x MATO) → média 8,1; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.256 créditos, flow rNYIB7yEARhne0gBU9UR) → narracao.mp3 (71,2 s; vídeo ≈ 75,5 s com o like) — NÃO regerar. Fala fiel ao roteiro
- [x] palavras.py ("VI", "V", "11", "3", "4", "cem penas"→"centenas", "Garbert", "Quis", "Grass Rivers", "Calaga" e o "a" extra do "Comenta a cidade" corrigidos no palavras.json para o texto do roteiro) + alinhar.py → legendas.json (7 blocos, 3 não casadas)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_mapa.py (estilo C, Pixel, visual nível 2, 6 zonas; base cena_gta6_dinheiro.py; cartoon.py intocado); tudo na janela 630–1590. Abertura sem tela parada (Pixel acena, mapas e "SÓ 2x" surgem em 0,05–0,2 s). 1ª folha: "A CIDADE" sobreposto ao "2x", prédios novos do bloco 2 atrás do Pixel e beco escondido → corrigidos e refeitos
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 23 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), um por região no bloco 4; sem arma, droga ou conteúdo sensual (recusados no `_sobre`); `broll/jogo/fundo_mapa_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa SÓ 2x / O GTA 5?, 5 rótulos, 16 pílulas, 5 linhas de fontes (até 46 caracteres) na metade de cima, logo acima do crédito (`posicoes.fontes` 0.405), longe do Pixel. CTA CIDADE / MATO, trilha "curioso". `conferir_fontes.py`: ok
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + fontes + crédito; embaixo = recorte da cena)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-12_gta6-mapa.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-12_gta6-mapa --post 2026-12-12T21:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 12/12 21:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): horizonte e estradas sinuosas pedidos na pauta ficaram fora (sem fonte); a seta do telhado (bloco 3) só aparece ~1 s; os 6 objetos das regiões (bloco 4) ficam pequenos no recorte; stills em 270x480 deixam os textos 3D pequenos; folha montada à mão (legenda aproximada); tamanho do mapa só em comparação (a Rockstar não deu km²)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457246925, post em 12/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

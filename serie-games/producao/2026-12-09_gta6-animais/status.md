# Status — 2026-12-09_gta6-animais (lote semanal 06/12, VÍDEO 9; post quarta 09/12 21:30 Cuiabá = 10/12 01:30 UTC; COM TikTok)

Prova da pauta (V36): tema perene da grade do lote 06/12 (nº 9, aprovado pelo dono: "Pode produzir os 19, com TikTok em todos"); "como funciona" de mecânica do GTA 6 (lançado em 19/11/2026), com guias de animais saindo toda semana (GTABoss 21/11, AllThingsHow 25/11, eGamers 21/11, games.gg 28/11, GameTyrant, GTABoom).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como funcionam os animais selvagens do GTA 6?** — capa: 255 BICHOS / NO GTA 6 (1º quadro: Pixel com binóculo + jacaré de desenho saindo da água + "255" surgindo)
2. **O jacaré do GTA 6 dá o bote? Entenda os animais** — capa: O JACARÉ / DÁ O BOTE? (1º quadro: jacaré de desenho com a boca aberta x Pixel recuando)
3. **Binóculo ou jacaré? Os 255 animais do GTA 6** — capa: BINÓCULO / OU JACARÉ? (1º quadro: binóculo x jacaré em pedestais)
- **Escolhida: opção 1**, porque é a frase de busca do tema da grade ("animais", "GTA 6") e o vídeo responde em 4 peças (o pântano, o bote, o binóculo, o cachorro) + virada (a caça existe, mas para registrar um bicho o binóculo basta). A 2 vira re-hook do bloco 2 e a 3 vira o CTA; as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como funcionam os animais selvagens do GTA 6? #shorts" (53 caracteres).
- Ângulo: como os bichos vivem, reagem e entram no registro. NÃO repete os pedestres (25/11), as 6 estrelas (30/11), os cheats (05/12), a furtividade (08/12 21:30) nem o "zerar 100%" (09/12 15:30: aqui o registro de animais é só 1 peça, sem lista de tarefas dos 100%).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 9. `pauta_repetida.py "Como funcionam os animais selvagens do GTA 6?"`: só aviso por palavras soltas ("funcionam", "gta6": pedestres 25/11, 6 estrelas 01/12, cheats 05/12), nenhum sobre animais → tema APROVADO, sem troca pelo reserva
- [x] Checagem (checagem.md): GTABoss, eGamers, GameTyrant, games.gg, AllThingsHow, GTABoom, Gfinity, Dexerto; cada afirmação em 2+ fontes. Fora: "100 de 255" (já é o truque do vídeo 8, mesmo dia 15:30), raça de cão/gato e peixe nadando (só eGamers), bicho que se assusta (só GameTyrant), carinho mexendo na reputação (divergente), POACH, 170 espécies, 61 de caça, predador e qualquer abate. **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue nem morte de animal; a caça só aparece como aba/lugar no mapa; o "bote" é o jacaré abrindo a boca e dando um tranco (sem contato). Objetos genéricos (jacaré, ave, cachorro, binóculo, botão, fichas, mangue, piscina, mapa com pegadas)
- [x] Roteiro 7 blocos, 194 palavras; gancho 12 palavras com número checado ("No GTA seis, são duzentos e cinquenta e cinco bichos para descobrir."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 (255 + loop "o mais perigoso mora no pântano"), open loop 8 (4 peças + virada), especificidade 7 (Grassrivers, mangue, meio submerso, segura um botão, carinho/bronca, aba e mapa), ritmo 8, re-hooks 8 ("Chegou perto a pé?", "E não é lenda", "Sem chegar perto", "Mas aí vem a virada"), payoff 8 ("o melhor caçador de bichos usa binóculo"), CTA 9 (BINÓCULO x JACARÉ) → média 8,0; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.225 créditos, flow UGMoYqVzTQeAqIZSvOUb) → narracao.mp3 (70,8 s; vídeo ≈ 75,2 s com o like) — NÃO regerar. Voz limpa, sem palavra engolida
- [x] palavras.py (números em dígito e "Pântano/Bote" maiúsculos corrigidos no palavras.json; "255" dividido em 5 palavras) + alinhar.py → legendas.json (7 blocos, 3 não casadas, pontuação)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_animais.py (estilo C, Pixel, visual nível 2, 6 zonas; base cena_gta6_furtividade.py; cartoon.py intocado); tudo na janela 630–1590. Abertura sem tela parada (Pixel acena, "255", ave, cachorro e jacaré surgem em 0,1–0,45 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 16 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma, droga ou conteúdo sensual (recusados no `_sobre`: Grassrivers_01/06/07/08, Mount_Kalaga_03/04, Leonida_Keys_05; Grassrivers_04 só recortado no canto dos jacarés, sem viatura); `broll/jogo/fundo_animais_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa 255 BICHOS / NO GTA 6, 5 rótulos, 11 pílulas, 2 linhas de fontes medidas (667 e 660 px, dentro dos 1080) na metade de cima, logo acima do crédito (`posicoes.fontes` 0.405), longe do Pixel. CTA BINÓCULO / JACARÉ, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + fontes + crédito; embaixo = recorte da cena)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-09_gta6-animais.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-09_gta6-animais --post 2026-12-09T21:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 09/12 21:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam os textos 3D pequenos; folha montada à mão (legenda aproximada, sem pílulas); o "255" do gancho também aparece no vídeo 8 (zerar 100%, mesmo dia 15:30), mas lá como "100 de 255" e aqui só como tamanho do registro; no bloco 2 (31,6 s) o jacaré pequeno da piscina fica quase escondido pela borda branca

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457005377, post em 09/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

# Status — 2026-12-10_gta6-radios (lote semanal 06/12, VÍDEO 11; post quinta 10/12 15:30 Cuiabá = 10/12 19:30 UTC; COM TikTok)

Prova da pauta (V36): tema perene da grade do lote 06/12 (nº 11, aprovado pelo dono: "Pode produzir os 19, com TikTok em todos"); "como funciona" de mecânica do GTA 6 (lançado em 19/11/2026), com guias de rádio saindo toda semana (VGC 19/11, Kotaku 24/11, GIGA 27/11, op.gg, gta6.house, gta6map).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como funcionam as rádios do GTA 6?** — capa: 22 RÁDIOS / NO GTA 6 (1º quadro: Pixel ao lado de um rádio de carro gigante, "22" surgindo + notas musicais saindo)
2. **Dá para ouvir a rádio do GTA 6 sem carro? Entenda** — capa: RÁDIO / SEM CARRO? (1º quadro: Pixel de fone andando, carro vazio atrás)
3. **Rap ou country? As 22 rádios do GTA 6** — capa: RAP OU / COUNTRY? (1º quadro: dois rádios em pedestais com notas de cores diferentes)
- **Escolhida: opção 1**, porque é a frase de busca do tema da grade ("rádios", "GTA 6") e o vídeo responde em 4 peças (o dial, os locutores, o carro, o lugar) + virada (música licenciada: tem até botão para silenciar na live, e tem faixa inédita). A 2 vira o loop do gancho ("dá para ouvir até sem carro") e a 3 vira o CTA; as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como funcionam as rádios do GTA 6? #shorts" (42 caracteres).
- Ângulo: a rádio DENTRO do jogo (dial, estilos, locutores, carro, fone, música licenciada). NÃO repete o vídeo da Billboard (01/12: álbum nº 1, "unidades", vendas, vinil, streaming): aqui não há parada, álbum, vendas nem números do disco; a faixa inédita é só 1 frase da virada. Sem nome de música nem de artista, sem áudio de música.

## Etapas
- [x] Pauta: grade do lote 06/12, nº 11. `pauta_repetida.py "Como funcionam as rádios do GTA 6?"`: só aviso por palavras soltas ("funcionam", "gta6": pedestres 25/11, 6 estrelas 01/12, cheats 05/12), nenhum sobre rádio; Billboard (01/12) conferido à mão: outro ângulo (álbum nº 1/unidades) → tema APROVADO, sem troca pelo reserva
- [x] Checagem (checagem.md): VGC, op.gg, GIGA, MP1st (anúncio da Rockstar), GamesRadar, Kotaku, gta6map, gta6.house, Inven Global, TechRadar; cada afirmação em 2+ fontes. Fora: total de músicas (divergente), rádio que muda por região/tipo de carro (sem fonte para o GTA 6), caixas de som pelo mapa (fonte única), preço/nome da loja do fone, nomes de rádio/música/artista. **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue, droga nem conteúdo sensual; sem áudio de música; objetos genéricos (rádio de carro, carrinho, fone, celular, notas, microfone, controle sem marca, discos sem arte, lojinha, alto-falante)
- [x] Roteiro 7 blocos, 195 palavras; gancho 7 palavras com número checado ("No GTA seis, são vinte e duas rádios."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 (22 + loop "dá para ouvir até sem carro"), open loop 8 (4 peças + virada, fechado no payoff "no carro ou a pé"), especificidade 8 (20 + 2, 6 estilos, seta + botões de cima, último motorista, fone na loja, mudo na live), ritmo 8, re-hooks 8 ("E ainda tem rádio secreta", "pela primeira vez na série", "E o carro lembra", "Mas aí vem a virada"), payoff 8, CTA 9 (RAP x COUNTRY) → média 8,1; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.255 créditos, flow ZHntwfncOSX4CsZ87M3H) → narracao.mp3 (71,2 s; vídeo ≈ 75,5 s com o like) — NÃO regerar. Voz limpa
- [x] palavras.py ("Todecast!" do Whisper corrigido para "podcast." no palavras.json) + alinhar.py → legendas.json (7 blocos, 8 não casadas, pontuação)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_radios.py (estilo C, Pixel, visual nível 2, 6 zonas; base cena_gta6_animais.py + modelos da cena_gta6_billboard.py; cartoon.py intocado); tudo na janela 630–1590. Abertura sem tela parada (rádio, "22" e notas surgem em 0,05–0,4 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 16 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma, droga ou conteúdo sensual (recusados no `_sobre`); `broll/jogo/fundo_radios_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa 22 RÁDIOS / NO GTA 6, 5 rótulos, 13 pílulas, 2 linhas de fontes medidas (602 e 666 px, dentro dos 1080) na metade de cima, logo acima do crédito (`posicoes.fontes` 0.405), longe do Pixel. CTA RAP / COUNTRY, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + fontes + crédito; embaixo = recorte da cena)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-10_gta6-radios.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-10_gta6-radios --post 2026-12-10T15:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 10/12 15:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam os textos 3D pequenos; folha montada à mão (legenda aproximada, sem a troca de número por dígito); "NO AR" pisca e some em parte dos quadros; o alto-falante do "mudo" tem o cone virado para o X (lê como "mudo", mas o desenho é simples)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457064031, post em 10/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

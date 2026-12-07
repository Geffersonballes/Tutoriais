# Status — 2026-12-06_gta6-despistar-policia (lote semanal 06/12, VÍDEO 1; post segunda 07/12 21:30 Cuiabá = 08/12 01:30 UTC; COM TikTok)

Prova da pauta (V36): outlier do radar viral de 05/12 (Techno Gamerz, 9,8 mi e 5 mi), escolha do dono ("pode fazer o de como despistar a polícia"); tema perene (mecânica do jogo, não envelhece).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como despistar a polícia no GTA 6?** — capa: COMO DESPISTAR / A POLÍCIA NO GTA 6? (1º quadro: Pixel + viatura genérica atrás do carrinho, "5 PEÇAS")
2. **Pisar fundo não despista a polícia no GTA 6** — capa: PISAR FUNDO / NÃO ADIANTA (1º quadro: velocímetro no máximo com X vermelho)
3. **5 jeitos de sumir do mapa no GTA 6** — capa: SUMIR DO MAPA / NO GTA 6 (1º quadro: círculo vermelho de busca no mapa em miniatura)
- **Escolhida: opção 1**, porque é a frase buscada (mesma do outlier e do pedido do dono) e o vídeo responde peça por peça; a 2 vira a falsa resposta do gancho e as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como despistar a polícia no GTA 6? #shorts" (42 caracteres).

## Etapas
- [x] Pauta: `pautas_do_dono.md` "LOTE DE 06/12" (escolha do dono). `pauta_repetida.py`: OK. Sem repetir o Short das 6 estrelas (testemunha, ícones, cores, helicóptero, troca de roupa fora).
- [x] Checagem (checagem.md): KeenGamer, GTABoom, Red Bull, Gfinity, allthings.how, Beebom, OfZen; cada afirmação em 2+ fontes; cães "segundo guias". **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue, violência; cães só "faro"; sem destruir câmera nem máscara; viaturas genéricas sem brasão
- [x] Roteiro 8 blocos, 190 palavras; gancho 10 palavras ("Como despistar a polícia no GTA seis? Pisar fundo não adianta."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 8, open loop 8 ("a ordem importa"), especificidade 7, ritmo 8, re-hooks 8 ("Na frente deles, não adianta", "Mas cuidado: cães"), payoff 8 (Foco + esfriar), CTA 9 → média 8,0; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.255 créditos, flow vbxP2ELXuIQjHDmwDcaD) → narracao.mp3 (70,4 s; vídeo ≈ 74,7 s com o like) — NÃO regerar
- [x] palavras.py (192/190; corrigido 1 "esconderijo" duplicado pelo whisper e grafias Pisar/engana/Lucia) + alinhar.py → legendas.json (8 blocos)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_despistar_policia.py (estilo C, Pixel, visual nível 2, 7 zonas; cartoon.py intocado); tudo na janela 630–1590 da tela dividida. Abertura sem tela parada (Pixel acena, faixas da pista correm e "?" surge em 0,15 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 17 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma/tiro/sensual (recusados: Lucia_Caminos_07, Jason_and_Lucia_11, Mount_Kalaga_03, por arma); `broll/jogo/fundo_despistar_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa COMO DESPISTAR / A POLÍCIA NO GTA 6?, 6 rótulos (≤ 1000 px), 15 pílulas, 2 linhas de fontes medidas (628 e 585 px, dentro dos 1080 — corrige o "ontes" de 02/12), CTA CARRO / A PÉ, trilha "tenso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + crédito; embaixo = recorte da cena + linha de fontes). Corrigido: moldura do termômetro azul aparecia na zona do Foco antes da hora
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-06_gta6-despistar-policia.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-06_gta6-despistar-policia --post 2026-12-07T21:30`)
- [ ] Dono valida (vídeo 1 do lote) antes dos outros 6; QC do final.mp4 + `conferir_youtube.py`; agendar 07/12 21:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam textos 3D pequenos (no 1080 do PC devem ler bem); folha montada à mão (legenda/pílulas do compor não aparecem); no 1º quadro a cena 3D só tem o "?" e a pista (a capa cobre o 1,3 s inicial)

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456710164, post em 07/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

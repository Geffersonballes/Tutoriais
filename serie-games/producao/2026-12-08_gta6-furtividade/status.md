# Status — 2026-12-08_gta6-furtividade (lote semanal 06/12, VÍDEO 6; post terça 08/12 21:30 Cuiabá = 09/12 01:30 UTC; COM TikTok)

Prova da pauta (V36): tema perene da grade do lote 06/12 (nº 6, aprovado pelo dono: "Pode produzir os 19, com TikTok em todos"); "como funciona" de mecânica do GTA 6 (lançado em 19/11/2026), com guias de furtividade saindo toda semana (NoobFeed 19/11, Nerds Chalk 21/11, DTGRE 22/11, AllThingsHow 24/11, GameBrief 02/12).

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Furtividade no GTA 6: como ficar invisível** — capa: INVISÍVEL NO GTA 6 / COMO? (1º quadro: Pixel agachado atrás de arbusto + olho e orelha gigantes + "2 JEITOS" surgindo)
2. **O guarda do GTA 6 te pega de 2 jeitos** — capa: 2 JEITOS / DE TE PEGAR (1º quadro: olho gigante x orelha gigante)
3. **Agachado ou no assobio? Furtividade no GTA 6** — capa: AGACHADO / OU ASSOBIO? (1º quadro: Pixel agachado x nota musical)
- **Escolhida: opção 1**, porque é a frase de busca do tema da grade ("furtividade", "invisível") e o vídeo responde em 4 peças (olho, agachar, ouvido, cobertura) + virada (o barulho a seu favor). A 2 vira o gancho falado (número checado: olho + ouvido) e a 3 vira o CTA; as 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Furtividade no GTA 6: como ficar invisível #shorts" (51 caracteres).
- Ângulo: ficar invisível ANTES de ser visto. NÃO repete o "despistar a polícia" (07/12 21:30: sair da vista DEPOIS da perseguição, área de busca, esconderijo, separar o casal, modo Foco, cães), as 6 estrelas (30/11) nem o assalto (08/12 10:00).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 6. `pauta_repetida.py "Furtividade no GTA 6: como ficar invisível"`: OK antes de criar a pasta (depois só acusa a própria pasta). Sem repetir despistar (07/12 21:30), 6 estrelas (30/11), perfil criminoso (02/12) nem assalto (08/12 10:00)
- [x] Checagem (checagem.md): AllThingsHow (ajuda do jogo), GameBrief, DTGRE, ppe.pl, NoobFeed, Nerds Chalk, GameTyrant, Critical Hits; cada afirmação em 2+ fontes. Fora: sombra/escuridão (só NoobFeed), a frase do Rob Nelson sobre "vision cones" (só games.gg), anéis de barulho no minimapa (2ª mão). **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue nem derrubar/eliminar guarda (takedown e silenciador ficaram fora); objetos genéricos (olho, orelha, guarda de desenho sem brasão, cone achatado, botão, trailer, parede, arbusto, garrafa, nota musical)
- [x] Roteiro 7 blocos, 197 palavras; gancho 10 palavras com número checado ("No GTA seis, o guarda te pega de dois jeitos."); `conferir_gancho.py --serie games`: ok
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 (número + falsa resposta "Basta se esconder no escuro?"), open loop 8 (4 peças + virada), especificidade 7 (botão, devagar, parede/trailer/mato, garrafa, assobio), ritmo 8, re-hooks 8 ("Mas atenção", "O alerta subiu?", "Mas aí vem a virada"), payoff 8 ("invisível é quem não é visto nem ouvido", volta ao gancho), CTA 9 (AGACHADO x ASSOBIO) → média 8,0; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, 1.234 créditos, flow fNydW5DEjgxonlsDNBWu) → narracao.mp3 (68,9 s; vídeo ≈ 73,3 s com o like) — NÃO regerar. A voz engoliu 2 palavrinhas ("e seu personagem", "joga seu favor"), sem mudar o sentido
- [x] palavras.py (Whisper ouviu "a subia/a subiu" no lugar de assobia/assobio, "Preça", números em dígito: corrigidos no palavras.json) + alinhar.py → legendas.json (7 blocos, 2 não casadas = as palavrinhas engolidas)
- [x] Cena tiktok-geopolitica/motor/cena_gta6_furtividade.py (estilo C, Pixel, visual nível 2, 6 zonas; base cena_gta6_assalto.py; cartoon.py intocado); tudo na janela 630–1590. Abertura sem tela parada (Pixel acena, olho e orelha surgem, "2 JEITOS" em 0,15 s)
- [x] TELA DIVIDIDA: fundo_jogo.json (versao 4, layout dividida, 16 cortes "caber") só com prints OFICIAIS do pacote GTAVI_Screenshots.zip (rockstargames.com/VI/media), sem arma, droga ou conteúdo sensual (lista de recusados no `_sobre`); `broll/jogo/fundo_furtividade_v1.mp4` no Picsart (url_fundo)
- [x] grafismos.json: capa INVISÍVEL NO GTA 6 / COMO?, 5 rótulos, 14 pílulas, 2 linhas de fontes medidas (640 e 672 px, dentro dos 1080) e colocadas na metade de cima, logo acima do crédito (`posicoes.fontes` 0.405): em 0.80 cruzavam a cabeça do Pixel, o cone e os guardas. CTA AGACHADO / ASSOBIO, trilha "tenso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (em cima = fundo oficial no mesmo tempo + fontes + crédito; embaixo = recorte da cena)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-08_gta6-furtividade.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-08_gta6-furtividade --post 2026-12-08T21:30`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 08/12 21:30 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): stills em 270x480 deixam os textos 3D pequenos; folha montada à mão (legenda aproximada, sem pílulas); no bloco 1 o cone de visão sobe e passa por cima do texto 3D "ALERTA SUBINDO" por ~1 s; as ondas vermelhas do bloco 3 ficam grossas

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 456911528, post em 08/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

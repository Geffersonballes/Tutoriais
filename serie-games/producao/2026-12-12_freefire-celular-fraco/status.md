# Status — 2026-12-12_freefire-celular-fraco (lote semanal 06/12, VÍDEO 16; post sábado 12/12 10:00 Cuiabá = 12/12 14:00 UTC; COM TikTok)

Prova da pauta (V36): grade do lote 06/12 (`serie-games/lote/2026-12-06.md`, nº 16, aprovada pelo dono: "Pode produzir os 19, com TikTok em todos"); tema perene de mecanismo ("Como ___?"); Free Fire está na lista de jogos da série e o Brasil é um dos maiores mercados do jogo.

## Título e capa (V34, ANTES do roteiro) — 3 opções
1. **Como o Free Fire roda até em celular fraco?** — capa: RODA ATÉ NO / CELULAR FRACO? (1º quadro: Pixel espantado segurando um celular velho e rachado que acende, chip pequeno girando)
2. **O Free Fire pede só 1 GB de memória** — capa: SÓ 1 GB? (1º quadro: pente de memória minúsculo ao lado de um gigante)
3. **150 milhões de jogadores por dia num jogo leve** — capa: 150 MILHÕES / POR DIA (1º quadro: contador subindo sobre um mapa do Brasil de brinquedo)
- **Escolhida: opção 1**, porque é a frase da grade e o que as pessoas buscam ("free fire celular fraco"); o gancho usa o número da opção 2 (1 GB de RAM, mínimo no Android) e o payoff responde a promessa ("feito para o celular que o povo tem"). A 3 vira o segredo 4. As 3 ficam para o "Testar e comparar" do Studio.
- YouTube: "Como o Free Fire roda até em celular fraco? #shorts" (51 caracteres).

## Etapas
- [x] Pauta: grade do lote 06/12, nº 16. `pauta_repetida.py "Como o Free Fire roda até em celular fraco?"`: AVISO falso positivo (bate só "até, roda" com "Por que o GTA 6 roda a só 30 FPS até no PS5 Pro?", 24/11 — outro jogo e outro assunto). Tema mantido (não precisou de reserva)
- [x] Checagem (checagem.md): Vandal, suporte Garena, App Store (Garena), Wikipedia, Sportskeeda, GuruGamer, Sensor Tower, Free Fire Mania, Game World Observer, Olhar Digital; cada afirmação em 2+ fontes. Fora: RAM recomendada, tamanho exato no Android, duração do PUBG Mobile, jogadores ativos em 2026, prêmio do Google Play (fontes divergem). **APROVADO**. `conferir_fontes.py`: ok
- [x] Conformidade: sem arma, tiro, sangue, "matar" ou violência na fala, na tela e na legenda ("partida", "sobreviver"); cena 3D só com objetos genéricos (celulares sem marca, pente de memória, caixa de arquivo, árvores, chip, engrenagem, ilha de brinquedo com bonequinhos, relógio, globo, troféu, barras); nenhum personagem, logotipo, arma ou arte do Free Fire. Sem incentivo a comprar diamantes/itens. Aviso de marca da Garena na legenda do post
- [x] Roteiro 6 blocos, 196 palavras; gancho "Só um giga? É o mínimo de memória do Free Fire no Android." (pergunta + número em 1,5 s); `conferir_gancho.py --serie games`: ok (1ª versão deu 3 avisos — frase de 14 palavras, sem número/pergunta em 3 s, 205 palavras — corrigidos)
- [x] Crítico de retenção (V33, nota 0–10): gancho 8 (pergunta + número checado + promessa "o último explica o Brasil"), open loop 8, especificidade 9 (1 GB, 1,5 GB, 50, 10 min, 100, 12%, 150 mi), ritmo 8, re-hooks 8 (segredos 1–4 a cada ~11 s), payoff 8 ("feito para o celular que o povo tem" responde o título), CTA 8 (normal x MAX) → média 8,1; segue
- [x] Voz do dono (ElevenLabs eleven_v4, voice Dt3IFiwrxXdZMMFz4Ai0, 1 geração, ~1.303 créditos, flow 075PDYSPPkUffVP3QtIt) → narracao.mp3 (70,7 s; vídeo ≈ 75 s com o like) — NÃO regerar
- [x] palavras.py (189/199, diferença = números em algarismo pelo Whisper) + alinhar.py → legendas.json (6 blocos, 17 não casadas interpoladas). Whisper ouviu "fluindo" como "fioindo" e "daqui" como "aqui"; a legenda usa a grafia do roteiro — conferir no QC do final
- [x] Cena tiktok-geopolitica/motor/cena_freefire_celular_fraco.py (estilo C, Pixel, visual nível 2, 5 zonas; helpers e padrão de cena_fortnite_mapa.py; cartoon.py intocado). Abertura sem tela parada (Pixel em espanto, celular e pente nascendo em 0,05–0,1 s)
- [x] IMAGENS: **só o Pixel em tela inteira, SEM tela dividida e SEM fundo_jogo.json**, como no Fortnite (2026-12-10_fortnite-mapa). Motivo (pedido do dono nesta produção): o Free Fire tem armas em quase todas as artes oficiais. Sem montar_fundo_jogo.py e sem upload no Picsart. Na legenda do post vai o aviso "Free Fire e Free Fire MAX são marcas da Garena; este vídeo não é oficial e não tem ligação nem endosso da Garena"
- [x] grafismos.json: capa RODA ATÉ NO / CELULAR FRACO?, 4 rótulos, 16 pílulas, 5 linhas de fontes medidas (410 a 764 px, dentro dos 1080), CTA NORMAL / MAX, trilha "curioso"
- [x] Stills na nuvem (preview PCT=50, 12 tempos) → folha_contato.jpg 6x2 (quadro inteiro + capa, rótulo, pílula, legenda e fontes simulados). Ajustes depois da 1ª folha: pente de memória maior no gancho, celular afastado da barra (segredo 1), globo menor para não cobrir o troféu (segredo 4)
- [x] Render final SÓ no PC: render_fila/pendente/2026-12-12_freefire-celular-fraco.json (vigia: `python3 ferramentas/vigiar_render.py 2026-12-12_freefire-celular-fraco --post 2026-12-12T10:00`)
- [ ] QC do final.mp4 + `conferir_youtube.py`; agendar 12/12 10:00 (TikTok + YouTube + FB + IG, marca 8356514) + Kwai — NÃO agendado nesta sessão
- Defeitos menores (backlog): em tela inteira a legenda (0,63) passa por cima dos objetos em alguns trechos (padrão do layout); o título 3D "SEGREDO X" repete o rótulo do compor; folha montada à mão (legenda/pílulas simuladas, CTA não desenhado); no segredo 1 a barra de armazenamento ainda encosta no celular em perspectiva; Blender pode trocar o "≈" do texto 3D por outro glyph se a fonte padrão não tiver — conferir no final

## Conferência do gestor de processos (07/12)
- Agendado no Metricool 8356514: post 457196850, post em 12/12 (fonte: `serie-games/historico.md`). Os itens `[ ]` acima ficaram abertos depois do agendamento.
- Hora do QC e do agendamento: sem registro. Saldo do ElevenLabs: sem registro (proposta G11/G12 em `docs/processos.md`).

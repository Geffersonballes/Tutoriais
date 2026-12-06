---
name: cronicas-da-varinha
description: Projeto 3. Canal dark bilíngue sobre o universo Harry Potter, Crônicas da Varinha (PT-BR) e Chronicles of the Wand (EN), no YouTube (longos de 12 a 14 min + Shorts de funil) e no Facebook, com marca própria no Metricool (nunca 8356514, 8049742, 8357037 ou 8368938). O Gemini manda pauta e roteiro e o Claude checa, produz, pede o render ao PC e agenda. Use para produzir, retomar ou agendar um vídeo do canal, ou quando o dono falar em "Crônicas da Varinha", "Chronicles of the Wand", "canal de Harry Potter" ou "projeto 3".
---
# Projeto 3 — Crônicas da Varinha / Chronicles of the Wand

Configuração, datas, ritmo, marcas e custos: `projeto3/cronicas-da-varinha/config.md` (leia antes de tudo).
Modelo de pipeline: a skill `games-fase-por-fase` (pauta → roteiro magnético → voz → render no PC → QC → agendamento),
adaptada para longo 16:9 + Shorts e para 2 idiomas. **Não mexa** em pastas, rotinas, agendamentos ou marcas das Partes 1 e 2.

## Portões (não pulam)
⛔ fatos em 2 fontes · ⛔ conformidade (direitos e marca registrada) · ⛔ OK do dono para gastar crédito ·
⛔ OK do dono na prévia de formato novo · ⛔ render final só no PC · ⛔ selo de IA · ⛔ trava do post (`conferir_post.py`).

## 1. Pauta
1. Fonte principal: o pacote ou a pauta do **Gemini** na pasta do Drive do dono (`15zEaQ787uf3rIDwwrR-CVCZqdxSEOKuN`).
   Leia com o conector Google Drive e copie para `producao/<pasta>/pacote_gemini.md`.
2. Sem pacote novo: use o calendário do doc 02 (10 primeiros vídeos) e o `radar/<data>.md`. Mistura do doc 02:
   50 % hype da série da HBO, 30 % cânone evergreen, 20 % do esforço em Shorts de funil.
3. Confira `historico.md` e `producao/` para não repetir. Do viral, só o tema e a estrutura.

## 2. Checagem ⛔ (`verificador-de-fatos`)
O roteiro do Gemini **não é fonte**. Cada afirmação (datas, elenco, locações, falas, "a HBO confirmou…") precisa de
2 fontes independentes, registradas em `checagem.md`. A que tiver 1 fonte vira "segundo X". Rumor vira "rumor". Teoria aparece
como teoria ("a teoria mais forte é…"). O que não se sustenta sai do roteiro nas duas línguas.

## 3. Roteiro (revisão, não reescrita)
- Mantenha a estrutura do Gemini: gancho em 30 s sem saudação → contexto → 3 atos → virada → pergunta polêmica
  e card do próximo vídeo.
- Aplique o método do roteiro magnético (V33) no gancho e nos re-hooks: `critico-de-retencao` (até 2 rodadas) e,
  se o gancho ficar < 8, `doutor-de-gancho`.
- PT: `revisor-de-portugues`, que também prepara a pronúncia (nomes em inglês: "Dumbledore", "Hogwarts"). EN: revisão
  de fluência pelo próprio Claude.
- `revisor-de-conformidade` ⛔ com as regras de direitos do `config.md`: sem cena corrida, sem música de John Williams,
  sem deepfake, sem página escaneada e sem "Harry Potter" no nome do canal.

## 4. Arte e storyboard
- Siga o guia de cenas do pacote: troca de imagem a cada 6 a 10 s no longo e a cada 3 a 4 s no Short.
- Arte **autoral**: pintura a óleo digital *dark academia*, gravura, mapa em pergaminho, tipografia animada e Ken Burns.
  Personagens só de costas, em silhueta, por objetos ou pelas mãos. Nunca o rosto de ator.
- Gerar imagem gasta crédito: mostre ao dono a estimativa (quantidade × custo) e espere o OK. A trava
  `trava_elevenlabs.py` vale (1 geração por vez).
- Registre a origem e a licença de toda imagem e trilha em `arte/creditos.md`. Trilha só royalty-free.

## 5. Voz (ElevenLabs) — gasta crédito
- Antes: `account_get_usage` + estimativa (caracteres PT + EN) → OK do dono → 1 geração por texto (`generations_count` 1).
- Voz PT e voz EN escolhidas uma vez com o dono e anotadas no `config.md`. Depois, sempre as mesmas.
- Gere também o arquivo de tempos por palavra para a legenda.

## 6. Montagem e render
- `cena.py` (Blender, imagens em planos com câmera Ken Burns) + `compor.py` (voz, legenda, trilha e selo de IA) na
  pasta do vídeo. Longo em 1920x1080; Short em 1080x1920.
- **Prévia na nuvem só em baixa qualidade** para o dono aprovar o formato (o 1º vídeo e todo formato novo).
- **Render final só no PC:** pedido em `render_fila/pendente/<id>.json` com `"sessao": "projeto3"` e o horário do post
  em UTC (`post`). Siga `render_fila/LEIA.md` e rode `python3 ferramentas/vigiar_render.py <id> --post <horário>`. Se der
  ALERTA, avise o dono (PushNotification + uma linha na conversa) a cada 30 min e continue esperando. Se não der tempo,
  adie o post para quando o vídeo ficar pronto + 15 min.
- O formato do pedido para o worker (hoje ele conhece "games", "longo" e "parte1") será combinado com o dono antes do
  1º render.

## 7. QC
`controle-de-qualidade`: frames e áudio (legenda em sincronia, nada cortado, sem tela preta, áudio sem estouro, duração),
selo de IA visível, créditos, e nenhum trecho oficial com mais de 5 s ou com o áudio original.

## 8. Agendamento (Metricool)
- Só nas marcas do projeto 3 (`ferramentas/regras_post.json` → `projeto3.marcas`). Elas ficam vazias até o dono criar
  a marca e o blogId ser confirmado com `getBrandSettings`.
- YouTube: `youtubeData.isAiGeneratedContent: true`, categoria `ENTERTAINMENT`, título, descrição com capítulos e tags
  do pacote. Short com o "vídeo relacionado" apontando para o longo (o dono marca no YouTube Studio).
- Rotinas e agendamento automático só depois do OK do dono ao plano.

## 9. Fechamento
Linha no `historico.md`, `status.md` completo e, se mudou processo, entrada em `docs/processos.md` (Parte 3) e no mural
(`python3 ferramentas/conferir_mural.py` antes do push). Git: branch `claude/nifty-noether-jtt32a`, fetch + merge antes
do push, sem force-push.

# Projeto 3 — Crônicas da Varinha / Chronicles of the Wand

Projeto separado das Partes 1 e 2 (sessão própria). Não usa pastas, rotinas, agendamentos nem marcas das outras partes.
No Metricool, **nunca** usar 8356514, 8049742, 8357037 ou 8368938.

## O canal
- **Assunto:** universo Harry Potter: série da HBO, mistérios dos livros, teorias e cânone pouco conhecido.
- **Canais:** **Crônicas da Varinha** (PT-BR, @cronicasdavarinha) e **Chronicles of the Wand** (EN, @chroniclesofthewand).
  O nome evita "Harry Potter" e "Hogwarts", que são marcas registradas.
- **Formato:** canal dark (sem rosto), com voz de IA da ElevenLabs (dono, 05/12).
- **Divisão do trabalho** (docs do dono no Drive): o **Gemini** faz o radar, a estratégia, o SEO e o roteiro. O **Claude**
  confere os fatos, revisa, produz a arte, a voz, a legenda e a montagem, pede o render ao PC, faz o QC e agenda.
- **Docs de origem (Drive, pasta "Crônicas da Varinha"):** `15zEaQ787uf3rIDwwrR-CVCZqdxSEOKuN`
  - 01 Briefing estratégico: `1wWpvrWV_bFF0U45yelvRhwruBpUFSCPRTbynmQDhAUE`
  - 02 Planejamento bilíngue e pauta dos 10 primeiros: `1cPvBZ4AbrV28TQ_R2IDMtdLhYYCFd8Pj9kRc82JOeuM`
  - 03 Pacote do Vídeo 01 (Dumbledore): `1TYF98oS_JRCHIbxF2Cdjz7Was1GoIXJNk6oHjQZIcOs`

## Datas que mandam no calendário (conferidas em 2 fontes em 06/12)
- **25/12/2026:** estreia da série da HBO, com 2 episódios (TheWrap, Washington Times e Deseret). Os episódios
  semanais aos domingos, de 03/01 a 07/02, foram noticiados, mas ainda não estão confirmados pela HBO (MuggleNet).
- **01/02/2027:** o YouTube passa a pedir 8.000 h em 365 dias (ou 20 mi de views de Shorts em 90 dias) para entrar no
  YPP. Quem já é parceiro não é afetado (YouTube Blog, TheNextWeb, vidIQ). A meta do sprint é chegar a 1.000 inscritos
  e 4.000 h antes disso.

## Ritmo (PROPOSTA, espera o OK do dono)
O dono pediu 14 vídeos por semana. O plano do Gemini tem 2 longos por semana com Shorts de funil. Proposta para fechar 14:
- **2 longos por semana** (12 a 14 min, 16:9), cada um em PT e em EN = 4 uploads;
- **5 Shorts por semana em cada idioma** (35 a 45 s, 9:16), cortados dos longos = 10 uploads.

## Redes e marca no Metricool
- **YouTube:** um canal por idioma. Cada marca do Metricool conecta **um** canal do YouTube, então são 2 marcas:
  - marca PT (Crônicas da Varinha): blogId **PENDENTE** (o dono cria em 06/12; pegar com `getBrandSettings`);
  - marca EN (Chronicles of the Wand): blogId **PENDENTE**.
- **Facebook:** a definir com o dono (página própria do canal: Reels e vídeos longos).
- Ao receber o blogId, ele entra em `ferramentas/regras_post.json` → `projeto3.marcas`. Só os posts deste projeto usam
  essas marcas.

## Regras fixas (dono)
1. Nada que gaste dinheiro ou crédito sem o OK do dono nesta conversa: ElevenLabs (voz e imagem), Picsart pago,
   anúncios. Antes de cada lote, mostrar a estimativa de crédito.
2. Não apagar nada sem perguntar.
3. Render final **só no PC** do dono, pela `render_fila/`. Na nuvem, só prévia em qualidade baixa.
4. **Selo de IA sempre**: "Conteúdo gerado com IA" na tela, e no YouTube `isAiGeneratedContent: true`
   (conteúdo alterado ou sintético).
5. Não copiar vídeos de terceiros: do viral, só o tema e a estrutura.
6. **Fatos conferidos em 2 fontes.** O roteiro do Gemini não é fonte: cada afirmação passa pelo `verificador-de-fatos`.
   O que tiver uma fonte só vira "segundo X" ou sai. Teoria aparece sempre como teoria.

## Proteção de direitos (briefing 01, seção 5, mais as nossas regras)
- Nenhuma cena dos filmes ou da série corrida. Trailer oficial: só 3 a 5 s, sem o áudio original, reenquadrado e
  comentado em seguida. Na dúvida, não usar.
- Nada de deepfake nem de recriar o rosto dos atores. Personagens só de costas, em silhueta, por objetos ou pelas mãos.
- Nenhuma música de John Williams (nem variação do *Hedwig's Theme*). Trilha só royalty-free com licença guardada.
- Nada de escanear páginas do livro: só paráfrase e citação curta.
- Arte autoral: pintura a óleo digital, *dark academia*, gravuras, mapas em pergaminho e efeito Ken Burns.
- Afiliados (Amazon etc.) só depois do OK do dono.

## Custos (estimativa)
- **Voz:** um longo de 13 min tem ~12 mil caracteres por idioma, ~24 mil em PT + EN. Cada Short tem ~700.
- **Saldo ElevenLabs em 06/12:** 55.873 de 123.901 caracteres (plano Creator, compartilhado com as Partes 1 e 2).
  Renova em 25/12. Dá para ~2 longos bilíngues. O ritmo proposto pede ~110 mil caracteres por semana:
  **precisa de decisão do dono** (plano maior, menos longos ou EN depois).
- **Imagens:** ~80 a 100 artes por longo (troca a cada 6 a 10 s). A ferramenta e o custo ainda vão para o dono decidir.

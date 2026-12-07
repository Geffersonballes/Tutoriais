# Hashtags — regra para TODOS os posts (TikTok, YouTube Shorts, Facebook, Instagram)

> Atualizado em 30/11 pelo `melhoria-continua` (relatório `melhorias/relatorios/2026-11-30_relatorio.md`).
> Motivo: desde 25/11 15:30, 12 de 15 vídeos no TikTok ficaram com 0–9 views; as legendas abriam com 6–8
> hashtags genéricas. O TikTok diz que hashtag pesa pouco na recomendação, mas a busca usa o texto, e
> #shorts/#reels na legenda denunciam repost entre redes. A regra antiga (6 de alcance) fica no histórico do git.

Monte a legenda assim:
1. **1ª linha = frase de busca** com a palavra-chave do tema, do jeito que a pessoa digita
   ("Como o anti-cheat pega trapaceiro no CS2"). A mesma palavra-chave aparece na fala e no texto da tela.
2. **4 a 6 hashtags no fim, nesta ordem:**
   - **Nicho da série (2 — obrigatórias, a trava `ferramentas/conferir_post.py` usa para saber a série):**
     - Guerra (Peça por Peça): #geopolitica #guerra
     - Games (Fase por Fase): #games #gamer
   - **Do tema do vídeo (2 a 3, as mais buscadas do assunto):** ex.: #gta6 #rockstar · #cs2 #esports ·
     #ucrania #russia · #petroleo #ira
   - **#pecaporpeca** (marca do canal).

**Não usar mais:** #fyp #foryou #paravoce #viral #tiktokbrasil #shorts #reels #aprendanotiktok
(genéricas não distribuem; #shorts/#reels na legenda marcam repost). No **YouTube**, o #shorts continua
só no **título** (`youtubeData.title`), não na legenda.

Regras: nada de hashtag que não tenha a ver com o vídeo (o TikTok pune "hashtag-isca"); sem repetir.
Revise 1× por semana com o `tendencias-plataformas` e troque as do tema pelas que estiverem subindo.

Como medir (próximo melhoria-continua): views do TikTok de 01/12 a 06/12 contra a mediana 3 de 25–27/11 e
a origem do tráfego "Pesquisa" no TikTok Studio. Atenção: o teste do TikTok 2/dia roda na mesma semana,
então o efeito das hashtags não dá para separar do efeito do volume.

Resultado da medição (melhoria-continua, 07/12): **não deu para medir.** O Windsor continua sem TikTok, YouTube,
Instagram e a página Peça por Peça do Facebook, e o agente não tem a análise do Metricool. A regra fica como está até
haver números (backlog #12/#14/#15). Conferido no Metricool: todos os posts de games de 01/12 a 06/12 já saíram no
formato novo (frase de busca + #games #gamer + tema + #pecaporpeca). Cortes de lives: mesma regra; número do episódio
no título sem "#" ("Cortes 02", não "Cortes #02").


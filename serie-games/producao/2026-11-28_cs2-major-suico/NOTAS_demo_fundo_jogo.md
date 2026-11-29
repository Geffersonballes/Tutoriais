# Demo: fundo 100 % do jogo (CS2) — 29/11

**Situação:** só demonstração. Nada foi publicado nem agendado. O `final.mp4` não mudou e a regra/skill
continuam como estão.

Pedido do dono: "se for de CS, usa imagens da própria Valve, só que para o CS2 mesmo... se for falar de GTA 6,
usa a imagem de GTA 6". O vídeo mantém o áudio, a narração e as legendas do `final.mp4`. Só o fundo mudou: em
vez da animação 3D, entram trechos oficiais do CS2 do começo ao fim.

## O que foi gerado (nesta pasta)
- `demo_fundo_jogo.mp4`: 1080x1920, 30 fps, 71,8 s, com a faixa de áudio copiada do `final.mp4`. Fica fora do git.
- `folha_contato_fundo_jogo.jpg`: 12 quadros espalhados pelo vídeo.
- `fundo_jogo.json`: o plano de cortes (30 trechos, com a fonte de cada um e o que a narração diz naquele ponto).
- `broll/jogo/`: os 4 trailers brutos, os prints e o `fundo.mp4` montado. Fica fora do git.

## De onde vêm as imagens
Tudo saiu da página oficial do CS2 na Steam (appid 730, editora Valve), pela API
`store.steampowered.com/api/appdetails?appids=730`:
- **Trailers:** Launch Trailer, Moving Beyond Tick Rate, Leveling Up e Responsive Smokes. Baixei os vídeos de
  1080p pelo DASH oficial (akamai), só a imagem.
- **Prints oficiais** (1920x1080), com Ken Burns: 00, 01, 02, 04, 06, 09 e 17.
- **Não usei:**
  - o YouTube;
  - os trechos dos trailers que mostram o CS:GO ou o 1.6: Launch 0–8 s (monitor antigo) e Leveling Up 2–12 s
    (comparação com os mapas antigos);
  - as transmissões de campeonato com marca de time ou patrocinador: Tick Rate 3–7 s (PGL) e Launch 10–12 s
    (ESEA/NAVI);
  - os rostos de jogadores profissionais e de torcedores de perto: Launch 9, 13 e 16 s.
  - **Exceção:** a torcida de longe (Launch 14–16 s) entrou no "No Major de CS2". É imagem de arena que está dentro
    do trailer oficial do CS2.
- **Crédito na tela:** "Imagens: Valve (CS2)" o vídeo inteiro (em 86,5 % da altura).

**Tratamento do fundo:**
- zoom de 1,12 nos trailers, para cortar o placar e a barra de vida do HUD (senão batem no selo de IA);
- brilho −0,07 e desfoque leve (sigma 1,0), para a legenda ler bem;
- cortes secos a cada 1,0 a 3,4 s, sem repetir o mesmo trecho seguido.

## O Pixel
O quadro 3D virou um **cartão menor** (330 px de largura, borda branca arredondada) no lado esquerdo, entre as
pílulas e a legenda. Foi escolhido o lado esquerdo porque o lado direito fica embaixo dos botões do TikTok.
- O cartão mostra o Pixel e o quadro do esquema (MD1/MD3, Buchholz, chave do mata-mata).
- Ele aparece de 1,3 s (fim da capa) até o fim da narração. Sai na capa, para o gancho ficar só com a imagem do
  jogo, e no pedido de like, que tem uma faixa escura no meio.
- Legendas, pílulas, rótulos, fontes, selo de IA, marca e anti-borda continuam por cima de tudo.

## Como refazer
```bash
P=serie-games/producao/2026-11-28_cs2-major-suico
python3 tiktok-geopolitica/motor/montar_fundo_jogo.py $P                          # monta broll/jogo/fundo.mp4
FUNDO_JOGO=fundo_jogo.json COMPOR_SAIDA=demo_fundo_jogo_tmp.mp4 \
  python3 tiktok-geopolitica/motor/compor.py $P $P/grafismos.json                 # compõe
ffmpeg -i $P/demo_fundo_jogo_tmp.mp4 -i $P/final.mp4 -map 0:v -map 1:a -c copy $P/demo_fundo_jogo.mp4  # áudio idêntico ao final
```
Sem `FUNDO_JOGO`, o `compor.py` gera exatamente o que gerava antes. Com `FUNDO_JOGO`, o `broll.json` é ignorado.

## O que seria preciso mudar se o dono aprovar (ainda NÃO mudado)
1. **Regra (decisoes_do_dono + processos.md):**
   - Hoje: trecho oficial ≤ 3 s cada e ≤ 8 s somados.
   - Proposta: um "modo fundo do jogo" com fundo oficial o vídeo inteiro, em cortes de 1 a 4 s, com só imagem
     (nunca o áudio original), crédito fixo na tela e na legenda, e só material oficial do jogo do tema.
   - Registrar pelo `gestor-de-processos`.
2. **Risco maior:** são cerca de 70 s de material da Valve, e não 8 s.
   - A chance de Content ID / aviso de direitos sobe bastante.
   - Monetização no YouTube fica improvável (a receita pode ir para a editora).
   - Sugestão: testar em 1 ou 2 vídeos, anotar no `melhorias/backlog.md` qualquer reivindicação e manter o modo
     antigo (Pixel no fundo + inserts curtos) como padrão até ver o resultado.
3. **Skill games-fase-por-fase**, seção B-ROLL REAL E TRECHOS DO JOGO:
   - incluir o passo `fundo_jogo.json` + `montar_fundo_jogo.py` + `FUNDO_JOGO=` no compor;
   - lista de "não usar": CS:GO/1.6 dentro do trailer, transmissões com marca de time ou patrocinador, rostos de
     jogadores e torcedores de perto, telas de logotipo/"coming soon".
4. **`buscar_broll.py`:**
   - hoje ele recusa mais de 8 s oficiais;
   - criar uma opção (por exemplo `"modo": "fundo_jogo"`) que baixe os trailers inteiros e os prints e faça uma
     folha por segundo para escolher os trechos;
   - hoje isso foi feito à mão (a API da Steam já é a mesma).
5. **Produção:**
   - o render 3D pode ser mais leve, porque o Pixel aparece pequeno (amostras/resolução menores);
   - ou o cartão pode passar a ser uma cena própria do Pixel, com fundo liso;
   - escolher os cortes leva uns 15 minutos por vídeo (ver as folhas por segundo e casar com a narração).
6. **Revisor de conformidade:** passa a checar se há outro jogo, marca de terceiros e rostos no fundo, e se o
   crédito está na tela.

## E para o GTA 6 (não está na Steam)
- **Fontes só oficiais:**
  - o site da Rockstar (rockstargames.com/VI), que tem os trailers oficiais, as capturas e os wallpapers da página
    do jogo;
  - o Rockstar Newswire (posts com capturas em alta);
  - o press kit, se a Rockstar liberar.
- **YouTube não:** os termos proíbem baixar, e o IP de nuvem costuma ser bloqueado.
- **Como fazer:**
  - Se o site oferecer o arquivo de vídeo do trailer direto (mp4 ou HLS da própria Rockstar), baixar só a imagem
    e usar a mesma montagem: `"fonte": {"arquivo": "broll/jogo/gta6_trailer1.mp4"}` no `fundo_jogo.json`.
  - Se o trailer só existir embutido do YouTube, usar só as capturas oficiais em alta (Ken Burns, cortes de
    2 a 3 s), ou o dono baixa o trailer pelo site/app oficial no PC e coloca em `broll/jogo/` (o
    `montar_fundo_jogo.py` aceita qualquer arquivo local).
- **Crédito na tela:** "Imagens: Rockstar Games (GTA VI)". Usar só GTA VI, nunca o GTA V nem vídeos de leak.
- **Risco:** a Rockstar/Take-Two é mais agressiva com direitos do que a Valve. Testar com prints antes de usar
  trecho de trailer.

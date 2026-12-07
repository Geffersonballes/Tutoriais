# Fila de render no PC do dono (GTX 1660 Super)

O PC do dono renderiza **todos os quadros (30 FPS reais) em 1080x1920** com a GPU. As sessões da nuvem só preparam e agendam.

## Sessões da nuvem (games / guerra)
1. Prepare a pasta normalmente (roteiro, narração, palavras, legendas, grafismos, cena `.py`, `curtir.mp3` se for games) e **commite tudo** (menos frames/ e mp4).
2. Crie `render_fila/pendente/<data>_<tema>.json`: `{"pasta": "...", "cena": "tiktok-geopolitica/motor/cena_x.py", "env": {"REALISTA": "1"}, "sessao": "games", "criado": "<agora em UTC, ex. 2026-11-29T13:40:00Z>"}`, commit + push. **Todos os horários dos .json são UTC com "Z".**
3. **Enquanto espera, rode o vigia a cada ~5 min** (só leitura; ele faz o `git fetch`):
   `python3 ferramentas/vigiar_render.py <id> --post <AAAA-MM-DDTHH:MM do post, horário de Cuiabá>`
   - exit 0 → `ESPERANDO`, `OK` (progresso e previsão) ou `PRONTO`. `PRONTO` com `status: ok` → use a `url` (Picsart) no Metricool.
   - **exit 2 → `ALERTA`** (passo 4).
4. **ALERTA — avisar o dono e continuar esperando o PC** (só PC, sem nuvem, dono 29/11). O vigia dá ALERTA quando:
   - o pedido não foi pego em **20 min** (continua em `pendente/`);
   - está em `em_andamento/` há mais de **6 h**;
   - **sem batimento há mais de 30 min** (o worker grava `batimento` a cada ~10 min; parado = PC suspenso ou Blender travado);
   - falta pouco tempo para o horário do post;
   - voltou com `status: erro`.
   O que fazer: mande o aviso que o vigia imprime (PushNotification, se houver, + uma linha na conversa: vídeo, motivo,
   o que conferir no PC), repita a cada 30 min enquanto durar e **continue esperando**. Se o post não der tempo, adie-o
   no Metricool para assim que o vídeo ficar pronto (+15 min) e diga o novo horário. **Não renderize na nuvem** (a trava
   `ferramentas/bloquear_render_nuvem.py` barra o `blender … range` completo de games/guerra).
   (Revogado em 29/11: o "plano B" de 28/11 — apagar o pedido, gravar `pronto/<id>.json` com `status: "plano_b"` e
   renderizar na nuvem com PASSO=2. O worker ainda entende esse status, só por compatibilidade.)
5. QC: baixe a URL e faça a folha de contato como sempre antes de agendar.

## No PC (uma vez)
```
cd C:\Render
git clone -b claude/nifty-noether-jtt32a https://github.com/Geffersonballes/Tutoriais.git
cd Tutoriais
python -m pip install pillow numpy scipy edge-tts
winget install Gyan.FFmpeg
python render_fila\worker.py
```
Deixe o terminal aberto. Blender 4.2 LTS (pela Steam: Propriedades → Betas → escolher "4.2 LTS"; ou pelo blender.org). O worker acha sozinho o caminho padrão e o da Steam; senão defina `BLENDER`.

## PC novo ou formatado (lição de 01/12)
1. Instale o Python 3.12 (marque "Add to PATH"), o Git e o Blender 4.2 LTS (`C:\Program Files\Blender Foundation\Blender 4.2\`).
2. `python -m pip install pillow numpy scipy edge-tts` e `winget install Gyan.FFmpeg`.
3. **Obrigatório:** `git config --global user.name "PC Render"` e `git config --global user.email "render@pc.local"`. Sem isso o worker não consegue registrar "pegou" e entra em laço de "a nuvem assumiu".
4. `git push` uma vez, para fazer o login do GitHub.
5. Rode `render_fila\instalar_automatico.bat` **como administrador**: sem isso, a tarefa "abrir render" ao entrar no Windows não é criada.
6. Confira com `schtasks /query /tn "PecaPorPeca - vigia do render"` e `schtasks /query /tn "PecaPorPeca - abrir render"`.
O nome do PC desde 01/12 é **BALLESTECH**.

## Ligar sozinho quando o PC liga (Windows)
`render_fila\iniciar_render.bat` atualiza o repositório, liga o worker e o religa se ele parar (inclusive quando o worker.py é atualizado no git — ele sai sozinho e volta com a versão nova).
Para abrir no login: Win+R → `shell:startup` → crie um atalho para `C:\Render\Tutoriais\render_fila\iniciar_render.bat` nessa pasta.
Para o Claude Code (Remote Control) abrir junto: crie também um atalho para `C:\Render\Tutoriais\render_fila\iniciar_claude.bat` em `shell:startup`.

## Aviso obrigatório ao dono
No ALERTA do vigia, avise o dono na hora: PushNotification (se disponível) + uma linha na conversa — vídeo, motivo e o
que conferir no PC — repetindo a cada 30 min enquanto durar. O `vigiar_render.py` imprime esse texto pronto. (Regra
também no CLAUDE.md.) (Revogado em 29/11: o aviso de troca PC → nuvem, porque não há mais troca.)

## SÓ PC — sem nuvem (decisão do dono, 29/11)
**Não existe plano B na nuvem.** Quando o vigia der exit 2 (**ALERTA**), a sessão avisa o dono (PushNotification + linha na conversa, com o texto que o vigia imprime) e **continua esperando** o PC. Repete o aviso a cada 30 min enquanto o alerta continuar. Se o post não der tempo, adie-o no Metricool para assim que o vídeo ficar pronto (+15 min) e diga o novo horário ao dono.

## Automático no PC (29/11, sessão games)
Rode **uma vez** `render_fila\instalar_automatico.bat` (duplo clique, sem administrador). Ele:
1. tira a suspensão e a hibernação com o PC na tomada (a tela ainda apaga em 15 min);
2. cria a tarefa agendada "PecaPorPeca - abrir render", que abre o renderizador 1 min depois de entrar no Windows;
3. cria a tarefa "PecaPorPeca - vigia do render", que a cada 10 min roda `render_fila\vigia_pc.ps1`: se o `iniciar_render.bat`/`worker.py` não estiver rodando, abre de novo (registro em `render_fila\vigia_pc.log`, fora do git).
Com isso o atalho em `shell:startup` deixa de ser necessário. Para desfazer: `render_fila\desinstalar_automatico.bat`.
Limites: só funciona com o Windows logado (depois de reiniciar por atualização, é preciso entrar na conta, ou ligar o login automático); não destrava um Blender congelado (o worker continua vivo) — para isso o vigia da nuvem continua dando ALERTA por falta de batimento.

## Arquivo local travando a atualização: o worker resolve sozinho (04/12)
Se o `git merge` for barrado por arquivo do PC ("untracked working tree files would be overwritten" ou "local changes… would be overwritten"), o worker MOVE esse arquivo para `C:\Render\backup_conflitos\<data>\` (nunca apaga; se for arquivo do git só alterado no PC, guarda a cópia e volta a versão do git) e tenta de novo. Conflito de verdade continua desfazendo o merge.

## Blender congelado: o worker reinicia sozinho (29/11)
Se não sair quadro novo em 20 min (`TRAVADO_S`), o worker mata o Blender e recomeça do próximo quadro, até 3 tentativas. Só depois disso o pedido volta com erro (e o vigia dá ALERTA). PC suspenso continua sendo ALERTA (o worker não roda com o PC dormindo).

## PRÉVIA NA NUVEM, FINAL NO PC (dono, 29/11)
Teste/prévia para o dono aprovar pode ser renderizado na nuvem em qualidade baixa (`preview` ou PCT=50 ou menos; PASSO=2 sozinho não conta como prévia). O vídeo final aprovado vai para a fila do PC.

## Parte 1: Negócio e Automação Peça por Peça (P1, dono 29/11)
- Pedido: `python3 ferramentas/pedir_render_pc.py <pasta>` (por exemplo `automacao-ia/producao/01-whatsapp-22h`). Ele confere
  os portões do dono no `status.md` (`ferramentas/conferir_portoes.py`), pergunta à cena o total de quadros
  (`cena.py -- quadros`) e grava `pendente/<data>_<pasta>.json` com `"tipo": "parte1"` e `QUALIDADE=pc`. Depois é só
  commit e push.
- No PC, o worker roda `blender -b -P cena.py -- render 1 N` dentro da pasta (a cena pula os quadros prontos), depois
  `python compor.py` e `python compor.py capa`. Ele sobe o `final.mp4` no Picsart e devolve `pronto/<id>.json` com a url
  e o `capa.jpg`.
- Prévia continua na nuvem (540x960, passo 2). Vale a regra "final só no PC": sem plano B na nuvem; se der alerta,
  avisar o dono.

## Vídeo LONGO do YouTube no PC (tipo "longo", dono 02/12)
O dono pediu que os longos 16:9 também saiam do renderizador do PC. Eles não usam Blender, só ffmpeg.
- Na nuvem: crie a pasta `produto/youtube/longos/<nome>/` com `longo.json` (formato no topo de `ferramentas/montar_longo.py`: peças com a URL do Short no Metricool, corte `fim` sem o "deixa o like", títulos, `abertura_ids`), `intro.mp3` e `outro.mp3` (voz do dono, ElevenLabs). Faça commit.
- Pedido: `render_fila/pendente/<data>_longo-<nome>.json` = `{"tipo": "longo", "pasta": "produto/youtube/longos/<nome>", "sessao": "youtube", "criado": "<UTC>Z"}`. Depois commit + push.
- No PC, o worker roda `python ferramentas/montar_longo.py <pasta>` (baixa os Shorts, monta final.mp4 com anti-borda e −14 LUFS, folha.jpg e capitulos.txt), sobe no Picsart e devolve `pronto/<id>.json` com a `url` e os `capitulos`. Leva cerca de 10 min.
- Vigie com `python3 ferramentas/vigiar_render.py <id> --post <horário>`, como os outros. Prévia na nuvem só com `PREVIA=1` (960x540, 8 s por peça).

## Vigia da live do Gaules no PC (dono, 05/12)
O computador da nuvem desliga quando a conversa fica parada, e o vigia caía junto. Agora ele roda no PC.
- **Instalar (uma vez):** duplo clique em `render_fila\instalar_vigia_live.bat` (a partir do clone `C:\Render\Tutoriais`, depois de um `git pull`). Ele instala o streamlink, faz um clone próprio em `C:\Render\vigia_live\Tutoriais` (para não brigar com o renderizador no git) e cria 2 tarefas: abrir o vigia ao entrar no Windows e conferir a cada 10 min.
- **O que roda:** `iniciar_vigia_live.bat` executa `ferramentas/live_cortes/gaules_live.py gaules C:\Render\live_gaules --enviar <clone>`. Ele grava a live, corta quando o chat dispara de risada e descarta sozinho a partida da PGL. Cada corte bom sobe no Picsart e vira `render_fila/cortes_live/gaules_<hora>.json` (commit e push). Registro em `C:\Render\live_gaules.log`.
- **Nuvem:** o lote (11:13, 17:13 e 20:13 de Cuiabá) roda `ferramentas/live_cortes/lote.sh`, que faz o `git fetch`, baixa os cortes do PC (`baixar_cortes_pc.py`) e revisa tudo de uma vez.
- **Desfazer:** `render_fila\desinstalar_vigia_live.bat`.

## Esteira: o pós-processamento roda junto com o próximo render (G10, dono 07/12)
Antes, cada pedido gastava ~10 min fora do Blender (compor/montagem com ffmpeg, Picsart, git) com a GPU parada, cerca de 3 h 30 por lote de 21. Agora:
- Assim que o Blender termina o pedido N, o worker passa o resto dele (conferir se a nuvem assumiu, compor e capa, envio ao Picsart, `pronto/` + commit e push) para uma thread e já põe o pedido N+1 no Blender.
- Continua **1 Blender por vez** e no máximo **1 pós-processamento** em paralelo. O pós do N termina antes de o do N+1 começar, então `pronto/` sai na mesma ordem da fila.
- Todo comando git passa por uma trava (`GIT_LOCK`): nunca dois git ao mesmo tempo.
- Falha no pós-processamento: o pedido vai para `pronto/<id>.json` com `status: "erro"`, como antes, e a fila segue. Os arquivos da pasta ficam onde estão.
- Enquanto o N está no pós, ele continua em `em_andamento/` (o batimento dele para, como antes durante o compor). Os JSON, as pastas e o batimento que o `vigiar_render.py` lê não mudaram. Vale também para a Parte 1 e para o tipo "longo" (no longo, só o envio ao Picsart vai para a thread).
- **Ctrl+C:** o Blender para na hora, e o worker espera o pós-processamento em andamento terminar antes de sair (aparece "aguardando o pós-processamento de … terminar"). Um segundo Ctrl+C não o interrompe. O pedido cujo Blender foi parado fica em `em_andamento/` e é retomado quando o worker voltar, como antes.
- **Dono:** feche a janela "Renderizador Peca por Peca" e abra de novo o `render_fila\iniciar_render.bat` (ou reinicie o PC) para o worker pegar a versão nova. Faça isso com a fila vazia, fora do lote de sábado. (O worker também se reinicia sozinho quando o `worker.py` muda e a fila está vazia, mas feche e reabra para garantir.)

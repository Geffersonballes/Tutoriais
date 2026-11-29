# Fila de render no PC do dono (GTX 1660 Super)

O PC do dono renderiza **todos os quadros (30 FPS reais) em 1080x1920** com a GPU. As sessões da nuvem só preparam e agendam.

## Sessões da nuvem (games / guerra)
1. Prepare a pasta normalmente (roteiro, narração, palavras, legendas, grafismos, cena `.py`, `curtir.mp3` se for games) e **commite tudo** (menos frames/ e mp4).
2. Crie `render_fila/pendente/<data>_<tema>.json`: `{"pasta": "...", "cena": "tiktok-geopolitica/motor/cena_x.py", "env": {"REALISTA": "1"}, "sessao": "games", "criado": "<agora>"}`, commit + push.
3. Espere `render_fila/pronto/<id>.json` (git fetch a cada ~5 min). `status: ok` → use a `url` (Picsart) no Metricool. `status: erro` → renderize na nuvem como antes (PASSO=2).
4. **Plano B:** se ninguém pegar o pedido em 20 min (ele continua em `pendente/`), apague o pedido e renderize na nuvem como antes. Se ficar em `em_andamento/` por mais de 6 h, idem — ou antes, se faltar menos de 4 h para o horário do post (tempo para o plano B na nuvem). Limite subiu de 3 h para 6 h por decisão do dono em 29/11: o PC renderiza o dobro de quadros da nuvem.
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

## Ligar sozinho quando o PC liga (Windows)
`render_fila\iniciar_render.bat` atualiza o repositório, liga o worker e o religa se ele parar (inclusive quando o worker.py é atualizado no git — ele sai sozinho e volta com a versão nova).
Para abrir no login: Win+R → `shell:startup` → crie um atalho para `C:\Render\Tutoriais\render_fila\iniciar_render.bat` nessa pasta.
Para o Claude Code (Remote Control) abrir junto: crie também um atalho para `C:\Render\Tutoriais\render_fila\iniciar_claude.bat` em `shell:startup`.

## Aviso obrigatório ao dono
Ao cair no plano B (PC → nuvem) ou ao voltar para o PC depois de um plano B, avise o dono na hora: PushNotification (se disponível) + uma linha na conversa — vídeo, de onde para onde, motivo, horário previsto. (Regra também no CLAUDE.md.)

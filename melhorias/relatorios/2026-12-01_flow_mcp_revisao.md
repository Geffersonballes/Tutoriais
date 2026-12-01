# Revisão do flow-mcp (Google Flow pelo Claude) — 01/12/2026

Repositório: github.com/GTAI-1/flow-mcp, commit `770e001` (21/11/2026), ~11 mil linhas (TypeScript).
Origem: vídeo do ThreatMind "Claude + Google Flow = Filmes LONGOS com a Mesma Personagem".
Decisão do dono (01/12): começar por **games**, filmes de **3 a 4 min por semana** no canal.

## Veredito: parece legítimo, sem sinal de roubo de dados. Pode instalar no PC com os cuidados abaixo.

### O que o código faz
- Roda **só no PC** (Mac/Windows; Windows "suportado, mas nunca testado num PC real").
- Abre um **Chrome separado** (perfil próprio em `~/.flow-mcp/chrome-profile`) onde o dono faz login no Google à mão.
  O programa nunca digita a senha; usa a sessão desse Chrome e clica nos botões do Flow.
- Gera personagem, imagens (grátis), clipes (gastam créditos), baixa, narra e junta com ffmpeg.

### Para onde ele se conecta (conferido no código)
| Destino | Para quê |
|---|---|
| flow.google.com | o próprio Flow |
| generativelanguage.googleapis.com | só se usar a voz do Google (chave do AI Studio, opcional) |
| huggingface.co | baixa uma vez os modelos de voz (Kokoro, 326 MB) e de legenda (whisper) |
| fonts.googleapis.com | fontes do painel |
| 127.0.0.1 | painel local (porta 8787, com token e trava de Host) e controle do Chrome (porta 9333) |

Nenhum envio para servidor do autor, nenhuma telemetria, nenhum `eval` de coisa vinda de fora
(os `eval` em `flow.ts` rodam um trecho fixo dentro da página do Flow). Comandos externos só com `execFile`
(ffmpeg, whisper, tar/unzip, lixeira). Nada apaga de vez: manda para a Lixeira.
O painel só serve arquivos das pastas de saída dele.

### Riscos e cuidados
1. **Porta 9333 do Chrome sem senha (só local):** enquanto a janela do Flow estiver aberta, qualquer programa no PC
   poderia controlar esse Chrome logado. → **Fechar a janela do Flow quando não estiver gerando.**
2. **Conta Google:** automatizar a tela do Flow pode ir contra os termos do Google (o código usa "pausas humanas").
   → **Usar uma conta Google separada**, não a principal (Gmail, YouTube, Drive do canal).
3. **Créditos:** a ferramenta confere o preço do Flow antes de cada clipe e respeita um teto (`max_credits`).
   `flow_edit` e "continuar do último quadro" não mostram preço antes: só com ok.
   Conta grátis = 50 créditos/dia. Plano pago só com aprovação do dono.
4. **Idioma:** o Flow precisa aparecer em inglês (ele força `hl=en`). As vozes grátis (Kokoro) são **só em inglês**:
   a narração PT-BR continua sendo a nossa (edge-tts, como hoje).
5. **PC ligado e com tela acordada** durante a geração (igual ao render).
6. Não puxar para este repositório: instalar fora do OneDrive (`C:\Users\<você>\flow-mcp`).
7. O "Master Prompt" do vídeo está num Google Drive, fora do repositório: ler antes de usar.

### Conta de créditos (pelas descrições da própria ferramenta)
| Modelo | 10 s em 720p | Clipes/dia (grátis) | 3–4 min (18–24 clipes) |
|---|---|---|---|
| Veo 3.1 Lite | ~10 créditos | 5 | 4 a 5 dias |
| Omni 1.2 Flash | ~30 créditos (360p: ~10) | 1 (360p: 5) | inviável em 720p |
| Imagens | 0 | à vontade | — |

→ Com **Veo 3.1 Lite** na conta grátis, 1 filme de 3–4 min por semana fecha (gera de seg a sex, monta no fim de semana).

## Próximos passos (piloto de games)
1. Dono instala no PC (Node 22+, Chrome, ffmpeg) com conta Google separada e faz `npm run login`.
2. Piloto de 30 s (3 clipes, 1 dia de créditos): personagem **original** num tema de games (nada de personagem,
   marca ou arte de jogo existente).
3. Se aprovar: rotina semanal do longa no fluxo de sempre (fatos, conformidade, rótulo de IA, narração PT-BR nossa,
   aprovação do dono antes de publicar). Aí o gestor-de-processos registra o processo.

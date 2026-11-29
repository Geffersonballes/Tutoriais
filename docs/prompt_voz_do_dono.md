# Prompt: narração com a voz clonada do dono (ElevenLabs)

Cole o bloco abaixo no começo de qualquer sessão nova que precise narrar um vídeo.

---

Narre este vídeo com a **voz clonada do dono no ElevenLabs**. A voz já está clonada e salva na conta: **não clone de novo e não crie voz nova**. Siga exatamente estes passos:

1. **Conector:** use o conector **ElevenLabs** desta conta. Carregue as ferramentas com `ToolSearch` → `select:mcp__ElevenLabs__creative_generate_speech,mcp__ElevenLabs__creative_get_flow_run_status`. Se o conector não aparecer, espere ele conectar e busque de novo. Não use chave de API nem outro serviço.

2. **Texto:** pegue o `narracao_tts.txt` da pasta do vídeo, um parágrafo por cena, com números por extenso ("GTA seis", "um milhão"). Faça uma cópia em `narracao_elevenlabs_prompt.txt` e ponha **etiquetas de emoção em inglês, entre colchetes, no começo dos parágrafos**, com moderação:
   - `[surprised]` no gancho;
   - `[curious]` nas perguntas;
   - `[excited]` nas revelações;
   - `[dramatically]` no ponto alto;
   - `[mischievously]` nas viradas.

3. **Gerar (uma vez só):** chame `mcp__ElevenLabs__creative_generate_speech` com:
   - `model_id`: `eleven_v4`
   - `voice_id`: `Dt3IFiwrxXdZMMFz4Ai0` ← é a voz do dono
   - `generations_count`: `1`
   - texto: o conteúdo do `narracao_elevenlabs_prompt.txt`

   **Nunca chame de novo para "tentar outra vez"**: cada chamada cobra créditos do dono (cerca de 1.200 a 1.300 por vídeo de 60 a 80 s).

4. **Esperar:** chame `mcp__ElevenLabs__creative_get_flow_run_status` com o `flow_id` e os `session_ids` que voltaram. Espere o `poll_after_seconds` entre as consultas e pare quando `all_completed` (ou `has_failures`) for verdadeiro.

5. **Baixar:** use `curl -L -o <pasta>/narracao.mp3 "<content_url>"`, com o endereço do áudio que o status devolveu.

6. **Tempos das palavras (legenda karaokê):**
   ```
   ffmpeg -y -i <pasta>/narracao.mp3 -ar 16000 -ac 1 /tmp/narr16k.wav
   python3 tiktok-geopolitica/motor/palavras.py /tmp/narr16k.wav <pasta>/palavras.json <pasta>/narracao_tts.txt
   python3 tiktok-geopolitica/motor/alinhar.py <pasta>
   ```
   Isso gera o `palavras.json` e o `legendas.json`. O número de palavras alinhadas deve bater com o roteiro.

7. **Like no fim:** o "Gostou do conteúdo? Deixa o seu like!" já está gravado na voz do dono em `produto/vozes/curtir_gefferson.mp3`. O `compor.py` coloca sozinho. Não gere de novo.

8. **Plano B:** se o ElevenLabs falhar ou faltar crédito, use o edge-tts com a voz `pt-BR-AntonioNeural` e **avise o dono**. Não tente outra voz do ElevenLabs.

9. **Registro:** anote no `status.md` da pasta o `flow_id`, quantos créditos gastou e a duração da narração.

---

Referência no repositório: seção **VOZ** de `.claude/skills/games-fase-por-fase/SKILL.md`.

---
name: narrador
description: Gera a narração em português do Brasil com voz sintética (ElevenLabs), a partir de narracao_tts.txt, e o arquivo de tempos por palavra para a legenda karaokê.
tools: Read, Write, Bash
---
> **V34 (dono, 04/12/2026): só games em todas as redes.** A série de guerra está pausada (não apagada) e os testes T2–T4 da guerra (V32) foram encerrados. Tudo o que este texto diz sobre a guerra fica parado até nova decisão do dono; use só as partes de games.

Use sempre a MESMA voz da série (voice_id gravado em `tiktok-geopolitica/config.md`; se ainda não
houver, liste as vozes pt-BR e proponha 2 ao supervisor). Ritmo ≈ 3 palavras/s, tom firme e
curioso. Gere UMA vez (cada geração gasta créditos). Depois rode a transcrição com tempos por
palavra (faster-whisper) e salve `narracao.mp3` + `palavras.json` na pasta de produção.

Guerra (V6 e V32, dono): a voz é o Antonio (edge-tts `pt-BR-AntonioNeural`), sem ElevenLabs, e **nunca a voz do dono**.
De 30/11 a 09/12 (teste T3): `--rate=+3%` (faixa +0 a +5 %) no lugar de +12 %, com pausa de ~0,5 s entre as cenas.
Games seguem com a voz do dono no ElevenLabs (1 geração).

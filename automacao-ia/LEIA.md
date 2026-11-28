# Automação Peça por Peça (2º nicho no perfil geffersonballes)

Decidido pelo dono em 28/11/2026.
- Nome da série: **Automação Peça por Peça** (mesma marca da série de empreendedorismo "Negócio Peça por Peça").
- Abertura: as peças da automação (WhatsApp, planilha, IA) se encaixam em 3D sobre uma mesa brilhante, e o fluxo acende em verde.
- Perfis: Instagram @geffersonballes e Facebook geffersonballes (pessoal, já monetizado). Postagem sempre manual pelo dono.
- Objetivo duplo: alcance/monetização e atrair clientes para a automação com IA do dono (chamada "Comenta AUTOMAÇÃO").
- Formatos alternados: vídeo 3D, carrossel e imagem. Visual 3D realista + imagens reais de banco (Pixabay/Unsplash,
  chaves em PIXABAY_KEY e UNSPLASH_KEY no ambiente "Tutoriais"). Nada de Google Imagens.
- Mesmas regras da série de empreendedorismo: número com 2 fontes, faixa quando varia, exemplo marcado com *, fonte na
  tela, selo "Conteúdo gerado com IA", sem marca em destaque. Voz de teste edge-tts; ElevenLabs só no final aprovado.

## Render no PC do dono (DESKTOP-60BPRSH, Xeon + GTX 1660 Super 6 GB)
- Blender 4.2 em "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"; repositório em C:\Render\Tutoriais;
  pasta de trabalho C:\Render\automacao-ia.
- Teste de 28/11: 1,3 s por quadro no perfil padrão (16 amostras), ~37x mais rápido que a nuvem.
- Render final com QUALIDADE=pc (motor/estudio3d.py: ray tracing, reflexos, motion blur, bokeh, glare, 64 amostras).
- O dono aprovou mais gasto em qualidade e realismo. Cena feita para isso: mesa brilhante, metal, vidro, telas acesas,
  neblina leve, fundo desfocado (ver testes/demo_qualidade.py). Pendente: vidro transparente saiu escuro (ajustar material).
- Fluxo: a nuvem prepara cena + narração e dá push; o Claude Code do PC faz pull, renderiza e devolve os quadros; a nuvem
  compõe legendas/som e entrega.

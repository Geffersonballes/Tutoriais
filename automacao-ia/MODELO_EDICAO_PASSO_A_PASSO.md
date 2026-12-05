# Modelo de edição "Passo a passo de tela" (Automação Peça por Peça)

Decisão do dono (30/11): "use esse vídeo como exemplo para fazermos também, para automatização, principalmente automatizar serviços. Quero utilizar esse mesmo modelo de edição."

Referência: um Reel de terceiros (90 s, tutorial de configurar um editor automático). Guardamos só a folha de contato para estudo: `referencias/modelo_passo_a_passo_folha.jpg` e `referencias/modelo_passo_a_passo_detalhe.jpg`. **Copiamos a linguagem de edição, nunca o conteúdo, a marca, o @ ou as telas dele.**

## Estrutura (o que faz o vídeo prender)

| Tempo | Bloco | O que acontece |
|---|---|---|
| 0–8 s | Gancho de 3 frases | Tendência ("todo mundo está…"), segredo escondido ("a maioria esconde…"), promessa com tempo ("me dê 60 segundos"). Fundo com miniaturas do resultado final. |
| 8–75 s | Passos numerados (5 a 6) | Um cartão por passo. Cada passo é uma ação concreta de 1 frase, com o nome da ferramenta, pasta ou botão. |
| 75–80 s | Fluxo completo | Diagrama simples (3 caixas e setas) mostrando o ciclo, com contador "criados: 1, 2, 3…". |
| 80–90 s | CTA de palavra | "Comenta PALAVRA que eu te mando…", simulando o comentário sendo digitado. |

## Linguagem visual

- **Fundo:** preto, com um piso em grade de perspectiva (linhas finas) e bolinhas desfocadas (bokeh) se mexendo devagar.
- **Cartão central:** a tela ou ilustração do passo, com cantos arredondados, ocupando cerca de 55% da largura. Ele é de 2 tipos:
  - escuro, imitando uma janela de app;
  - claro, tipo papel com grade pontilhada e anotação manuscrita embaixo (ex.: "pra editar de verdade").
- **Selo do passo:** uma pílula no alto, "Passo 4/6 · instalar as ferramentas", com um círculo de contagem regressiva em segundos à esquerda (56, 37, 17…) que mostra quanto falta.
- **Animação dentro do cartão:**
  - itens aparecem um a um com contador (0/5 → 5/5);
  - pastas abrem e recebem subpastas (0/3 → 3/3);
  - barras de progresso;
  - cursor clicando;
  - linha pontilhada ligando a pasta ao app ("conectado").
- **Legenda:** 2 a 3 palavras por vez, abaixo do cartão. A palavra-chave fica em **itálico serifado**, com brilho ou desfoque ao entrar, e as demais em sans branca.
- **Marca:** ícone pequeno da rede com o @ do canal ao lado da legenda (no nosso caso, o @ do perfil do dono).
- **Câmera dinâmica (dono, 05/12):** zoom de ênfase no ponto que a fala explica; na gravação de tela, aproximar no campo, botão ou mensagem e voltar antes da troca; nos cartões, zoom curto na palavra-chave (regra 29).
- **Transição:** troca rápida de cartão, com leve zoom e fade. Sem cortes secos para preto.
- **Trilha:** batida eletrônica baixa, contínua, e um "clique" de interface a cada item que aparece.

## Como aplicamos (automatizar serviços)

- **Tema de cada vídeo:** automatizar um serviço de pequeno negócio, passo a passo. Exemplos:
  - responder o WhatsApp à noite;
  - agendar clientes do salão;
  - cobrar o Pix atrasado;
  - mandar orçamento automático;
  - pós-venda;
  - lembrete de consulta.
- **Passos:** sempre 5 ou 6, com nome real das ferramentas e sem destacar marca no visual. Isso segue a regra de "nenhuma marca destacada": o nome aparece no texto, sem logo grande.
- **Números:** seguem as regras de sempre (2 fontes, exemplo com *, fonte na tela, selo "Conteúdo gerado com IA").
- **CTA:** "Comenta AUTOMAÇÃO".
- **Produção:**
  - Os cartões são 2D, compostos em Python (PIL), como o `compor.py` atual.
  - Não precisa de Blender para os cartões, por isso o render é **leve e roda em minutos**. **Liberado pelo dono em 30/11 ("pode fazer"):** esses vídeos 2D são compostos na nuvem. A regra "render final só no PC" continua valendo para as cenas 3D do Blender.
  - O 3D entra só em um detalhe, se houver.
- **Duração:** de 60 a 90 s.

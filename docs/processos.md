# Registro de processos — Negócio Peça por Peça e Automação Peça por Peça

Mantido pelo agente `gestor-de-processos` (`.claude/agents/gestor-de-processos.md`). Toda mudança de processo também
entra em `docs/mural-de-mudancas.md` (trava: `ferramentas/conferir_mural.py`). Lições ficam em `docs/aprendizados.md`.

## Regras vigentes

| # | Regra | Desde | Origem | Onde está aplicada | Trava |
|---|---|---|---|---|---|
| 1 | O Claude pode ler e gravar em toda a pasta "Área de Trabalho" do OneDrive (conector Microsoft 365). Excluir arquivo só com confirmação do dono. | 27/11 | dono (CLAUDE.md) | CLAUDE.md | não (permissão do conector) |
| 2 | Superpowers só na fase do produto (lendo o pacote antes), nunca na produção diária. | 25/11 | dono | CLAUDE.md, melhorias/decisoes_do_dono.md | não |
| 3 | Todo número tem 2 fontes. Valor que varia vai como faixa. Exemplo vai marcado com *. A fonte aparece na tela. | 27/11 | dono | empreendedorismo/LEIA.md, automacao-ia/LEIA.md, compor.py (chip_fonte) | não. Proposta P4 |
| 4 | Selo "Conteúdo gerado com IA" sempre na tela, mais o rótulo de IA ligado no Reel. | 24/11 | dono | motor/visual.py, LEIA (configurações do Reel) | não |
| 5 | Imagens só com licença livre para uso comercial: Pixabay, Unsplash (com crédito) ou Agência Brasil. Google Imagens não. Nenhuma marca em destaque. | 27/11 | dono | empreendedorismo/LEIA.md, BANCOS_DE_MIDIA.md, agente pesquisador-de-imagens | não |
| 6 | Voz: testes e prévias com edge-tts (grátis). O ElevenLabs (voz do dono) só entra na versão final aprovada, com 1 geração. Avisar se o saldo estiver abaixo de 15 mil créditos. | 27/11 | dono | empreendedorismo/LEIA.md (VOZ) | não |
| 7 | Qualidade acima do tempo de render: 3D em 1080x1920 cheio, 3D na maior parte das cenas e 2D só por cima. | 27/11 | dono | empreendedorismo/LEIA.md, motor/estudio3d.py | não |
| 8 | O 1º quadro já mostra o gancho completo. Toda entrega leva capa.jpg. | 27/11 | dono | empreendedorismo/LEIA.md | não |
| 9 | Postar como Reel, sempre manual pelo dono, no perfil pessoal. Entrega no lote semanal: pasta da semana no OneDrive e .txt com links do Picsart, título e legenda. | 27/11 | dono | empreendedorismo/LEIA.md, COMO_AGENDAR.md, entregas/ | não |
| 10 | Configurações do Reel: rótulo de IA, Monetização, story, playlist "Negócio Peça por Peça", Turbinar desligado. Produto de afiliado só se tiver relação com o tema. Lembrete em toda entrega. | 28/11 | dono | empreendedorismo/LEIA.md | não |
| 11 | A série é desvinculada da sessão principal: não mandar resumo nem mensagem para outras sessões. | 27/11 | dono | PROXIMA_SESSAO.md, melhorias/decisoes_do_dono.md | não |
| 12 | Automação: CTA "Comenta AUTOMAÇÃO", formatos alternados (vídeo 3D, carrossel, imagem), render final no PC do dono com QUALIDADE=pc. | 28/11 | dono | automacao-ia/LEIA.md, motor/estudio3d.py | não |
| 13 | Ramo `claude/nifty-noether-jtt32a`, com fetch + merge antes de cada push. Sem PR e sem force-push. | 27/11 | dono | instrução da sessão | não |
| 14 | Nunca mostrar o valor de chave de API nem pedir para o dono colar chave no chat. | 27/11 | dono | instrução da sessão | não |
| 15 | Responder sempre em português. | 28/11 | dono | instrução da sessão | não |
| 16 | Nada que gaste dinheiro ou crédito sem aprovação do dono na conversa. Não apagar nada sem perguntar. | 29/11 | dono | CLAUDE.md, agente gestor-de-processos | não |
| 17 | Regra nova do dono vai para o agente gestor-de-processos, que registra, aplica, trava e escreve no mural. Toda mudança de processo ganha entrada no mural. | 29/11 | dono | CLAUDE.md | **sim**: `ferramentas/conferir_mural.py` |
| 18 | Quando um render trocar entre o PC e a nuvem (plano B ou volta), avisar o dono na hora: notificação no celular e uma linha na conversa, com vídeo, de onde para onde, motivo e novo horário. Vale para qualquer sessão. | 29/11 | dono (via outra sessão, CLAUDE.md) | CLAUDE.md, render_fila/LEIA.md | não |

## Fluxo atual (resumo)

Pauta (`pauteiro-empreendedorismo`) → roteiro com 2 fontes por número → **dono aprova o roteiro** → voz de teste edge-tts, palavras.py e alinhar.py (legendas.json) → tex.py e cena.py (3D) → prévia 540x960 com passo 2 na nuvem e compor.py previa → **dono aprova a prévia** → voz final no ElevenLabs (1 geração) e realinhar → render final 1080x1920 (PC com QUALIDADE=pc ou nuvem) → compor.py final, capa.jpg e QC → Picsart e .txt da semana no OneDrive → **dono posta** (Reel, playlist, configurações) → métricas pelo Windsor → retrospectiva do gestor-de-processos.

## Auditoria

| Data | Entrega | Desvio | Correção |
|---|---|---|---|
| 29/11 | Bastidores Balles Tech (02) | Voz, legendas e render completos (74,8 s) feitos antes de o dono aprovar a pauta e o roteiro. O vídeo foi reprovado e ~1 h de produção foi para o lixo. | Na automação 01 o roteiro já passou pelo dono antes da voz. Proposta P2 formaliza esse portão. |
| 29/11 | Açaí (01) | O 1º quadro mostrava "R$ 0,00" e o Facebook usou como miniatura. | Corrigido: regra 8 (27/11), aplicada no Pix e na automação 01. |
| 29/11 | Pix x maquininha | Não há `status.md` na pasta. As aprovações (roteiro, prévia, voz final) não ficaram registradas com data e motivo, só aparecem no git log. | Criado `status.md` retroativo a partir do git. Modelo de status para as próximas: proposta P3. |
| 29/11 | Automação 01 | Também não havia `status.md`. | Criado `automacao-ia/producao/01-whatsapp-22h/status.md`. |
| 29/11 | Pesquisa de imagens | O agente `pesquisador-de-imagens` e o BANCOS_DE_MIDIA usam `PIXABAY_API_KEY`/`UNSPLASH_ACCESS_KEY`, mas o ambiente "Tutoriais" tem `PIXABAY_KEY`/`UNSPLASH_KEY`. A busca falharia em silêncio. | Baixo risco, aplicado: o agente e os docs aceitam os dois nomes. |
| 29/11 | Pix (render) | Duas correções de compatibilidade com Blender 4.2 e Blender 5 no PC (nome do EEVEE, fcurves). Houve confusão com o Blender da Steam. | O motor já aceita as duas versões. O caminho do Blender 4.2 está no automacao-ia/LEIA.md. Lição em aprendizados. |
| 29/11 | Sessão | Respondi em inglês uma vez (28/11). | Regra 15 registrada. |

## Indicadores

Fonte: `git log` (horário do commit, fuso da nuvem). "Corrido" inclui a noite. O tempo de espera pelo dono não está
registrado: o `status.md` passa a guardá-lo (P3).

| Entrega | Início → fim | Ciclo | Commits | Voltas / rodadas | Custo | Resultado | Toques manuais do dono |
|---|---|---|---|---|---|---|---|
| 01 Açaí no iFood | 27/11 15:20 → 18:45 | 3 h 25 | 4 | 0 voltas no conteúdo; miniatura ruim depois de postar | sem registro de créditos | agendado para 30/11 19h; métricas: sem dados (Windsor: Facebook desconectado, Instagram não ligado) | aprovar, postar |
| 02 Bastidores Balles Tech | 27/11 17:54 → 19:00 (reprovado) | 1 h 06 | 4 | 2 correções de dado (fechamento, custo por cliente), depois reprovado | voz grátis; render na nuvem | **descartado (100 % retrabalho)** | passar dados, avaliar |
| Pix x maquininha | 27/11 19:20 → 28/11 21:06 | 25 h 46 corrido | 11 | 1 volta no gancho; 1 ajuste no ranking; 2 correções de Blender | ElevenLabs 1 geração; render na nuvem | postado pelo dono em 28/11; métricas: sem dados | aprovar roteiro, gancho e prévia; postar; configurar o Reel |
| Automação 01 WhatsApp 22h | 28/11 21:46 → em andamento | — | 4 | 2 rodadas da demo de qualidade (1ª sem diferença visível); roteiro aprovado de 1ª | voz grátis até agora; prévia na nuvem (~1 h para 765 quadros a 540p) | — | aprovar roteiro; vai colar o comando de render no PC |

Render (medido): nuvem ≈ 1 min por quadro (24 amostras, 1080p, 4 núcleos); PC ≈ 1,3 s por quadro (16 amostras), cerca de 37x mais rápido. O custo do perfil QUALIDADE=pc na GPU ainda não foi medido.

## Propostas

| # | Problema | Proposta | Ganho | Esforço | Status |
|---|---|---|---|---|---|
| P1 | O render final no PC depende de o dono colar comandos no Claude do PC e devolver os quadros: são 2 a 3 toques manuais por vídeo, mais espera. A nuvem leva ~1 min por quadro, contra 1,3 s no PC. A fila `render_fila/` (worker.py) já roda no PC para games e guerra, mas só entende o formato de cena deles. | Automatizar: o worker passa a aceitar um pedido "genérico", com cena, argumentos, variáveis (QUALIDADE=pc) e o compor.py da própria pasta. A nuvem só cria o .json em `render_fila/pendente/`, e o PC renderiza, compõe e devolve o link do Picsart sozinho. | Zero toques do dono no render. O final sai em ~1 h no PC em vez de ~30 h na nuvem. A prévia também pode ir para o PC (~10 min). | médio (mexe no worker.py compartilhado; testar com 1 pedido) | proposta |
| P2 | O bastidores foi produzido inteiro e reprovado (~1 h perdida). O gancho do Pix voltou depois da narração de teste. | Padronizar 2 portões com trava: (a) o dono aprova pauta e roteiro **antes** de voz e cena; (b) o dono aprova a prévia **antes** do ElevenLabs. `ferramentas/conferir_portoes.py` bloqueia render final e ElevenLabs se o `status.md` não tiver as aprovações com data. | Elimina produção descartada e protege os créditos. | baixo | proposta |
| P3 | Nenhuma entrega de produção tinha `status.md`. Tempo de espera pelo dono, decisões e motivos não estão registrados, então não dá para medir o gargalo. | Modelo `docs/modelo_status.md` (etapa, entrada, saída, pronto quando, data, decisão, motivo, custo). O gestor confere ao fim de cada etapa. | Indicadores reais (espera, custo) e auditoria automática. | baixo | proposta |
| P4 | A regra "2 fontes por número" é conferida só de olho. | Trava `ferramentas/conferir_fontes.py`: todo número do `narracao_tts.txt` precisa aparecer no `roteiro.md` com 2 fontes. | Evita postar número sem fonte num perfil monetizado. | médio | proposta |
| P5 | As métricas dos vídeos estão "sem dados": no Windsor, o Facebook está desconectado e o Instagram não está ligado. | O dono reconecta as duas contas (2 links já enviados). Depois, relatório semanal automático na revisão de segunda. | Decidir pauta e formato com número, não com palpite. | baixo (5 min do dono) | proposta |

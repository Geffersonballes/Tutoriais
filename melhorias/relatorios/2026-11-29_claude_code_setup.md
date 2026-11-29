# Recomendações de automação do Claude Code — Parte 2 (29/11)

Feito no papel do plugin oficial **claude-code-setup** (skill `claude-automation-recommender`), que analisa o projeto
e **só recomenda**. Nada foi instalado, criado ou alterado. O único arquivo novo é este relatório.

Escopo: Parte 2 (games, guerra, Metricool, Kwai, YouTube longo e render no PC). Ficaram de fora
`empreendedorismo/` e `automacao-ia/`.

Lido: `CLAUDE.md`, `.claude/settings.json`, as 28 instruções de `.claude/agents/`, as 2 skills, `docs/processos.md`
(Parte 2, V1 a V28 e G1 a G4), `docs/mural-de-mudancas.md`, `render_fila/` (LEIA, worker, .bat, vigia_pc),
`ferramentas/` (conferir_mural, vigiar_render), `tiktok-geopolitica/motor/README.md`, `kwai/LEIA.md` e as
configurações de usuário do Claude (`~/.claude/settings.json`).

## Perfil do projeto

- **Tipo:** automação de conteúdo em Python 3, com Blender 4.2 (bpy), ffmpeg, edge-tts e faster-whisper. Não há
  `pyproject`, linter nem testes automatizados. `motor/testes_visual/` tem só testes visuais manuais.
- **Integrações (já conectadas):** Metricool (marca 8356514), ElevenLabs (voz do dono, plano pago), Picsart,
  Microsoft 365 (OneDrive), Windsor.ai (Social Media) e GitHub.
- **Render:** fila no git (`render_fila/`) e worker no PC do dono, que se atualiza sozinho a partir do ramo.
- **O que já existe e não será duplicado:**
  - hooks globais do ambiente: `agentes-hook.js` em todos os eventos e `stop-hook-git-check.sh`, que avisa de mudança
    sem commit;
  - agentes `gestor-de-processos`, `melhoria-continua` e `especialista-tiktok`, mais 25 agentes de produção;
  - o vigia do render (`ferramentas/vigiar_render.py`) e a trava do mural (`ferramentas/conferir_mural.py`).
- **Lacuna central:** o próprio registro aponta que, das 28 regras vigentes, só V13 (vigia) e V23 (mural) têm trava.
  Marca, redes, flags de IA, voz, "1 geração no ElevenLabs" e "render final só no PC" dependem de alguém lembrar.
  O `.claude/settings.json` do projeto **não tem nenhum hook**. Hooks são a forma do Claude Code de transformar regra
  escrita em regra que não tem como ser esquecida, e é essa a categoria que mais ajuda aqui.

## Ranking por impacto

| # | Recomendação | Categoria | Esforço | Grátis |
|---|---|---|---|---|
| 1 | Trava do post no Metricool antes de agendar | Hook PreToolUse | médio (~1 h) | sim |
| 2 | Bloquear render final do Blender na nuvem | Hook PreToolUse | baixo (~30 min) | sim |
| 3 | Corrigir a duração no `controle-de-qualidade` | Subagente (correção) | muito baixo (5 min) | sim |
| 4 | Trava de "1 geração" no ElevenLabs | Hook PreToolUse | baixo (~40 min) | sim |
| 5 | `conferir_mural.py` automático antes do `git push` | Hook PreToolUse | baixo (~20 min) | sim |
| 6 | Checar sintaxe do Python ao editar o worker e o motor | Hook PostToolUse | muito baixo | sim |
| 7 | Skill `esperar-render` (vigia, ALERTA a cada 30 min, adiar post) | Skill | baixo-médio | sim |
| 8 | Novidades do mural e estado da fila ao abrir a sessão | Hook SessionStart | baixo | sim |
| 9 | Skill `kwai-lote`, só se o dono escolher G3(a) | Skill | baixo | sim |
| 10 | Saldo do ElevenLabs pelo conector já ligado (G4) | MCP já conectado | baixo | sim (a consulta) |
| 11 | context7 para a documentação da API do Blender | MCP novo | baixo | camada grátis com limite |
| 12 | Plugins: nenhum obrigatório (hookify é opcional) | Plugin | — | sim |

Todas as recomendações que mexem em `.claude/settings.json`, `.claude/agents/`, `.claude/skills/` ou `ferramentas/`
são mudança de processo. Cada uma precisa do ok do dono, de uma entrada no mural e de rodar o `conferir_mural.py`
(V20 e V23). Os hooks ficam em `.claude/settings.json` e valem também no Claude do PC (`iniciar_claude.bat`). Lá, o
comando é `python`, não `python3`. Escreva o comando com fallback
(`python3 … || python …`) ou ponha a lógica só em script Python chamado pelo caminho relativo à raiz do projeto
(`$CLAUDE_PROJECT_DIR`).

---

## ⚡ Hooks

### 1. Trava do post no Metricool (PreToolUse) — **maior impacto**
- **Problema concreto:** V1, V2, V3, V8 e V24 não têm trava. Em 4 dias houve 8 revogações de regra, e 15 trechos
  revogados ainda estavam nas skills: a skill de games tem `blogId 8049742` na linha 49 e "Guerra = TikTok + Facebook"
  na linha 152 da skill de guerra. Agendar na ballestech duplica o post. Mandar guerra ao TikTok quebra o teste de 7
  dias (V24) que o especialista-tiktok vai medir em 07/12. Esquecer `isAigc` arrisca a conta. É a proposta **G2**
  (`conferir_post.py`), só que ligada a um hook para rodar sozinha, sem depender da sessão lembrar.
- **Como:** hook `PreToolUse` com matcher
  `mcp__Metricool_Social_Media_Management__createScheduledPost|mcp__Metricool_Social_Media_Management__updateScheduledPost`
  que chama `ferramentas/conferir_post.py`. O script lê o `tool_input` (JSON na entrada padrão) e confere:
  - `blogId` 8356514 e fuso America/Cuiaba;
  - `autoPublish` true e `draft` false;
  - as 3 flags de IA ligadas;
  - os `providers` certos para a série e o horário. Exemplo: guerra sem TikTok e games A sem TikTok até 06/12.

  Se algo falhar, sai com código 2 e a mensagem diz o que corrigir. As regras ficam num JSON pequeno, por exemplo
  `ferramentas/regras_post.json`, que o gestor atualiza quando o dono muda uma regra. Assim o hook não precisa ser
  reescrito.
- **Ganho:** acaba o risco de post na marca errada, de post duplicado, de rede errada no teste e de faltar o selo de
  IA. O registro passa a dizer "Trava: sim" em V1, V2, V8 e V24.
- **Esforço:** médio, cerca de 1 h com o teste. Dá para testar sem publicar nada: é só rodar o script com um JSON
  de exemplo.
- **Risco:** baixo-médio. Se o JSON de regras ficar desatualizado, o hook bloqueia um post certo. Por isso a
  mensagem do bloqueio deve dizer qual regra barrou, e o gestor atualiza o JSON junto com a regra. Ele não publica
  nada: só barra.
- **Grátis:** sim.
- **Arquivos:** `.claude/settings.json` (bloco `hooks.PreToolUse`), `ferramentas/conferir_post.py` (novo),
  `ferramentas/regras_post.json` (novo).

### 2. Bloquear render final do Blender na nuvem (PreToolUse em Bash) — V13/V27
- **Problema concreto:** a regra fixa do CLAUDE.md é "render final SÓ no PC". Mesmo assim, a skill de guerra ainda
  manda fazer o render completo na nuvem nas linhas 68–71 (`PASSO=2 nohup blender … range`). As duas skills ainda
  dizem "Exit 2 = PLANO B na hora … renderize na nuvem" (games na linha 105, guerra na 177). Isso só é desmentido por
  uma seção "SÓ PC" no fim de cada arquivo. Uma sessão que leia só o passo a passo gasta de 82 a 147 min de máquina
  e descumpre uma regra do dono.
- **Como:** hook `PreToolUse` com matcher `Bash` que chama `ferramentas/trava_render_nuvem.py`. Se o comando tiver
  `blender` com `range`, ele bloqueia com código 2 e a mensagem "render final vai para render_fila/pendente/ (V13);
  prévia só com preview ou PCT≤50 (V27)". Comandos com `preview`, ou com `PCT=` até 50, passam. No PC o hook não deve
  agir, porque o worker chama o Blender por subprocess e não pelo Bash do Claude. Mesmo assim, convém o script sair
  com 0 quando `os.name == "nt"`.
- **Ganho:** a regra deixa de depender da leitura da última seção da skill. Nenhuma hora de render na nuvem por
  engano.
- **Esforço:** baixo, cerca de 30 min.
- **Risco:** baixo. Um falso positivo, como uma prévia com `range` curto, é resolvido com `PCT=`. A mensagem explica.
- **Grátis:** sim.
- **Arquivos:** `.claude/settings.json`, `ferramentas/trava_render_nuvem.py` (novo).

### 4. Trava de "1 geração" no ElevenLabs (PreToolUse) — V6/V20/G4
- **Problema concreto:** a voz dos games é paga, com média de 1.259 créditos por vídeo e cerca de 91 % do plano no
  ritmo atual. A regra é "1 geração, nunca repetir a chamada". Nos inspetores nucleares, a narração foi refeita com
  cerca de 2.900 créditos e sem aprovação registrada. A guerra não pode usar ElevenLabs.
- **Como:** hook `PreToolUse` com matcher `mcp__ElevenLabs__creative_generate_speech` que chama
  `ferramentas/trava_elevenlabs.py`. O script:
  - bloqueia `generations_count` maior que 1 e `voice_id` diferente de `Dt3IFiwrxXdZMMFz4Ai0`;
  - bloqueia o mesmo texto (hash) gerado nas últimas 24 h, com registro em um arquivo fora do git;
  - para uma segunda geração do mesmo vídeo, devolve `permissionDecision: "ask"` em vez de bloquear, para o dono
    decidir.
- **Ganho:** nenhum crédito gasto duas vezes no mesmo áudio. O gasto fora da regra passa a pedir o ok do dono, como
  manda a V20.
- **Esforço:** baixo, cerca de 40 min.
- **Risco:** baixo. Se o registro for perdido (container novo), a trava fica permissiva, mas não bloqueia por engano.
- **Grátis:** sim. O hook não gasta crédito.
- **Arquivos:** `.claude/settings.json`, `ferramentas/trava_elevenlabs.py` (novo).

### 5. `conferir_mural.py` automático antes do `git push` (PreToolUse em Bash) — V23
- **Problema concreto:** hoje a trava do mural só roda se a sessão lembrar de rodar à mão ("antes de push que mexa
  em processo"). Os hooks de push que existem são globais do ambiente e checam apenas se ficou mudança sem commit. Eles
  **não** rodam o `conferir_mural.py`. Além disso, o `conferir_mural.py` não vigia `.claude/settings.json`. Se as
  recomendações 1, 2 e 4 forem aceitas, um hook novo entraria sem passar pelo mural.
- **Como:**
  - hook `PreToolUse` com matcher `Bash` que roda `python3 ferramentas/conferir_mural.py` quando o comando contém
    `git push`, e repassa o código de saída 1 como bloqueio (código 2);
  - em `ferramentas/conferir_mural.py`, acrescentar `".claude/settings.json"` a `VIGIADOS_EXATOS`.
- **Ganho:** a trava V23 passa a ser automática, de fato. Hook novo não escapa do mural.
- **Esforço:** baixo, cerca de 20 min.
- **Risco:** baixo. O `conferir_mural.py` é só leitura. Para não travar os pushes do worker do PC, que não passam pelo
  Claude, nada muda lá.
- **Grátis:** sim.
- **Arquivos:** `.claude/settings.json`, `ferramentas/conferir_mural.py` (1 linha).

### 6. Checar sintaxe do Python ao editar o worker e o motor (PostToolUse)
- **Problema concreto:** o `render_fila/worker.py` se atualiza sozinho no PC. Ele sai quando o arquivo muda, e o
  `iniciar_render.bat` puxa o git e reabre. Um erro de sintaxe que vá para o ramo derruba a fila do PC em loop, a cada
  30 s, e o vigia só percebe 20 min depois, como "não pego". O mesmo vale para `compor.py` e `cena_*.py`: o erro só
  aparece depois da espera na fila.
- **Como:** hook `PostToolUse` com matcher `Edit|Write` que roda `python3 -m py_compile` no arquivo editado, quando
  ele termina em `.py`. Se der erro, sai com código 2 e devolve o erro ao Claude na hora.
- **Ganho:** a fila do PC não cai por um erro de digitação. Custa menos de 1 s por edição.
- **Esforço:** muito baixo.
- **Risco:** muito baixo. Ele não checa o `bpy` (que só existe dentro do Blender), apenas a sintaxe.
- **Grátis:** sim.
- **Arquivos:** `.claude/settings.json`.

### 8. Novidades do mural e estado da fila ao abrir a sessão (SessionStart)
- **Problema concreto:** o CLAUDE.md manda "no começo de cada sessão, leia o mural e conte ao dono o que é novo". Hoje
  isso depende de a sessão lembrar. O mural já tem 15 entradas, só de 29/11.
- **Como:** hook `SessionStart` que imprime os títulos `## ` do mural adicionados nas últimas 24 h
  (`git log -p --since`) e a lista de `render_fila/pendente/` e `render_fila/em_andamento/`. O texto entra no contexto
  da sessão. O ambiente tem a skill `session-start-hook` para montar esse hook.
- **Ganho:** a regra do começo de sessão é cumprida sempre, e a sessão já começa sabendo se há render parado.
- **Esforço:** baixo.
- **Risco:** baixo. A saída precisa ser curta, no máximo umas 20 linhas, para não gastar contexto.
- **Grátis:** sim.
- **Arquivos:** `.claude/settings.json`, `ferramentas/inicio_sessao.py` (novo, só leitura).

---

## 🤖 Subagentes

### 3. Corrigir a duração no `controle-de-qualidade` — **erro confirmado**
- **Problema concreto:** `.claude/agents/controle-de-qualidade.md`, linha 8, manda reprovar se a duração não estiver
  entre **2:00 e 2:50**. As regras vigentes são guerra de 75 a 90 s e games de 60 a 80 s (V7). Na auditoria de 29/11,
  esse trecho ganhou aviso ⚠ nas skills, mas o agente de QC, que é um portão ⛔ (V3), continua com o número antigo.
  Seguido ao pé da letra, ele reprova **todo** vídeo certo, ou aprova um vídeo de 2 min de guerra que está errado.
- **Como:** trocar a faixa fixa por "duração da série: guerra 75–90 s, games 60–80 s (ver `docs/processos.md`, V7)".
  Também vale revisar o `publicador.md`, que está correto mas não cita o teste V24 (guerra fora do TikTok).
- **Ganho:** o portão de QC volta a valer.
- **Esforço:** muito baixo, cerca de 5 min. Entra na G2 ou sai antes dela.
- **Risco:** muito baixo.
- **Grátis:** sim.
- **Arquivo:** `.claude/agents/controle-de-qualidade.md` (e, de leve, `.claude/agents/publicador.md`).

### Subagente novo: não recomendo
Já existem 28 agentes. O `gestor-de-processos` audita as regras, o `melhoria-continua` cuida de conteúdo e métricas,
e o `especialista-tiktok` cuida do algoritmo. Um "auditor de regras" ou "revisor de post" duplicaria o gestor. As
travas acima (hooks) fazem a conferência mecânica que um agente faria só lendo.

---

## 🎯 Skills

### 7. Skill `esperar-render`
- **Problema concreto:** a espera pelo PC é o passo mais cheio de regras da Parte 2. Envolve:
  - rodar o vigia a cada ~5 min;
  - no ALERTA, mandar PushNotification e uma linha na conversa, repetindo a cada 30 min;
  - nunca usar a nuvem;
  - se faltar tempo, adiar o post para "pronto + 15 min" e avisar o novo horário;
  - baixar a URL e fazer o QC.

  Hoje esse passo está espalhado em CLAUDE.md, LEIA.md e nas duas skills, e as skills ainda têm o texto antigo do
  plano B no meio.
- **Como:** `.claude/skills/esperar-render/SKILL.md` com `$ARGUMENTS` = `<id> <horário do post>`. O roteiro é um só
  e as duas séries chamam. Ele pode usar a ferramenta Monitor para esperar sem gastar turnos. As skills de games e de
  guerra passam a dizer só "rode /esperar-render <id> <post>".
- **Ganho:** um texto só para a regra que mais mudou em 29/11 (3 h → 6 h, plano B → só PC, aviso de 1 h → 30 min).
  Da próxima vez que a regra mudar, muda-se um arquivo.
- **Esforço:** baixo-médio, cerca de 1 h. Combina com a G2.
- **Risco:** baixo-médio, porque as 3 sessões de produção usam a skill. Faça fora do horário de produção.
- **Grátis:** sim.
- **Arquivos:** `.claude/skills/esperar-render/SKILL.md` (novo), `.claude/skills/games-fase-por-fase/SKILL.md` e
  `.claude/skills/tiktok-peca-por-peca/SKILL.md` (trocar o trecho do vigia e do plano B por uma chamada à skill).

### 9. Skill `kwai-lote` — só se o dono escolher a opção (a) da G3
- **Problema concreto:** 29 vídeos na fila do Kwai e só 5 postados (17 %).
- **Como:** `.claude/skills/kwai-lote/SKILL.md` com `disable-model-invocation: true` (só o dono chama). Ela pega os 3
  próximos de `kwai/fila.json` e entrega arquivo, legenda e produto no chat. Depois marca os itens em
  `kwai/postados.md`.
- **Ganho:** 1 toque por dia em vez de 1 por vídeo. A fila zera em cerca de 8 dias.
- **Esforço:** baixo. **Risco:** baixo. **Grátis:** sim.
- **Arquivo:** `.claude/skills/kwai-lote/SKILL.md` (novo). Se o dono escolher a opção (b), pausar o Kwai, esta skill
  não deve ser feita.

---

## 🔌 MCP e conectores

### 10. Saldo do ElevenLabs pelo conector que já está ligado (G4)
- **Problema concreto:** os créditos dos games estão em cerca de 91 % do plano, e ninguém olha o saldo antes de gerar.
- **Como:** não precisa instalar nada. Antes de cada `creative_generate_speech`, chamar
  `mcp__ElevenLabs__account_get_usage`, que é uma consulta grátis, e avisar o dono abaixo de 15 mil créditos. O jeito
  mais firme é pôr essa consulta dentro da trava nº 4. Como hook não chama MCP, a regra fica na skill de games, e a
  trava apenas lembra.
- **Ganho:** o dono fica sabendo do fim do crédito antes de a voz cair para o Antonio no meio de um vídeo.
- **Esforço:** baixo. **Risco:** nenhum. **Grátis:** a consulta, sim. O plano do ElevenLabs é **pago** pelo dono e
  já existe.
- **Arquivo:** `.claude/skills/games-fase-por-fase/SKILL.md` (seção VOZ). Opcionalmente, acrescentar
  `mcp__ElevenLabs__account_get_usage` ao `permissions.allow` de `.claude/settings.json`.

### 11. context7 para a documentação da API do Blender (opcional)
- **Problema concreto:** `lowpoly.py`, `cartoon.py` e os 30 `cena_*.py` usam a API `bpy` do Blender 4.2. Um erro
  de API só aparece no PC, depois da fila, com cerca de 25 min perdidos.
- **Como:** `claude mcp add context7` ou `.mcp.json` versionado.
- **Ganho:** pequeno a médio. Diminui erro de API inventada do Blender.
- **Esforço:** baixo.
- **Risco:** baixo. É mais um servidor que a sessão carrega.
- **Grátis:** tem **camada grátis com limite de uso**. A chave é opcional, e há plano pago para uso alto. Não assine
  nada sem o ok do dono (V20).
- **Arquivo:** `.mcp.json` (novo, na raiz).

**Não recomendo:**
- um MCP do Blender para renderizar ou controlar o Blender (vai contra "render só no PC");
- outro agendador (o Metricool já cobre);
- Windsor/TikTok orgânico: já está conectado e liberado em `permissions.allow`. Só ligar a conta no Windsor quando o
  especialista-tiktok pedir.

---

## 🧩 Plugins

### 12. Nenhum plugin é necessário agora
- **hookify** (oficial, grátis) transforma uma regra dita na conversa em hook. Em tese, ajudaria o
  `gestor-de-processos` a criar travas. Na prática, duplica o papel do gestor e põe as regras num formato a mais (os
  arquivos do hookify), fora de `docs/processos.md`. **Opcional**, com prioridade baixa. Se usar, o gestor continua
  dono do registro.
  Arquivo: nenhum no projeto, porque se instala pelo `/plugin install`.
- **pyright-lsp** (oficial, grátis): não recomendo, porque o `bpy` não tem tipos fora do Blender e geraria ruído. O
  hook nº 6 cobre o essencial.
- **Superpowers:** só na fase de produto (V21). Fica fora da produção diária.

---

## Achados laterais (para o gestor-de-processos)

- `controle-de-qualidade.md` com duração revogada (2:00–2:50): ver a recomendação nº 3.
- As linhas 105 (games) e 177 (guerra) das skills ainda mandam "PLANO B … renderize na nuvem", e a linha 68–71 da
  guerra traz o render completo na nuvem. Só o bloco "SÓ PC" do fim desmente. A seção 4 de `render_fila/LEIA.md` tem
  o mesmo problema. Isso entra na G2.
- `ferramentas/conferir_mural.py` não vigia `.claude/settings.json`: ver a recomendação nº 5.

Quer mais opções de alguma categoria (mais hooks, mais skills)? É só pedir. Para implementar qualquer item, peça
ao `gestor-de-processos`, que registra, aplica, cria a trava e escreve no mural.

# Organograma da equipe: Robô de Promoções

Quem faz o quê e quem revisa quem. Serve para o dono se localizar e como material de venda: mostra ao cliente a equipe
por trás do robô. Para um cliente novo, a estrutura é a mesma; só mudam o dono e as contas.

```mermaid
flowchart TD
    DONO["👤 Dono<br/>decide, aprova e gasta"] --> COORD["🧭 promo-coordenador<br/>gerente: lista de tarefas, responsável e próximo passo"]
    DONO --> GESTOR["📐 gestor-de-processos<br/>regras, travas, indicadores e melhorias"]
    COORD --> PROD["Produção"]
    PROD --> DEV["💻 desenvolvedor"]
    PROD --> VPS["🖥️ instalador-vps"]
    PROD --> MIN["⛏️ minerador de produtos"]
    PROD --> MPAL["🔑 minerador de palavras"]
    PROD --> TEND["📈 caçador de tendências"]
    PROD --> CUR["🔎 curador de ofertas"]
    PROD --> RED["✍️ redator"]
    PROD --> COPY["🎯 copywriter"]
    PROD --> ROT["🎬 roteirista"]
    PROD --> IG["📱 divulgação Instagram<br/>(+ sessão Instagram)"]
    PROD --> LAND["🌐 sessão Landing"]
    PROD --> ONB["🤝 onboarding de cliente"]
    DEV & VPS & MIN & MPAL & TEND & CUR & RED & COPY & ROT & IG & LAND & ONB --> CRIT["🧐 promo-critico<br/>REVISOR: nota 0–10<br/>PODE IR (8 ou mais) ou REFAZER"]
    CRIT -->|"textos públicos, anúncios, venda"| CONF["⚖️ promo-conformidade<br/>veto"]
    CRIT -->|"aprovado"| DOC["📚 documentador<br/>manual + diário + STATUS ✅"]
    CONF -->|"aprovado"| DOC
    OPS["🛠️ gerente de operações<br/>saúde diária 🟢🟡🔴"] --> COORD
    MET["📊 analista de métricas"] & POST["💬 analista de postagens"] --> GESTOR
    GESTOR --> COORD
```

## Regras da equipe
1. **Nada vira ✅ sem revisão** (regra 26): texto, arte, vídeo e página passam pelo `promo-critico` (nota 8 ou mais).
   Código: as travas passam (`conferir_tudo.py`) e o crítico avalia o resultado visível (mensagem, tela, relatório).
   O que vai a público passa também pela `promo-conformidade`. Entrega aprovada direto pelo dono vale como revisão.
2. **Toda tarefa tem dono e próximo passo** (regra 27): o `promo-coordenador` mantém o `STATUS.md`.
3. **Máximo de 2 rodadas** de revisão por peça; depois, quem decide é o coordenador com o dono.
4. O `gestor-de-processos` mede o retrabalho (rodadas, notas) e propõe melhorias toda semana.

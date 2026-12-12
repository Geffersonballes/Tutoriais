"""Configuração lida de variáveis de ambiente (ou do arquivo .env)."""
import os
from pathlib import Path


def _carregar_env(caminho: Path) -> None:
    """Carrega um .env simples (CHAVE=valor) sem sobrescrever o que já existe."""
    if not caminho.exists():
        return
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#") or "=" not in linha:
            continue
        chave, valor = linha.split("=", 1)
        os.environ.setdefault(chave.strip(), valor.strip().strip('"').strip("'"))


_carregar_env(Path(__file__).resolve().parent.parent / ".env")


def _lista(nome: str) -> list[str]:
    return [x.strip() for x in os.getenv(nome, "").split(",") if x.strip()]


def _num(nome: str, padrao: float) -> float:
    valor = os.getenv(nome, "").strip()
    return float(valor) if valor else padrao


# Shopee Affiliate Open API
SHOPEE_APP_ID = os.getenv("SHOPEE_APP_ID", "")
SHOPEE_SECRET = os.getenv("SHOPEE_SECRET", "")
SHOPEE_ENDPOINT = os.getenv("SHOPEE_ENDPOINT", "https://open-api.affiliate.shopee.com.br/graphql")
SHOPEE_PALAVRAS = _lista("SHOPEE_PALAVRAS") or ["achadinhos", "casa", "cozinha", "beleza", "eletronicos"]
SHOPEE_SUB_ID = os.getenv("SHOPEE_SUB_ID", "whatsapp")

# Evolution API (WhatsApp)
EVOLUTION_URL = os.getenv("EVOLUTION_URL", "http://localhost:8080").rstrip("/")
EVOLUTION_API_KEY = os.getenv("EVOLUTION_API_KEY", "")
EVOLUTION_INSTANCIA = os.getenv("EVOLUTION_INSTANCIA", "robo")
GRUPOS = _lista("GRUPOS")  # JIDs, ex.: 1203630xxxxxxxx@g.us

# Filtros
DESCONTO_MINIMO = _num("DESCONTO_MINIMO", 40)       # %
DESCONTO_MAXIMO = _num("DESCONTO_MAXIMO", 80)       # % (acima disso o "preço de" quase sempre é inflado → fica de fora)
# Faixa de preço em R$. 0 = sem limite (decisão do dono em 04/12: sem mínimo nem máximo).
PRECO_MINIMO = _num("PRECO_MINIMO", 0)
PRECO_MAXIMO = _num("PRECO_MAXIMO", 0)
NOTA_MINIMA = _num("NOTA_MINIMA", 4.5)
VENDAS_MINIMAS = _num("VENDAS_MINIMAS", 50)

# Mineração automática de palavras-chave (todo dia às HORA_MINERACAO; a lista do .env vira reserva)
MINERACAO_AUTO = os.getenv("MINERACAO_AUTO", "sim").strip().lower() in ("sim", "s", "true", "1")
HORA_MINERACAO = int(_num("HORA_MINERACAO", 5))
MINERACAO_QTD = int(_num("MINERACAO_QTD", 40))
# Se a mineração falhar, só tenta de novo depois de tantas horas (ela roda em segundo plano).
MINERACAO_REPETIR_HORAS = _num("MINERACAO_REPETIR_HORAS", 3)
# Intervalo mínimo (s) entre chamadas da mineração à Shopee: protege a cota por hora para os posts.
SHOPEE_INTERVALO_MINERACAO = float(os.getenv("SHOPEE_INTERVALO_MINERACAO", "4"))
PALAVRAS_FIXAS = _lista("PALAVRAS_FIXAS")  # sempre entram na lista do dia (ex.: as de Natal)

# Fila manual (Amazon etc.): link CSV de uma planilha publicada na web. Vazio = desligado.
FILA_CSV_URL = os.getenv("FILA_CSV_URL", "").strip()

# Amazon (regras dos Associados, item 2(b): preço só via API ou link da Amazon; imagem não pode ser copiada).
# "seguro" (padrão): posta a Amazon SEM preço e SEM imagem; o WhatsApp gera a prévia do link. "preco": mostra o preço da planilha.
AMAZON_MODO = os.getenv("AMAZON_MODO", "seguro").strip().lower()
# Tag de Associado (ex.: suaconta-20). Preenchida: todo link amazon.com.br da planilha recebe a SUA tag sozinho
# (troca tag de outra pessoa). Links curtos (link.amazon, amzn.to) já vêm com a tag e ficam como estão.
AMAZON_TAG = os.getenv("AMAZON_TAG", "").strip()
# Magalu (Influenciador/Parceiro Magalu): os 2 códigos que aparecem em qualquer link gerado no painel
# (...?partner_id=XXXX&promoter_id=YYYY). Preenchidos: todo link magazineluiza.com.br da planilha vira link seu.
# Awin (C&A, Renner, Nike...): link(s) de download do Create-a-Feed (têm chave: só no .env). Vazio = desligado.
# Lojas com formatos de feed diferentes (Awin e Google) exigem links separados: ponha os dois, separados por espaço.
AWIN_FEED_URL = os.getenv("AWIN_FEED_URL", "").strip()
# Aviso de lojas que aprovaram (relatório diário): token da página "API Credentials" da Awin e o nº do publisher.
AWIN_API_TOKEN = os.getenv("AWIN_API_TOKEN", "").strip()
AWIN_PUBLISHER_ID = os.getenv("AWIN_PUBLISHER_ID", "").strip()
AWIN_FEED_HORAS = float(os.getenv("AWIN_FEED_HORAS", "6"))
AWIN_DESCONTO_MINIMO = int(os.getenv("AWIN_DESCONTO_MINIMO", "20"))
# Parte dos posts que vem da Awin quando há oferta dela (0.3 = ~3 em cada 10). O resto segue na Shopee.
AWIN_PROPORCAO = float(os.getenv("AWIN_PROPORCAO", "0.3"))
# Preço máximo (em reais, preço "por") por loja: "Loja do Mecanico=10000,Outra=500". Pedaço do nome, sem acento.
AWIN_PRECO_MAXIMO_LOJA = os.getenv("AWIN_PRECO_MAXIMO_LOJA", "").strip()
# Lomadee (SHEIN, Mobly, Dyson...): chave da API oficial (products:read, brands:read, shortener:write). Só no .env.
LOMADEE_API_KEY = os.getenv("LOMADEE_API_KEY", "").strip()
LOMADEE_MARCAS = os.getenv("LOMADEE_MARCAS", "SHEIN,Mobly,Dyson").strip()
LOMADEE_CANAL = os.getenv("LOMADEE_CANAL", "WhatsApp").strip()  # parte do nome do canal criado na Lomadee
LOMADEE_HORAS = float(os.getenv("LOMADEE_HORAS", "6"))
LOMADEE_PAGINAS = int(os.getenv("LOMADEE_PAGINAS", "10"))  # x 100 produtos por marca
LOMADEE_DESCONTO_MINIMO = int(os.getenv("LOMADEE_DESCONTO_MINIMO", "20"))
LOMADEE_PROPORCAO = float(os.getenv("LOMADEE_PROPORCAO", "0.2"))
# Varredura do catálogo geral (todas as marcas): avisa no relatório quando uma marca passa a ter produtos.
LOMADEE_VARREDURA_DIAS = float(os.getenv("LOMADEE_VARREDURA_DIAS", "7"))
LOMADEE_VARREDURA_PAGINAS = int(os.getenv("LOMADEE_VARREDURA_PAGINAS", "300"))  # x 100 produtos (até ~35 min, em segundo plano)
# Cupons das redes (APIs oficiais): fatia dos posts que vira cupom (0 = desligado). Awin: só lojas liberadas.
CUPOM_PROPORCAO = float(os.getenv("CUPOM_PROPORCAO", "0.1"))
# Lomadee: marcas (pedaço do nome, separadas por vírgula) cujos cupons podem ir para o grupo. Vazio = nenhuma.
CUPOM_LOMADEE_MARCAS = os.getenv("CUPOM_LOMADEE_MARCAS", "").strip()
MAGALU_PARTNER_ID = os.getenv("MAGALU_PARTNER_ID", "").strip()
MAGALU_PROMOTER_ID = os.getenv("MAGALU_PROMOTER_ID", "").strip()

# Cupom (opcional): aparece como "🎟️ Cupom: *TEXTO*" em todas as ofertas até a validade (AAAA-MM-DD).
# Só use cupom real e vigente. Ex.: CUPOM_TEXTO=resgate R$ 20 OFF na página da oferta
CUPOM_TEXTO = os.getenv("CUPOM_TEXTO", "").strip()
CUPOM_VALIDADE = os.getenv("CUPOM_VALIDADE", "").strip()

# Relatório diário para o dono (P2): número com DDI e DDD, só dígitos (ex.: 5565999998888). Vazio = desligado.
DONO_NUMERO = "".join(c for c in os.getenv("DONO_NUMERO", "") if c.isdigit())
HORA_RELATORIO = int(_num("HORA_RELATORIO", 8))

# Ritmo
INTERVALO_MINUTOS = _num("INTERVALO_MINUTOS", 15)   # entre um post e outro
HORA_INICIO = int(_num("HORA_INICIO", 8))
HORA_FIM = int(_num("HORA_FIM", 23))
FUSO = os.getenv("FUSO", "America/Cuiaba")
HORA_TOP = int(_num("HORA_TOP", 20))                 # "Top 5 de hoje" (0 = desligado)
PAUSA_ENTRE_GRUPOS = _num("PAUSA_ENTRE_GRUPOS", 20)  # segundos
NAO_REPETIR_DIAS = _num("NAO_REPETIR_DIAS", 7)
# Mesmo produto de outro vendedor (nome quase igual) também não repete por PARECIDO_DIAS (regra 35).
PARECIDO_DIAS = _num("PARECIDO_DIAS", 3)
PARECIDO_LIMITE = float(os.getenv("PARECIDO_LIMITE", "0.7"))  # 70% das palavras do nome em comum
# Variedade: produto do mesmo tipo de um dos últimos VARIEDADE_POSTS posts vai para o fim da fila.
VARIEDADE_POSTS = _num("VARIEDADE_POSTS", 6)
# Lojas favoritas (regra 37): cada uma entra no rodízio de nichos. Cadastre com ./robo.sh lojas <nome ou link>
# (fica em dados/lojas_favoritas.json) ou aqui: LOJAS_FAVORITAS=medicube=123456,lovito=654321
LOJAS_FAVORITAS = os.getenv("LOJAS_FAVORITAS", "")
# Loja oficial dá desconto menor: para as favoritas, o desconto mínimo e as vendas mínimas são mais baixos.
LOJAS_DESCONTO_MINIMO = _num("LOJAS_DESCONTO_MINIMO", 10)
LOJAS_VENDAS_MINIMAS = _num("LOJAS_VENDAS_MINIMAS", 10)
# Produto caro (regra 40): a partir de PRECO_CARO, desconto pequeno em % já é muito dinheiro (PS5 com 8% = R$ 300).
PRECO_CARO = _num("PRECO_CARO", 500)
DESCONTO_MINIMO_CAROS = _num("DESCONTO_MINIMO_CAROS", 5)
VENDAS_MINIMAS_CAROS = _num("VENDAS_MINIMAS_CAROS", 10)

# Banco de histórico
BANCO = os.getenv("BANCO", str(Path(__file__).resolve().parent.parent / "dados" / "historico.db"))

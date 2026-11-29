/*
 * CONFIGURAÇÃO DA LANDING — é o ÚNICO arquivo que muda de um cliente para outro.
 * O index.html não precisa ser tocado.
 *
 * Rodízio de grupos: a página manda a pessoa para o PRIMEIRO grupo da lista com `cheio: false`.
 * Quando um grupo encher, troque `cheio` para true (ou acrescente o grupo novo no fim da lista).
 * Se todos estiverem cheios, o botão mostra o aviso `textos.todosCheios`.
 */
window.LANDING = {
  marca: {
    nome: "Achadinhos da Lay",
    // Caminho da logo (ex.: "logo.png"). Vazio = mostra as iniciais no lugar da logo.
    logo: "logo.webp",
    iniciais: "AL",
    instagram: "", // ex.: "https://instagram.com/achadinhosdalay" (vazio = não aparece)
    // Número oficial de atendimento (link wa.me). Aparece no rodapé. NÃO é o convite do grupo.
    atendimento: "https://wa.me/message/7QRFK4X5MWB5H1",
  },

    cores: {
    // Tiradas da logo (preto + dourado). O botão é a cor de maior contraste da página.
    fundo: "#0B0B0B",
    texto: "#FFF6DD",
    destaque: "#FFC21A",
    botao: "#FFC21A",
    botaoTexto: "#111111",
  },

  // Trava de abertura: enquanto for false, o botão fica em "prévia" mesmo com o link preenchido.
  // Só mude para true com o OK do dono para abrir o grupo ao público.
  grupoLiberado: true, // liberado pelo dono em 29/11/2026 ("pode abrir o grupo")

  grupos: [
    // { nome: "Grupo 1", link: "https://chat.whatsapp.com/XXXXXXXX", cheio: false },
    { nome: "Grupo 1", link: "https://chat.whatsapp.com/DelYEeUwDu566ngQewIxgs", cheio: false },
  ],

  // Responsável pelos dados (aparece em privacidade.html). Preencher ANTES de ligar o Pixel.
  responsavel: { nome: "", documento: "", email: "" }, // documento = CPF ou CNPJ (o advogado define)

  // Pixel da Meta: cole só o número do Pixel. Vazio = nenhum rastreio é carregado.
  // Com número E com responsavel.nome + responsavel.email preenchidos, a página mostra o aviso "Aceitar / Recusar"
  // e só carrega o Pixel depois do "Aceitar". Usar 180 dias como prazo máximo dos públicos personalizados na Meta.
  pixelId: "",

  textos: {
    tituloPagina: "Achadinhos da Lay | Pare de caçar promoção, ela chega até você",
    descricao: "Grupo gratuito no WhatsApp com ofertas com desconto selecionadas todo dia. Grupo independente, com links de afiliado.",
    selo: "Grupo gratuito no WhatsApp",
    titulo: "Pare de caçar promoção. [Ela chega até você.]", // o trecho entre [ ] fica dourado
    subtitulo: "Achadinhos escolhidos a dedo todo dia na Shopee, na Amazon e no Mercado Livre, direto no seu WhatsApp.",
    // 3 frases curtas de impacto (aparecem como selos embaixo do título)
    destaques: ["🔥 Ofertas novas todo dia", "🛍️ Link direto da loja", "🔒 Ninguém chama no privado"],
    botao: "Quero entrar no grupo",
    abaixoDoBotao: "Só admins postam · silencie ou saia quando quiser",
    // linha pequena do rodapé (obrigatória: afiliado + frase da Amazon + independência + preço + golpe). Listar só as lojas que o robô usa.
    aviso: "Links de afiliado (Shopee, Amazon e Mercado Livre): podemos receber comissão, sem custo extra para você. Como Associado da Amazon, ganho com compras qualificadas. Grupo independente, não somos a Shopee, a Amazon nem o Mercado Livre. Promoção sujeita a alteração de preço e estoque. ⚠️ Só atendemos pelo número oficial abaixo e nunca pedimos Pix.",
    todosCheios: "Os grupos estão cheios. Um novo grupo abre em breve!",
  },

};

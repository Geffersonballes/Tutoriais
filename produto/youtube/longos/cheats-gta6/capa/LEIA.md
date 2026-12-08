# Capa do longo "Como os Cheats do GTA 6 Quebram o Jogo por Dentro (em 3D)"

Post: domingo 13/12/2026, canal Peça por Peça. Feita em 08/12/2026, **sem gastar crédito** (nada de IA de imagem).

## Arquivos
| arquivo | o que é |
|---|---|
| `capa_A.jpg` | capa principal (1280x720, ~165 KB): Pixel de frente, susto, tanque à esquerda |
| `capa_B.jpg` | variante para o teste A/B (mesmo texto): câmera mais perto, Pixel virado olhando o tanque |
| `capa_A_mini.jpg`, `capa_B_mini.jpg` | as mesmas em 320x180, para conferir a leitura no celular |
| `base_A.png`, `base_B.png` | imagem base 3D sem texto (para refazer o texto sem renderizar de novo) |
| `cena_capa.py` | cena do Blender que monta e renderiza a imagem base |
| `compor_capa.py` | aplica a tipografia com PIL e gera a miniatura |
| `fonte/Anton-Regular.ttf` + `fonte/OFL.txt` | fonte e licença |

## Como foi feita
1. **Imagem base em 3D, still único no Blender da nuvem** (permitido: é uma imagem parada, não um render de vídeo; ~20 s por imagem em EEVEE).
   `blender -b --factory-startup -P cena_capa.py -- base_A.png A` (ou `B`). Estilo C de `tiktok-geopolitica/motor/cartoon.py`
   (`pixel()`, `camera_cartoon()`, `modo_cartoon()` + visual nível 2) **sem editar** o cartoon.py; tudo o que é próprio da capa fica na cena:
   - Pixel no centro-direita com o rosto de susto feito só nesta cena: sorriso escondido, boca em "O" com língua, olhos maiores com branco, brilho maior e sobrancelhas levantadas;
   - controle escuro com contorno neon azul elétrico e magenta, faíscas das duas cores e duas luzes (azul/magenta) iluminando o rosto de baixo;
   - rua estilo Miami ao pôr do sol (prédios pastel, palmeiras, sol no horizonte, céu laranja/roxo, fundo desfocado), com o lado esquerdo virando wireframe azul (prédios, palmeira e grade no asfalto);
   - tanque genérico de desenho (sem insígnia) inclinado no ar, "carregando": frente sólida, traseira só em malha azul, torre com fantasma magenta deslocado e blocos de glitch azul/magenta em volta;
   - viaturas genéricas brancas com giroflex (sem marca, sem texto, sem brasão) com olhos arregalados no para-brisa (assustadas).
2. **Tipografia** com `python3 compor_capa.py base_A.png capa_A.jpg`: "QUEBROU" branco / "O GTA 6" amarelo #FFD400, 2 linhas no alto à esquerda (≈ 47 % da largura, 166 px), contorno preto de 10 px e sombra preta suave desfocada. Atrás do texto, um degradê escuro suave (não é caixa) para o contraste.

## Fonte e licença
**Anton** (Vernon Adams / The Anton Project Authors), baixada de `github.com/google/fonts/ofl/anton`. Licença **SIL Open Font License 1.1** (`fonte/OFL.txt`): uso comercial livre, inclusive em imagens; só não pode vender a fonte sozinha. Alternativa no script: `--fonte montserrat` (Montserrat Black do repositório, também OFL).

## Checagem das regras do dono (BRIEF_DONO.md, "Thumbnail")
| regra | situação |
|---|---|
| 16:9, 1280x720 | OK (conferido com PIL: 1280x720; < 2 MB) |
| legível no celular | OK: conferido nas versões 320x180 (as duas linhas leem bem) |
| 3 elementos: mascote 3D, cena de caos de GTA com glitch, texto curto | OK: Pixel + rua/tanque/viaturas com wireframe e glitch + 2 linhas |
| texto de no máximo 3 palavras | OK: "QUEBROU O GTA 6" (3 palavras + o número) |
| proibido: textos pequenos nas laterais, selos, subtítulos, 3 caixas de texto | OK: só as 2 linhas, nenhum outro texto, selo ou caixa |
| canto inferior direito livre (duração) | OK: só asfalto no canto (as faíscas acabam antes) |
| mascote no centro-direita, olhos arregalados de susto | OK (A: frente; B: olhando o tanque) |
| controle neon com faíscas azul elétrico e magenta | OK |
| rua ensolarada estilo Miami se quebrando em wireframe azul | OK (lado esquerdo) |
| tanque enorme se materializando no ar em blocos de glitch acima de viaturas assustadas | OK: o tanque fica à esquerda, logo abaixo do texto, para o alto à esquerda ficar livre (na A a parte de cima da torre encosta na 2ª linha; na B fica toda abaixo) |
| luz cinematográfica, palmeiras do pôr do sol desfocadas | OK (sol baixo + contorno quente + luz neon do controle) |
| área do alto à esquerda limpa para a tipografia | OK |
| sem texto, marca d'água ou logo na imagem base | OK (nada de marca da Rockstar, nem nas viaturas) |
| tipografia "QUEBROU" branco / "O GTA 6" amarelo #FFD400, ultra-bold condensada, contorno preto grosso + sombra suave | OK (Anton) |

## Ajustes pedidos pelo dono (08/12, após aprovar A e B)
1. Capa B: tanque mais baixo e mais perto do centro (z 1,6 → 1,15; x −3,0 → −2,5) e girado com o canhão para a direita (−150° → −60°). Agora a torre e o canhão ficam **abaixo** do "O GTA 6" e o tanque é reconhecível no 320x180.
2. A e B: faíscas do controle reduzidas em ~20 %: 22 → 18 barras e comprimento 0,18–0,45 → 0,15–0,36. Os botões e o formato do controle ficam mais nítidos.
Tipografia igual (mesmo `compor_capa.py`); miniaturas 320x180 conferidas.

## Ressalvas
- O tanque é de desenho (cartoon), não realista; é proposital para combinar com o Pixel.
- `capa_A` vai ao ar; `capa_B` entra no "Testar e comparar" do Studio.

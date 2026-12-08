"""Capa do longo "Como os Cheats do GTA 6 Quebram o Jogo por Dentro (em 3D)" — imagem BASE, sem texto.
Estilo C (cartoon.py, NÃO editado) + mascote Pixel. Still único (não é render de vídeo).
Composição do dono (BRIEF_DONO.md, "Thumbnail"): Pixel no centro-direita, olhos arregalados de susto, segurando um
controle com faíscas azul elétrico e magenta; atrás/à esquerda rua ensolarada estilo Miami (palmeiras, pôr do sol
desfocado) se quebrando em wireframe azul; tanque militar grande se materializando no ar em blocos de glitch acima de
viaturas genéricas (sem marca) assustadas; alto à esquerda limpo para o texto; canto inferior direito limpo.
Nada de texto, logo ou marca na cena (o texto entra depois, em compor_capa.py).
Uso: blender -b --factory-startup -P cena_capa.py -- <saida.png> [A|B] [pct]"""
import bpy, sys, os, math, random
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "tiktok-geopolitica", "motor"))
from lowpoly import *
from lowpoly import _id
from cartoon import *

args = sys.argv[sys.argv.index("--") + 1:]
SAIDA = args[0]
VAR = args[1] if len(args) > 1 else "A"
PCT = int(args[2]) if len(args) > 2 else 100

bpy.ops.wm.read_factory_settings(use_empty=True)
configurar_render()
scn = bpy.context.scene
scn.frame_start = scn.frame_end = 1
random.seed(1312)

CIANO = (0.10, 0.75, 1.0, 1); MAGENTA = (1.0, 0.12, 0.85, 1); BRANCO = (0.97, 0.97, 0.98, 1)
ESCURO = (0.08, 0.09, 0.12, 1); VERMELHO = (0.95, 0.18, 0.18, 1); AZUL = (0.15, 0.40, 1.0, 1)
OLIVA = (0.50, 0.60, 0.30, 1); OLIVA2 = (0.38, 0.46, 0.22, 1)
ROSA = (1.0, 0.55, 0.70, 1); TURQ = (0.30, 0.85, 0.80, 1); CREME = (1.0, 0.90, 0.72, 1); PESSEGO = (1.0, 0.70, 0.50, 1)
TRONCO = (0.55, 0.36, 0.18, 1); FOLHA = (0.18, 0.62, 0.30, 1); ASFALTO = (0.22, 0.22, 0.26, 1); CALCADA = (0.85, 0.78, 0.70, 1)

BRILHO = {}      # material -> força da emissão
WIRE = []        # objetos de wireframe (sem bevel/contorno do nível 2)
def brilha(ob, forca=1.5):
    for o in todos(ob):
        if o.type == "MESH":
            for m in o.data.materials: BRILHO[m] = forca
    return ob

# ---------------------------------------------------------------- modelos genéricos
def palmeira(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s,) * 3
    for k in range(7):
        t = cilindro(_id("pmT"), (0, 0, 0), 0.16 - 0.012 * k, 0.75, TRONCO, seg=8, unico="pmT"); filho(v, t)
        t.location = (0.012 * k * k, 0, 0.37 + 0.72 * k); t.rotation_euler = (0, math.radians(3 * k), 0)
    topo = (0.6, 0, 5.1)
    for k in range(8):
        ang = k * 45 + 10
        fo = caixa(_id("pmF"), (0, 0, 0), (1.9, 0.45, 0.06), FOLHA, unico="pmF"); filho(v, fo)
        fo.location = (topo[0] + 0.85 * math.cos(math.radians(ang)), 0.85 * math.sin(math.radians(ang)), topo[2] - 0.25)
        fo.rotation_euler = (0, math.radians(28), math.radians(ang))
    return v

def predio_miami(nome, loc, dim, cor, faixa):
    w, d, h = dim
    p = caixa(nome, (loc[0], loc[1], h / 2), dim, cor)
    for j in range(int(h / 1.6)):
        filho(p, caixa(_id("fx"), (0, -d / 2 - 0.02, -h / 2 + 1.1 + j * 1.6), (w * 0.86, 0.05, 0.5), faixa, unico="janela"))
    filho(p, caixa(_id("tp"), (0, 0, h / 2 + 0.1), (w + 0.2, d + 0.2, 0.2), BRANCO))
    return p

def em_wire(ob, cor=CIANO, esp=0.05, forca=3.0):
    """Cópia em wireframe brilhante (a 'malha do jogo' aparecendo)."""
    for o in todos(ob):
        if o.type != "MESH": continue
        md = o.modifiers.new("wire", "WIREFRAME"); md.thickness = esp; md.use_replace = True
        o.data.materials.clear(); m = mat(cor, "wire" + str(cor[0])); o.data.materials.append(m)
        BRILHO[m] = forca; WIRE.append(o)
    return ob

def carrinho(nome, loc, cor, s=1.0):
    """Viatura genérica de brinquedo (sem marca, sem texto), com giroflex. Frente = +X local."""
    r = vazio(nome, loc); r.scale = (s,) * 3
    c = caixa(_id("carC"), (0, 0, 0), (2.4, 1.1, 0.55), cor, unico="carC"); filho(r, c); c.location = (0, 0, 0.55); liso(c)
    pt = caixa(_id("carP"), (0, 0, 0), (0.9, 1.12, 0.3), ESCURO, unico="carPorta"); filho(r, pt); pt.location = (0.0, 0, 0.62)
    cb = caixa(_id("carB"), (0, 0, 0), (1.25, 0.98, 0.52), (0.75, 0.90, 1.0, 1), unico="carB"); filho(r, cb); cb.location = (-0.15, 0, 1.06)
    for x in (-0.75, 0.75):
        rd = cilindro(_id("roda"), (0, 0, 0), 0.3, 1.2, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(r, rd); rd.location = (x, 0, 0.3)
    fr = caixa(_id("farol"), (0, 0, 0), (0.06, 0.8, 0.14), (1.0, 0.95, 0.6, 1), unico="farol"); filho(r, fr); fr.location = (1.21, 0, 0.62); brilha(fr, 2)
    for dy, cc in ((-0.22, VERMELHO), (0.22, AZUL)):
        g = caixa(_id("gir"), (0, 0, 0), (0.3, 0.38, 0.18), cc, unico="gir" + str(cc[0])); filho(r, g); g.location = (-0.15, dy, 1.41); brilha(g, 4)
    # olhos arregalados no para-brisa (carro de desenho assustado)
    for dy in (-0.24, 0.24):
        b = esfera(_id("cOl"), (0, 0, 0), 0.2, BRANCO, sub=3, unico="cOl"); filho(r, b); b.location = (0.48, dy, 1.08); b.scale = (0.4, 1, 1.3); liso(b)
        p = esfera(_id("cPu"), (0, 0, 0), 0.08, ESCURO, sub=2, unico="cPu"); filho(r, p); p.location = (0.56, dy, 1.12); liso(p)
    return r

def tanque(nome, loc, s=1.0):
    """Tanque genérico de desenho (sem insígnia). Frente = +X local."""
    r = vazio(nome, loc); r.scale = (s,) * 3
    partes = []
    def add(ob, l): filho(r, ob); ob.location = l; partes.append(ob); return ob
    add(caixa(_id("tqC"), (0, 0, 0), (4.4, 2.4, 0.9), OLIVA, unico="tqC"), (0, 0, 0.95))
    add(caixa(_id("tqF"), (0, 0, 0), (0.9, 2.3, 0.5), OLIVA2, unico="tqF"), (2.25, 0, 0.75)).rotation_euler = (0, math.radians(-30), 0)
    for y in (-1.35, 1.35):
        add(caixa(_id("tqE"), (0, 0, 0), (4.8, 0.6, 0.9), ESCURO, unico="tqE"), (0, y, 0.5))
        for k in range(5):
            rd = cilindro(_id("tqR"), (0, 0, 0), 0.34, 0.66, (0.30, 0.30, 0.32, 1), seg=14, unico="tqR"); rd.rotation_euler = (math.radians(90), 0, 0)
            add(rd, (-1.8 + k * 0.9, y, 0.45))
    tor = add(caixa(_id("tqT"), (0, 0, 0), (2.2, 1.8, 0.8), OLIVA, unico="tqC"), (-0.2, 0, 1.8)); liso(tor)
    add(cilindro(_id("tqEs"), (0, 0, 0), 0.4, 0.3, OLIVA2, seg=16, unico="tqF"), (-0.6, 0.4, 2.3))
    can = cilindro(_id("tqCa"), (0, 0, 0), 0.15, 3.4, OLIVA2, seg=12, unico="tqF"); can.rotation_euler = (0, math.radians(90), 0)
    add(can, (2.3, 0, 1.85))
    return r, partes

def controle(nome, loc, s=1.0):
    c = caixa(nome, loc, (1.2 * s, 0.35 * s, 0.5 * s), (0.12, 0.13, 0.18, 1)); liso(c)
    for dx in (-0.5, 0.5):
        g = esfera(_id("pega"), (0, 0, 0), 0.3 * s, (0.12, 0.13, 0.18, 1), sub=2); filho(c, g); g.location = (dx * s, 0, -0.2 * s); liso(g)
    # contorno neon do controle (azul elétrico em cima, magenta embaixo)
    for z, cc in ((0.24, CIANO), (-0.24, MAGENTA)):
        n = caixa(_id("neon"), (0, 0, 0), (1.18 * s, 0.03 * s, 0.035 * s), cc, unico="neon" + str(cc[0])); filho(c, n); n.location = (0, -0.18 * s, z * s); brilha(n, 6)
    for dx, cc in ((-0.6, CIANO), (0.6, MAGENTA)):
        n = caixa(_id("neon"), (0, 0, 0), (0.035 * s, 0.03 * s, 0.45 * s), cc, unico="neon" + str(cc[0])); filho(c, n); n.location = (dx * s, -0.18 * s, 0); brilha(n, 6)
    for k, cc in enumerate((VERMELHO, (0.2, 0.9, 0.4, 1), AZUL, (1, 0.8, 0.1, 1))):
        b = esfera(_id("botC"), (0, 0, 0), 0.06 * s, cc, sub=1); filho(c, b); brilha(b, 3)
        b.location = ((0.32 + (0.09 if k == 1 else -0.09 if k == 3 else 0)) * s, -0.19 * s, (0.05 + (0.09 if k == 0 else -0.09 if k == 2 else 0)) * s)
    for dx in (-0.3, 0.12):
        a = cilindro(_id("stick"), (0, 0, 0), 0.08 * s, 0.08 * s, (0.4, 0.42, 0.48, 1), seg=10); filho(c, a); a.location = (dx * s, -0.2 * s, -0.08 * s); a.rotation_euler = (math.radians(90), 0, 0)
    return c

def faiscas(centro, n=26, r0=0.35, r1=1.6, seed=7):
    """Raios curtos saindo do controle (azul elétrico e magenta)."""
    rnd = random.Random(seed)
    for k in range(n):
        cc = CIANO if k % 2 == 0 else MAGENTA
        ang = rnd.uniform(0, 2 * math.pi); el = rnd.uniform(-0.7, 0.25)
        dvec = Vector((math.cos(ang) * math.cos(el), -abs(math.sin(ang)) * 0.4 * math.cos(el), math.sin(el))).normalized()
        L = rnd.uniform(0.15, 0.36); dist = rnd.uniform(r0, r1)
        p = Vector(centro) + dvec * dist
        sp = caixa(_id("fai"), tuple(p), (L, 0.035, 0.035), cc, unico="fai" + str(cc[0]))
        sp.rotation_mode = "QUATERNION"; sp.rotation_quaternion = dvec.to_track_quat("X", "Z")
        brilha(sp, 8); WIRE.append(sp)
        if k % 3 == 0:   # pontinha de faísca
            e = esfera(_id("faiP"), tuple(p + dvec * L * 0.6), 0.06, cc, sub=1, unico="fai" + str(cc[0])); WIRE.append(e)

def blocos_glitch(centro, raio, n, seed, tam=(0.15, 0.6)):
    rnd = random.Random(seed)
    for k in range(n):
        cc = [CIANO, MAGENTA, (0.6, 0.9, 1.0, 1)][k % 3]
        p = (centro[0] + rnd.uniform(-raio[0], raio[0]), centro[1] + rnd.uniform(-raio[1], raio[1]), centro[2] + rnd.uniform(-raio[2], raio[2]))
        t = rnd.uniform(*tam)
        b = caixa(_id("gl"), p, (t, t, t), cc, unico="gl" + str(cc[0])); brilha(b, 3.5); WIRE.append(b)

# ---------------------------------------------------------------- cenário: rua de Miami ao pôr do sol
caixa("asfalto", (0, 12, -0.05), (80, 50, 0.1), ASFALTO)
caixa("calcadaF", (0, 18.5, 0.08), (80, 4, 0.16), CALCADA)
for k in range(14):   # faixas da rua
    caixa(_id("faixa"), (-30 + k * 5, 10, 0.01), (2.4, 0.25, 0.02), (1.0, 0.85, 0.2, 1), unico="faixa")
cores = [(ROSA, TURQ), (TURQ, ROSA), (CREME, TURQ), (PESSEGO, (0.35, 0.75, 0.95, 1)), (TURQ, CREME), ((0.75, 0.6, 0.95, 1), CREME), (CREME, ROSA), (TURQ, ROSA), ((0.75, 0.6, 0.95, 1), TURQ)]
for k in range(9):
    x = -30 + k * 7.5
    h = [4, 5, 4, 6, 10, 8, 12, 10, 13][k]
    c, fx = cores[k % len(cores)]
    pr = predio_miami(_id("pred"), (x, 23 + (k % 2) * 2), (6, 4, h), c, fx)
    # lado esquerdo do mundo "virando malha": prédios à esquerda viram wireframe azul
    if x < -12: em_wire(pr, CIANO, 0.06)
    elif x < -5:   # meio a meio: base sólida, topo em wireframe
        topo = predio_miami(_id("predW"), (x, 23 + (k % 2) * 2), (6.02, 4.02, h + 3), c, fx); em_wire(topo, CIANO, 0.06)
        pr.scale.z = 0.55; pr.location.z = h * 0.55 / 2
for k, x in enumerate((-24, -15, -7, 2, 9, 16, 24)):
    pm = palmeira(_id("palm"), (x, 20.5, 0), 1.25 + 0.15 * (k % 3))
    if x < -12: em_wire(pm, CIANO, 0.05)
# chão da rua da esquerda virando grade digital
for i in range(11):
    a = caixa(_id("gridX"), (-20 + i * 1.6, 11, 0.03), (0.05, 20, 0.04), CIANO, unico="grid"); WIRE.append(a)
for j in range(12):
    a = caixa(_id("gridY"), (-12.5, 1 + j * 1.6, 0.03), (16 - j * 0.6, 0.05, 0.04), CIANO, unico="grid"); WIRE.append(a)
BRILHO[mat(CIANO, "grid")] = 1.2
# sol enorme no horizonte
sol_disco = esfera("solDisco", (6, 70, 12), 9, (1.0, 0.75, 0.35, 1), sub=4); brilha(sol_disco, 3); WIRE.append(sol_disco)

# ---------------------------------------------------------------- tanque se materializando + viaturas assustadas
if VAR == "A":
    TQ = (-2.8, 4.4, 1.25); TQ_ROT = (math.radians(-8), math.radians(10), math.radians(-30)); TQ_S = 0.78
    CARROS = [((-4.0, 2.4, 0), 35, 0.75, 14), ((-1.1, 2.9, 0), 150, 0.75, -10), ((-6.5, 6.5, 0), -40, 0.8, 8)]
else:
    TQ = (-2.5, 5.4, 1.15); TQ_ROT = (math.radians(-8), math.radians(10), math.radians(-60)); TQ_S = 0.8
    CARROS = [((-3.6, 2.6, 0), 140, 0.75, -12), ((-0.9, 3.4, 0), 20, 0.75, 10), ((-6.2, 5.5, 0), -60, 0.8, 0)]
tq, partes = tanque("tanque", TQ, TQ_S); tq.rotation_euler = TQ_ROT
# tanque "carregando": frente sólida; a traseira ainda é só malha azul; fatia magenta deslocada (glitch de cor)
tqw, pw = tanque("tanqueWire", TQ, TQ_S * 1.02); tqw.rotation_euler = TQ_ROT
for ob in pw:
    if ob.location.x > -0.3: ob.hide_render = True
em_wire(tqw, CIANO, 0.045, 4)
tqm, pm_ = tanque("tanqueMag", (TQ[0], TQ[1], TQ[2] + 0.25), TQ_S * 1.01); tqm.rotation_euler = TQ_ROT
for ob in pm_:
    if ob.location.z < 1.6: ob.hide_render = True    # só torre e canhão, deslocados para cima
em_wire(tqm, MAGENTA, 0.03, 4)
for ob in partes:   # peças de trás ainda não "carregaram"
    if ob.location.x < -1.0 and ob.location.z < 1.0: ob.hide_render = True
brilha(tq, 0.45)
blocos_glitch(TQ, (3.2, 1.6, 1.6), 45, 3, (0.1, 0.45))
blocos_glitch((TQ[0], TQ[1], TQ[2] - 1.6), (2.6, 1.2, 0.6), 20, 4, (0.08, 0.25))
for (p, rz, s, tilt) in CARROS:
    cr = carrinho(_id("viat"), p, BRANCO, s); cr.rotation_euler = (math.radians(tilt), 0, math.radians(rz))
    if tilt: cr.location.z = 0.35

# ---------------------------------------------------------------- Pixel assustado com o controle
PX = (1.25, 0.0, 0) if VAR == "A" else (1.3, -0.6, 0)
P = pixel("pixel", PX, escala=1.08)
P["raiz"].rotation_euler = (0, 0, math.radians(-14 if VAR == "A" else -24))
def rot(ob, rx=0, ry=0, rz=0): ob.rotation_euler = (math.radians(rx), math.radians(ry), math.radians(rz))
rot(P["ombroE"], -55, 0, 30); rot(P["ombroD"], -55, 0, -30)
rot(P["cotoveloE"], -35, 0, 0); rot(P["cotoveloD"], -35, 0, 0)
rot(P["cabeca"], -10 if VAR == "A" else -8, 0 if VAR == "A" else 10, 0 if VAR == "A" else -14)   # cabeça um pouco para trás (susto)
rot(P["tronco"], -6, 0, 0)
ctl = controle("controle", (0, 0, 0), 0.75); filho(P["raiz"], ctl); ctl.location = (0, -1.05, 1.55); rot(ctl, 12, 0, 0)
# rosto de susto (só nesta cena): esconde o sorriso, põe boca em "O", olhos maiores com branco, sobrancelhas altas
pesc = P["cabeca"]
for o in list(pesc.children):
    n = o.name
    if n.startswith("boca"): o.hide_render = True
    elif n.startswith("olho"):
        o.scale = (1.35, 0.6, 1.55); o.location.y -= 0.03
        bco = esfera(_id("escl"), (0, 0, 0), 0.15, BRANCO, sub=3); filho(pesc, bco); bco.location = (o.location.x, -0.47, 0.63); bco.scale = (1.0, 0.45, 1.25); liso(bco)
        o.location.y = -0.55
    elif n.startswith("brilho"): o.location.y = -0.62; o.scale = (1.3,) * 3
    elif n.startswith("sobr"):
        o.location.z = 0.9; o.rotation_euler = (0, math.radians(14 if o.location.x < 0 else -14), 0)
bo = esfera("bocaO", (0, 0, 0), 0.12, (0.30, 0.05, 0.05, 1), sub=3); filho(pesc, bo); bo.location = (0, -0.53, 0.36); bo.scale = (0.85, 0.4, 1.15); liso(bo)
ln = esfera("lingua", (0, 0, 0), 0.06, (0.95, 0.40, 0.45, 1), sub=2); filho(pesc, ln); ln.location = (0, -0.565, 0.29); ln.scale = (1.1, 0.4, 0.6); liso(ln)
# faíscas do controle (posição no mundo)
bpy.context.view_layer.update()
cw = ctl.matrix_world.translation
faiscas(tuple(cw), n=18, r0=0.4, r1=1.0, seed=11 if VAR == "A" else 21)

# ---------------------------------------------------------------- câmera
cam, alvo, cam_key, plano = camera_cartoon(lens=30)
if VAR == "A":
    cam.location = (0.3, -5.2, 2.55); alvo.location = (0.3, 2.0, 2.6)
else:
    cam.location = (0.75, -4.9, 2.3); alvo.location = (0.75, 2.0, 2.75)

# ---------------------------------------------------------------- render
modo_cartoon(samples=48, res=(1280, 720), ceu=((0.22, 0.12, 0.45), (1.0, 0.58, 0.42)))
for o in WIRE:   # wireframe e faíscas: sem bevel e sem casca de contorno
    for md in list(o.modifiers):
        if md.type in ("BEVEL", "SOLIDIFY"): o.modifiers.remove(md)
for m, forca in BRILHO.items():
    b = m.node_tree.nodes.get("Principled BSDF")
    if b:
        b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value
        b.inputs["Emission Strength"].default_value = forca
# luz de pôr do sol (quente, baixa, de trás à esquerda) + luz do controle no rosto (azul e magenta)
sol = bpy.data.objects["sol"]; sol.data.color = (1.0, 0.85, 0.65); sol.data.energy = 2.4
sol.rotation_euler = (math.radians(65), 0, math.radians(-150))
rim = bpy.data.objects["contorno"]; rim.data.energy = 2.0; rim.data.color = (1.0, 0.65, 0.40)
for cor, dx in (((0.2, 0.7, 1.0), -0.5), ((1.0, 0.2, 0.85), 0.5)):
    ld = bpy.data.lights.new(_id("luzCtl"), "POINT"); ld.energy = 45; ld.color = cor; ld.shadow_soft_size = 0.4
    lo = bpy.data.objects.new(ld.name, ld); scn.collection.objects.link(lo); lo.location = (cw.x + dx, cw.y - 0.5, cw.z + 0.2)
lg = bpy.data.lights.new("luzTanque", "POINT"); lg.energy = 2500; lg.color = (0.2, 0.7, 1.0); lg.shadow_soft_size = 2
lo = bpy.data.objects.new("luzTanque", lg); scn.collection.objects.link(lo); lo.location = (TQ[0], TQ[1] - 3, TQ[2] - 1)
cam.data.dof.use_dof = True; cam.data.dof.focus_object = None
cam.data.dof.focus_distance = (Vector(PX) + Vector((0, 0, 2.6)) - cam.location).length
cam.data.dof.aperture_fstop = 6.0
gl = scn.node_tree.nodes.get("Glare")
if gl: gl.threshold = 0.9; gl.mix = -0.55; gl.size = 8
try:
    scn.eevee.use_bloom = True
except Exception: pass
scn.view_settings.exposure = -0.35
scn.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.7
from bpy_extras.object_utils import world_to_camera_view
bpy.context.view_layer.update()
for nome, p in (("tanque", TQ), ("cabeca", Vector(PX) + Vector((0, 0, 2.6))), ("pes", PX), ("controle", tuple(cw))):
    v = world_to_camera_view(scn, cam, Vector(p)); print("PROJ", nome, round(v.x, 2), round(1 - v.y, 2))
scn.render.resolution_percentage = PCT
scn.render.image_settings.file_format = "PNG"
scn.render.filepath = SAIDA
bpy.ops.render.render(write_still=True)
print("OK", SAIDA)

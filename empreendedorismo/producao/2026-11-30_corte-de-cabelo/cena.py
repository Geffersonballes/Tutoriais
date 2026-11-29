"""Cena 3D — "Corte de R$ 40 na barbearia do bairro: quanto sobra?" (Negócio Peça por Peça).
Uso:
  blender -b -P cena.py -- quadros              (imprime FRAMES N)
  blender -b -P cena.py -- teste 3.0 15 ...     (quadros de teste em teste3d_<t>.png)
  blender -b -P cena.py -- render [ini fim [passo]]  (frames/ ou frames_previa/ com PREVIA=1; retoma de onde parou)
Seis zonas 3D, uma por cena: cadeira (gancho), maquininha, secador, dinheiro, relógio e tesoura/pente.
As cenas 2, 3 e 7 são fotos reais (o compor.py não usa o 3D nelas): a cena grava quadros pretos ali para não gastar render.
Perfil QUALIDADE=pc (motor/estudio3d.py) no render final do PC: reflexos com ray tracing, motion blur, bokeh e glare."""
import bpy, sys, os, json, math, re
A = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(A, "..", "..", "motor"))
import estudio3d as E
from mathutils import Vector

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["teste", "3"]
LEG = json.load(open(f"{A}/legendas.json", encoding="utf-8"))
NSEG = max(x["seg"] for x in LEG) + 1
INI = {k: min(x["s"] for x in LEG if x["seg"] == k) for k in range(NSEG)}
DUR = max(x["e"] for x in LEG) + 1.5
def norm(w): return re.sub(r"[^\wÀ-ÿ]", "", w.lower())
def tw(seg, p, n=0):
    h = [x["s"] for x in LEG if x["seg"] == seg and norm(x["w"]) == p]
    return h[min(n, len(h) - 1)] if h else INI[seg]
RES = tuple(int(v) for v in os.environ.get("RES", "1080x1920").split("x"))
PREVIA = os.environ.get("PREVIA") == "1"
PC = os.environ.get("QUALIDADE") == "pc"
T = lambda n: f"{A}/tex/{n}.png"
FOTO = (2, 3, 7)  # cenas com foto real

s = E.limpar(); s.frame_start = 1; s.frame_end = E.fr(DUR)
E.estudio(chave=900, recortes=500)

def luz(nome, loc, energia, cor, tam, alvo):
    l = bpy.data.lights.new(nome, "AREA"); l.energy = energia; l.color = cor; l.size = tam
    o = bpy.data.objects.new(nome, l); s.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(alvo) - o.location).to_track_quat("-Z", "Y").to_euler(); return o

def cilindro(nome, loc, r, h, m, rot=(0, 0, 0), pai=None, v=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot); o = E._ativo(); o.name = nome
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    md = o.modifiers.new("b", "BEVEL"); md.width = min(0.03, r / 4); md.segments = 3
    if pai: o.parent = pai
    return o

def anel(nome, loc, r, esp, m, rot=(0, 0, 0), pai=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=esp, location=loc, rotation=rot); o = E._ativo(); o.name = nome
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if pai: o.parent = pai
    return o

CROMO = E.mat("cromo", (205, 208, 214), 0.12, 1.0)
COURO = E.mat("couro", (112, 36, 30), 0.32)
PRETO = E.mat("preto_fosco", (22, 22, 25), 0.45)
MADEIRA = E.mat("madeira", (92, 60, 38), 0.28)
def bancada(nome, x, y=0.0, lado=9):
    E.plano(nome, (x, y, 0.003), (lado, lado), MADEIRA)
    luz(nome + "_chave", (x - 2.5, y - 4.5, 7), 700, (1, 0.93, 0.85), 5, (x, y, 0.5))
    luz(nome + "_ambar", (x - 5, y + 4, 2.5), 450, (1.0, 0.66, 0.3), 3, (x, y, 0.8))
    luz(nome + "_verde", (x + 5, y + 4, 2.5), 300, (0.35, 1.0, 0.6), 3, (x, y, 0.8))

# ---------- zona 0: cadeira de barbeiro vazia (gancho) ----------
E.plano("piso", (0, 0, 0.003), (14, 14), E.mat("piso", (255, 255, 255), 0.22, img=T("piso")))
c0 = E.vazio("cadeira")
cilindro("c_base", (0, 0, 0.06), 0.95, 0.12, CROMO, pai=c0)
cilindro("c_coluna", (0, 0, 0.55), 0.16, 0.9, CROMO, pai=c0)
E.caixa("c_assento", (0, 0, 1.15), (1.45, 1.4, 0.36), COURO, 0.14, c0)
enc = E.caixa("c_encosto", (0, 0.62, 2.05), (1.45, 0.32, 1.6), COURO, 0.14, c0); enc.rotation_euler[0] = math.radians(-10)
E.caixa("c_cabeca", (0, 0.78, 3.15), (0.8, 0.28, 0.42), COURO, 0.12, c0)
for sx in (-1, 1):
    E.caixa(f"c_braco{sx}", (sx * 0.86, -0.05, 1.62), (0.24, 1.3, 0.16), COURO, 0.07, c0)
    cilindro(f"c_braco_pe{sx}", (sx * 0.86, -0.35, 1.36), 0.05, 0.42, CROMO, pai=c0)
cilindro("c_apoio_pe", (0, -0.95, 0.5), 0.06, 1.3, CROMO, rot=(0, math.pi / 2, 0), pai=c0)
c0.rotation_euler[2] = math.radians(-18)
# espelho com fita de luz âmbar, bancada e frascos
ESP = E.mat("espelho", (70, 74, 80), 0.06, 1.0)
E.plano("espelho", (0, 3.1, 2.9), (4.2, 4.6), ESP).rotation_euler[0] = math.pi / 2
fita = E.mat("fita", (255, 190, 110)); bf = fita.node_tree.nodes["Principled BSDF"]
bf.inputs["Emission Color"].default_value = E.lin((255, 180, 100)); bf.inputs["Emission Strength"].default_value = 5
for nome, loc, dim in (("f_cima", (0, 3.05, 5.25), (4.4, 0.06, 0.08)), ("f_baixo", (0, 3.05, 0.55), (4.4, 0.06, 0.08)),
                       ("f_esq", (-2.2, 3.05, 2.9), (0.08, 0.06, 4.7)), ("f_dir", (2.2, 3.05, 2.9), (0.08, 0.06, 4.7))):
    E.caixa(nome, loc, dim, fita, 0.02)
E.caixa("parede", (0, 3.35, 3.5), (14, 0.2, 7), E.mat("parede", (30, 36, 34), 0.7), 0.0)
E.caixa("balcao", (0, 2.7, 1.55), (5.2, 0.7, 0.12), MADEIRA, 0.03)
for k, (x, r, h, cor) in enumerate(((-1.9, 0.14, 0.6, (40, 120, 90)), (-1.5, 0.11, 0.45, (200, 200, 205)), (1.6, 0.13, 0.55, (150, 90, 40)), (1.95, 0.1, 0.4, (30, 30, 34)))):
    cilindro(f"frasco{k}", (x, 2.65, 1.61 + h / 2), r, h, E.mat(f"frasco{k}", cor, 0.15, 0.0))
luz("z0_chave", (-2.5, -5, 7.5), 900, (1, 0.94, 0.86), 6, (0, 0.5, 1.2))
luz("z0_janela", (-6, -1, 4), 700, (1.0, 0.7, 0.35), 4, (0, 0.5, 1.4))
luz("z0_recorte", (4.5, 2.5, 4), 500, (0.4, 1.0, 0.65), 3, (0, 0.4, 1.6))

# ---------- zona 1: maquininha (débito e Pix) ----------
X1 = 14.0; bancada("b1", X1)
maq, tel = E.maquininha("maq", (X1, 0, 0), {k: T("maq_" + k) for k in ("inicio", "debito", "pix")}, math.radians(12))
E.mostrar_tela(tel, [(0, "inicio"), (tw(1, "débito") - 0.2, "debito"), (tw(1, "pix") - 0.2, "pix")], DUR + 1)
cart = E.cartao("cartao", (X1 + 0.3, 1.3, 3.4), T("cartao"))
c_alto, c_baixo = (X1 + 0.3, 1.3, 3.4), (X1 + 0.1, 0.75, 0.75)
t_d = tw(1, "débito")
for t, p, rx in ((t_d - 0.6, c_alto, 0.5), (t_d + 0.5, c_baixo, 0.15), (t_d + 2.2, c_baixo, 0.15), (t_d + 3.2, c_alto, 0.5)):
    for i in range(3): E.key(cart, "location", t, p[i], i)
    E.key(cart, "rotation_euler", t, rx, 0)
E.visivel(cart, [(INI[1], t_d + 3.3)])
m1 = E.moeda("moeda_taxa", (X1 + 1.6, -1.4, 0.6), 0.32)  # os R$ 0,56 saindo da maquininha
t_c = tw(1, "cinquenta")
E.key(m1, "location", t_c - 0.1, 0.6, 2); E.key(m1, "location", t_c + 0.5, 2.2, 2); E.key(m1, "location", t_c + 1.0, 0.05, 2, "BOUNCE")
E.key(m1, "location", t_c - 0.1, X1 + 0.6, 0); E.key(m1, "location", t_c + 1.0, X1 + 2.0, 0)
E.key(m1, "rotation_euler", t_c - 0.1, 0, 0); E.key(m1, "rotation_euler", t_c + 1.0, math.radians(720), 0)
E.visivel(m1, [(t_c - 0.1, INI[2])])

# ---------- zona 4: secador (luz) ----------
X4 = 28.0; bancada("b4", X4)
sec = E.vazio("secador", (X4, 0, 0))
cilindro("s_corpo", (0, 0, 1.25), 0.55, 2.0, PRETO, rot=(0, math.pi / 2, 0), pai=sec)
cilindro("s_bico", (1.3, 0, 1.25), 0.36, 0.7, PRETO, rot=(0, math.pi / 2, 0), pai=sec)
anel("s_aro", (1.66, 0, 1.25), 0.33, 0.04, CROMO, rot=(0, math.pi / 2, 0), pai=sec)
cal = E.mat("calor", (255, 120, 40)); bc = cal.node_tree.nodes["Principled BSDF"]
bc.inputs["Emission Color"].default_value = E.lin((255, 110, 30))
cilindro("s_calor", (1.68, 0, 1.25), 0.28, 0.03, cal, rot=(0, math.pi / 2, 0), pai=sec)
cilindro("s_grade", (-1.02, 0, 1.25), 0.45, 0.05, CROMO, rot=(0, math.pi / 2, 0), pai=sec)
cabo = E.caixa("s_cabo", (-0.25, 0, 0.45), (0.42, 0.5, 1.3), PRETO, 0.15, sec); cabo.rotation_euler[1] = math.radians(-14)
E.caixa("s_botao", (-0.1, -0.26, 0.8), (0.14, 0.04, 0.24), E.mat("botao", (43, 213, 118), 0.4), 0.02, sec)
sec.rotation_euler[2] = math.radians(-140)
t_luz = tw(4, "luz")
bc.inputs["Emission Strength"].default_value = 0.0
for t, v in ((INI[4], 0.0), (t_luz - 0.2, 0.0), (t_luz + 0.6, 9.0), (DUR, 9.0)):
    bc.inputs["Emission Strength"].default_value = v; bc.inputs["Emission Strength"].keyframe_insert("default_value", frame=E.fr(t))
E.key(sec, "rotation_euler", INI[4], math.radians(-148), 2); E.key(sec, "rotation_euler", INI[5], math.radians(-128), 2)

# ---------- zona 5: dinheiro empilhando R$ 29,40 ----------
X5 = -14.0; bancada("b5", X5)
for k in range(4):  # 4 notas (20 + 5 + 2 + 2) caindo uma sobre a outra
    n = E.nota(f"nota{k}", (X5, 0, 3.5), T("nota_" + ("20", "5", "2", "2")[k])); t0 = INI[5] + 0.25 + 0.3 * k
    E.key(n, "location", t0, 4.0, 2); E.key(n, "location", t0 + 0.45, 0.06 + 0.03 * k, 2, "BOUNCE")
    E.key(n, "rotation_euler", t0, math.radians(40 + 15 * k), 2); E.key(n, "rotation_euler", t0 + 0.45, math.radians(6 * k - 8), 2)
    E.key(n, "location", t0, X5 + 0.5 - 0.3 * k, 0); E.key(n, "location", t0 + 0.45, X5 + 0.08 * k, 0)
    E.visivel(n, [(t0, INI[6])])
for k in range(3):  # moedas dos 40 centavos
    m = E.moeda(f"m40_{k}", (X5 + 1.9 + 0.75 * k, -0.9, 0.05), 0.3); t0 = INI[5] + 1.5 + 0.25 * k
    E.key(m, "location", t0, 3.0, 2); E.key(m, "location", t0 + 0.4, 0.05, 2, "BOUNCE")
    E.visivel(m, [(t0, INI[6])])

# ---------- zona 6: relógio de parede (as horas de porta aberta) ----------
X6 = -28.0
E.caixa("parede6", (X6, 0.6, 3.5), (12, 0.2, 7), E.mat("parede6", (26, 44, 38), 0.65), 0.0)
rel = E.vazio("relogio", (X6, 0.3, 2.8))
cilindro("r_aro", (0, 0, 0), 1.85, 0.3, E.mat("aro", (40, 40, 44), 0.25, 0.8), rot=(math.pi / 2, 0, 0), pai=rel)
face = E.plano("r_face", (0, -0.16, 0), (3.3, 3.3), E.mat("r_face", (255, 255, 255), 0.5, img=T("relogio"), emis=0.25, alpha=True), rel)
face.rotation_euler[0] = math.pi / 2
ponteiros = []
for nome, comp, larg, cor in (("r_hora", 0.9, 0.12, (25, 25, 28)), ("r_min", 1.35, 0.08, (25, 25, 28)), ("r_seg", 1.45, 0.03, (220, 60, 50))):
    piv = E.vazio(nome + "_piv", (0, -0.2, 0)); piv.parent = rel
    E.caixa(nome, (0, 0, comp / 2 - 0.15), (larg, 0.03, comp), E.mat(nome, cor, 0.4), 0.0, piv); ponteiros.append(piv)
cilindro("r_centro", (0, -0.22, 0), 0.1, 0.05, CROMO, rot=(math.pi / 2, 0, 0), pai=rel)
for piv, voltas in zip(ponteiros, (0.75, 9, 40)):  # o tempo passa rápido durante a cena 6
    E.key(piv, "rotation_euler", INI[6], 0.0, 1); E.key(piv, "rotation_euler", INI[7], math.radians(360 * voltas), 1, "LINEAR")
luz("z6_chave", (X6 - 2, -6, 5), 700, (1, 0.94, 0.86), 5, (X6, 0.3, 2.8))
luz("z6_ambar", (X6 + 4, -2, 6), 400, (1.0, 0.7, 0.35), 3, (X6, 0.3, 2.8))

# ---------- zona 8: tesoura e pente girando (chamada) ----------
Y8 = 18.0; bancada("b8", 0.0, Y8)
luz("z8_topo", (0, Y8 - 2, 6), 900, (1, 0.95, 0.88), 4, (0.6, Y8, 1.2))
tes = E.vazio("tesoura", (-0.6, Y8, 1.6)); tes.rotation_euler[0] = math.radians(55)
for sx, ang in ((1, 14), (-1, -14)):
    lado = E.vazio(f"t_lado{sx}"); lado.parent = tes; lado.rotation_euler[2] = math.radians(ang)
    E.caixa(f"t_lam{sx}", (0, 0.9, 0), (0.14, 1.9, 0.05), CROMO, 0.03, lado)
    E.caixa(f"t_haste{sx}", (sx * 0.05, -0.45, 0), (0.12, 0.7, 0.06), CROMO, 0.03, lado)
    anel(f"t_aro{sx}", (sx * 0.12, -1.05, 0), 0.32, 0.06, E.mat("aro_tes", (30, 30, 34), 0.3, 0.6), pai=lado)
cilindro("t_pino", (0, 0, 0.04), 0.07, 0.1, CROMO, pai=tes)
pen = E.vazio("pente", (1.2, Y8 + 0.3, 1.3))
E.caixa("p_dorso", (0, 0, 0.3), (2.6, 0.12, 0.28), PRETO, 0.03, pen)
for k in range(22): E.caixa(f"p_dente{k}", (-1.2 + k * 0.114, 0, -0.08), (0.05, 0.1, 0.5), PRETO, 0.0, pen)
pen.rotation_euler = (0, 0, math.radians(-12))
for ob, z0, fase in ((tes, 1.6, 0), (pen, 1.3, 0.8)):
    E.key(ob, "rotation_euler", INI[8], math.radians(-30), 2); E.key(ob, "rotation_euler", DUR, math.radians(60), 2, "LINEAR")
    for i, t in enumerate([INI[8] + j for j in range(0, 9, 2)]):
        E.key(ob, "location", t + fase, z0 + (0.15 if i % 2 else -0.05), 2)

# ---------- câmera: um plano por cena ----------
cam, alvo = E.camera(40)
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.2
foco = E.vazio("foco"); cam.data.dof.focus_object = foco
def plano(t0, t1, p0, m0, p1, m1, f=None):
    E.plano_camera(cam, alvo, t0, p0, m0); E.plano_camera(cam, alvo, t1, p1, m1)
    for t, ff in ((t0, f or m0), (t1, f or m1)):
        for i in range(3): E.key(foco, "location", t, ff[i], i)
plano(0, INI[1] - 0.3, (2.4, -6.0, 3.0), (0, 0.4, 1.9), (1.5, -4.8, 2.6), (0, 0.4, 1.9))
plano(INI[1], INI[2] - 0.3, (X1 + 1.8, -4.4, 4.6), (X1, 0.3, 0.4), (X1 + 0.9, -3.7, 3.9), (X1, 0.4, 0.4))
plano(INI[2], INI[4] - 0.3, (2.6, -6.6, 3.4), (0, 0.3, 1.5), (2.6, -6.6, 3.4), (0, 0.3, 1.5))   # foto (sem 3D)
plano(INI[4], INI[5] - 0.3, (X4 - 3.4, -5.8, 3.0), (X4 - 0.5, -0.4, 1.1), (X4 - 2.6, -5.0, 2.6), (X4 - 0.5, -0.4, 1.15))
plano(INI[5], INI[6] - 0.3, (X5 + 1.0, -4.2, 5.4), (X5 + 0.6, 0, 0.2), (X5 + 0.4, -3.4, 4.4), (X5 + 0.6, 0, 0.2))
plano(INI[6], INI[7] - 0.3, (X6 + 1.4, -8.6, 2.4), (X6, 0.3, 2.9), (X6 - 0.3, -7.2, 2.7), (X6, 0.3, 2.9))
plano(INI[7], INI[8] - 0.3, (2.6, -6.6, 3.4), (0, 0.3, 1.5), (2.6, -6.6, 3.4), (0, 0.3, 1.5))   # foto (sem 3D)
plano(INI[8], DUR, (1.6, Y8 - 6.8, 4.2), (0.4, Y8, 1.4), (-0.4, Y8 - 6.0, 3.8), (0.4, Y8, 1.4))
for ob in (cam, alvo, foco):
    for fc in E._fcurves(ob):
        for i, kp in enumerate(fc.keyframe_points):
            if i % 2 == 1: kp.interpolation = "CONSTANT"
if PC:  # neblina leve: dá volume às luzes no render final
    vol = bpy.data.materials.new("neblina"); vol.use_nodes = True; nt = vol.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"]); pv = nt.nodes.new("ShaderNodeVolumePrincipled"); pv.inputs["Density"].default_value = 0.006
    nt.links.new(pv.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 4, 4)); cubo = E._ativo(); cubo.scale = (100, 60, 9); cubo.data.materials.append(vol)

def pular_fotos(pasta, ini, fim, passo):
    """Quadros das cenas de foto: grava PNG preto (o compor não usa o 3D ali)."""
    os.makedirs(pasta, exist_ok=True); w, h = RES
    img = bpy.data.images.new("preto", w, h); img.pixels = [0.0, 0.0, 0.0, 1.0] * (w * h)
    img.file_format = "PNG"
    for k in FOTO:
        a, b = E.fr(INI[k]) + 3, E.fr(INI[k + 1]) - 3
        for f in range(max(a, ini), min(b, fim) + 1):
            if (f - ini) % passo: continue
            out = os.path.join(pasta, f"{f:05d}.png")
            if not os.path.exists(out): img.filepath_raw = out; img.save()

if ARGS[0] == "quadros": print("FRAMES", s.frame_end); sys.exit(0)
if ARGS[0] == "teste":
    E.config_render(amostras=int(os.environ.get("AMOSTRAS", "16")), res=RES)
    for t in ARGS[1:]:
        s.frame_set(E.fr(float(t))); s.render.filepath = f"{A}/teste3d_{t}.png"; bpy.ops.render.render(write_still=True)
else:
    E.config_render(amostras=int(os.environ.get("AMOSTRAS", "24")), res=RES)
    pasta = f"{A}/frames_previa" if PREVIA else f"{A}/frames"
    ini = int(ARGS[1]) if len(ARGS) > 1 else 1; fim = int(ARGS[2]) if len(ARGS) > 2 else s.frame_end
    passo = int(ARGS[3]) if len(ARGS) > 3 else (2 if PREVIA else 1)
    pular_fotos(pasta, ini, fim, passo)
    E.renderizar(pasta, ini, fim, passo)

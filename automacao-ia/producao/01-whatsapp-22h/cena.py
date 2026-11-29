"""Cena 3D — Automação Peça por Peça 01: cliente mandou mensagem às 22h. Uso:
  blender -b -P cena.py -- teste 1.5 20 30 ...   (quadros de teste em teste3d_<t>.png)
  blender -b -P cena.py -- render [ini fim]      (quadros em frames/, retoma de onde parou)
No PC do dono: QUALIDADE=pc (ray tracing, reflexos, motion blur, 64 amostras). Prévia: RES=540x960 PREVIA=1."""
import bpy, sys, os, json, math, re
A = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(A, "..", "..", "..", "empreendedorismo", "motor"))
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

s = E.limpar(); s.frame_start = 1; s.frame_end = E.fr(DUR)

# ---------- ambiente: mesa laqueada preta, luz de noite (âmbar) e de automação (verde) ----------
bpy.ops.mesh.primitive_plane_add(size=80); mesa = bpy.context.object; mesa.name = "mesa"
mesa.data.materials.append(E.mat("mesa", (8, 9, 11), 0.16))
def area(nome, loc, energia, cor, tam, alvo=(0, 0, 0.3)):
    l = bpy.data.lights.new(nome, "AREA"); l.energy = energia; l.color = cor; l.size = tam
    o = bpy.data.objects.new(nome, l); s.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(alvo) - o.location).to_track_quat("-Z", "Y").to_euler(); return o
area("chave", (-3, -2, 9), 600, (1.0, 0.92, 0.82), 8)
area("ambar", (-7, 4, 3), 900, (1.0, 0.62, 0.22), 3)
verde = area("verde", (7, 4, 3), 600, (0.3, 1.0, 0.6), 3)
s.world = bpy.data.worlds.new("W"); s.world.use_nodes = True; wn = s.world.node_tree
wn.nodes["Background"].inputs[0].default_value = (0.004, 0.005, 0.008, 1)
if PC:  # neblina leve: deixa ver os feixes de luz
    v = wn.nodes.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value = 0.012
    wn.links.new(v.outputs[0], wn.nodes["World Output"].inputs["Volume"])
# luz verde acende quando a automação começa a funcionar
E.key(verde.data, "energy", 0, 120); E.key(verde.data, "energy", INI[3] - 0.5, 120); E.key(verde.data, "energy", tw(3, "responde", 1), 900)

# ---------- objetos ----------
cel, telas = E.celular("cel", (0, 0, 0), {k: T("cel_" + k) for k in ("noite", "visto", "resposta")}, math.radians(-14))
E.mostrar_tela(telas, [(0, "noite"), (INI[2] - 0.2, "visto"), (INI[3], "noite"), (tw(4, "exemplo"), "resposta")], DUR + 1)
# vidro de verdade na frente da tela
vid = E.mat("vidro_cel", (255, 255, 255), 0.02)
b = vid.node_tree.nodes["Principled BSDF"]; b.inputs["Coat Weight"].default_value = 1.0; b.inputs["Alpha"].default_value = 0.08
for k, v in (("surface_render_method", "BLENDED"), ("use_raytrace_refraction", False), ("use_transparency_overlap", False)):
    try: setattr(vid, k, v)
    except Exception: pass
E.plano("cel_vidro", (0, 0, 0.175), (1.6, 3.25), vid, cel)
# notebook de alumínio atrás, com o painel da automação
alu = E.mat("aluminio", (165, 170, 178), 0.28, 1.0)
note = E.vazio("note", (2.6, 5.6, 0)); note.rotation_euler[2] = math.radians(-22)
E.caixa("note_base", (0, 0, 0.06), (5.2, 3.4, 0.12), alu, 0.06, note)
E.caixa("note_teclado", (0, 0.25, 0.125), (4.6, 1.6, 0.01), E.mat("teclado", (20, 21, 24), 0.5), 0.0, note)
tampa = E.vazio("note_tampa", (0, 1.7, 0.12)); tampa.parent = note; tampa.rotation_euler[0] = math.radians(100)
E.caixa("note_lid", (0, 1.65, 0.0), (5.2, 3.3, 0.08), alu, 0.05, tampa)
p = E.plano("note_tela", (0, 1.65, 0.045), (4.9, 3.06), E.mat("note_tela", (255, 255, 255), img=T("note_fluxo"), emis=1.6), tampa)
p.rotation_euler[0] = 0
# caneca de cerâmica (conforto de quem trabalha à noite)
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.55, depth=1.1, location=(-2.6, 1.6, 0.55)); cn = bpy.context.object
cn.data.materials.append(E.mat("caneca", (225, 222, 215), 0.2)); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(major_radius=0.32, minor_radius=0.07, location=(-3.2, 1.6, 0.6), rotation=(math.pi / 2, 0, 0)); al = bpy.context.object
al.data.materials.append(E.mat("caneca", (225, 222, 215), 0.2)); bpy.ops.object.shade_smooth()

# ---------- as 5 peças da automação, em fila (vertical na tela), numa bancada à frente ----------
PY = -14.0; XS = [PY + 1.65 * k for k in range(5)]  # posição y de cada peça
area("bancada", (-3.5, PY - 1, 8), 500, (1.0, 0.95, 0.9), 7, (0, PY + 3, 0))
NOMES = ["whats", "ia", "planilha", "resposta", "sino"]
T_PECA = [tw(3, "whatsapp"), tw(3, "inteligência"), tw(3, "confere"), tw(3, "responde", 1), tw(4, "avisa")]
CORES = [(37, 211, 102), (170, 120, 255), (60, 200, 120), (80, 170, 255), (255, 197, 61)]
corpo = E.mat("peca", (22, 26, 32), 0.18, 0.3)
encaixe = E.mat("encaixe", (30, 34, 40), 0.35, 0.5); borda = E.mat("encaixe_borda", (70, 78, 88), 0.3, 0.8)
for k, x in enumerate(XS):  # base com 5 encaixes esperando as peças
    E.caixa(f"enc_b{k}", (0, x, 0.02), (1.5, 1.5, 0.04), borda, 0.12)
    E.caixa(f"enc_{k}", (0, x, 0.03), (1.36, 1.36, 0.05), encaixe, 0.1)
for k, (x, nome, t0, cor) in enumerate(zip(XS, NOMES, T_PECA, CORES)):
    r = E.vazio("p_" + nome, (0, x, 6.0))
    E.caixa(f"p_{nome}_c", (0, 0, 0.3), (1.25, 1.25, 0.6), corpo, 0.16, r)
    E.plano(f"p_{nome}_f", (0, 0, 0.605), (1.05, 1.05), E.mat("pf_" + nome, (255, 255, 255), img=T("peca_" + nome), emis=1.8), r)
    # cai girando e encaixa com um quique curto
    t_in = t0 - 0.55
    E.key(r, "location", t_in, 6.0, 2); E.key(r, "location", t0, 0.0, 2, "BOUNCE")
    E.key(r, "rotation_euler", t_in, math.radians(-160), 2); E.key(r, "rotation_euler", t0, 0.0, 2)
    E.visivel(r, [(t_in, DUR + 1)])
    if k:  # trilho entre a peça anterior e esta: acende em verde quando a peça encaixa
        xm = (XS[k - 1] + x) / 2
        apag = E.caixa(f"trilho_off{k}", (0, xm, 0.12), (0.22, 0.4, 0.12), E.mat("trilho_off", (40, 44, 50), 0.4), 0.04)
        acesa = E.caixa(f"trilho_on{k}", (0, xm, 0.12), (0.22, 0.4, 0.12), E.mat("trilho_on", (43, 213, 118), 0.3, emis=0), 0.04)
        mo = E.mat("trilho_on", (43, 213, 118)); bn = mo.node_tree.nodes["Principled BSDF"]
        bn.inputs["Emission Color"].default_value = E.lin((43, 213, 118)); bn.inputs["Emission Strength"].default_value = 6
        t_on = tw(3, "responde", 1) + 0.15 + 0.12 * k if k < 4 else T_PECA[4] + 0.2
        E.visivel(apag, [(t0 - 0.1, t_on)]); E.visivel(acesa, [(t_on, DUR + 1)])

# ---------- câmera: um plano por cena ----------
cam, alvo = E.camera(46)
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.0
foco = E.vazio("foco", (0, 0, 0.2)); cam.data.dof.focus_object = foco
def plano(t0, t1, p0, m0, p1, m1, f0=None, f1=None):
    E.plano_camera(cam, alvo, t0, p0, m0); E.plano_camera(cam, alvo, t1, p1, m1)
    for t, f in ((t0, f0 or m0), (t1, f1 or m1)):
        for i in range(3): E.key(foco, "location", t, f[i], i)
# 0: gancho — celular aceso na mesa, notebook desfocado atrás, empurra devagar
plano(0, INI[1] - 0.4, (1.6, -5.2, 3.4), (0, 0.6, 0.2), (1.0, -4.2, 2.8), (0, 0.4, 0.2))
# 1: espera — lateral baixa, rodando em volta do celular
plano(INI[1], INI[2] - 0.4, (-4.0, -2.6, 1.6), (0, 0.2, 0.2), (-3.0, -3.8, 1.8), (0, 0.2, 0.2))
# 2: ninguém respondeu — de cima, tela do chat sem resposta
plano(INI[2], INI[3] - 0.4, (0.4, -1.2, 6.2), (0, 0.0, 0.0), (0.2, -0.9, 5.4), (0, 0.0, 0.0))
# 3: peças caindo na bancada — plano aberto que acompanha da esquerda para a direita
plano(INI[3], tw(4, "exemplo") - 0.4, (1.2, PY - 6.0, 8.2), (0, PY + 5.0, 0.0), (0.6, PY - 5.2, 7.6), (0, PY + 5.8, 0.0), (0, PY + 2.0, 0.3), (0, PY + 3.3, 0.3))
# 4: exemplo — volta ao celular, agora com a resposta
plano(tw(4, "exemplo"), INI[5] - 0.4, (0.9, -2.4, 4.6), (0, 0.1, 0.1), (0.5, -1.9, 4.0), (0, 0.1, 0.1))
# 5: chamada final — plano aberto: celular, notebook com o fluxo e a bancada acesa
plano(INI[5], DUR, (4.5, PY - 6.5, 10.5), (0, -6.0, 0.4), (3.2, PY - 7.5, 11.5), (0, -6.0, 0.4), (0, PY + 3.3, 0.3), (0, PY + 3.3, 0.3))
for ob in (cam, alvo, foco):  # cortes secos entre os planos
    for fc in E._fcurves(ob):
        for i, kp in enumerate(fc.keyframe_points):
            if i % 2 == 1: kp.interpolation = "CONSTANT"

if ARGS[0] == "quadros": print("FRAMES", s.frame_end); sys.exit(0)
if ARGS[0] == "teste":
    E.config_render(amostras=int(os.environ.get("AMOSTRAS", "16")), res=RES)
    for t in ARGS[1:]:
        s.frame_set(E.fr(float(t))); s.render.filepath = f"{A}/teste3d_{t}.png"; bpy.ops.render.render(write_still=True)
else:
    E.config_render(amostras=int(os.environ.get("AMOSTRAS", "24")), res=RES)
    if PREVIA: E.renderizar(f"{A}/frames_previa", int(ARGS[1]) if len(ARGS) > 1 else 1, int(ARGS[2]) if len(ARGS) > 2 else s.frame_end, int(ARGS[3]) if len(ARGS) > 3 else 2); sys.exit(0)
    ini = int(ARGS[1]) if len(ARGS) > 1 else 1; fim = int(ARGS[2]) if len(ARGS) > 2 else s.frame_end
    E.renderizar(f"{A}/frames", ini, fim, int(ARGS[3]) if len(ARGS) > 3 else 1)

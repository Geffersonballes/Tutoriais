"""Vídeo 30/11 — 'Drone x navio de guerra: como um barco-robô afunda um gigante' (pauta nº 2 do dono). Uso:
REALISTA=1 blender -b --factory-startup -P cena_drone_navio.py -- <pasta_producao> [preview t1,t2,... | range a,b]
Explicativo, sem detalhe técnico de fabricação. Escala real: drone naval 5,5 m, jet ski 3 m, corveta ~45 m.
Palcos: A (0,0) mar aberto com a corveta; B (300,300) a conta (pilhas de dinheiro); C (-300,300) Mar Vermelho
(costas de areia dos dois lados). Sem bandeiras, símbolos ou nomes de países nos modelos."""
import bpy, sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lowpoly import *
from lowpoly import _id, _lin, _mats

args = sys.argv[sys.argv.index("--") + 1:]
PASTA = args[0]
LEG = json.load(open(os.path.join(PASTA, "legendas.json"), encoding="utf-8"))
FIM = LEG[-1]["e"] + 6.2          # sobra para o pedido de like
NSEG = max(x["seg"] for x in LEG) + 1
def seg_ini(i): return 0.0 if i == 0 else min(x["s"] for x in LEG if x["seg"] == i) - 0.15
def seg_fim(i): return seg_ini(i + 1) if i < NSEG - 1 else FIM
def T(i, palavra, n=0):
    hits = [x["s"] for x in LEG if x["seg"] == i and palavra.lower() in x["w"].lower()]
    return hits[min(n, len(hits) - 1)] if hits else seg_ini(i) + 0.5
S = [(seg_ini(i), seg_fim(i)) for i in range(NSEG)]

bpy.ops.wm.read_factory_settings(use_empty=True)
configurar_render()
scn = bpy.context.scene
scn.frame_start, scn.frame_end = 1, f(FIM)
random.seed(3011)
scn.world.color = (0.30, 0.60, 0.95)

MAR = (0.10, 0.36, 0.55, 1); AREIA = (0.86, 0.74, 0.52, 1); AREIA2 = (0.78, 0.64, 0.44, 1)
AZUL = (0.25, 0.55, 1.0, 1); VERMELHO = (0.92, 0.18, 0.14, 1); AMARELO = (0.98, 0.82, 0.15, 1)
BRANCO = (0.98, 0.98, 0.98, 1); VERDE = (0.20, 0.75, 0.35, 1); VERDE_ESC = (0.10, 0.45, 0.22, 1)
EC = 5.0        # escala da corveta (~45 m)
ED = 1.57       # escala do drone naval (5,5 m)
ZC = 0.35       # altura da corveta na água
ZD = 0.12       # altura do drone na água
BX, BY = 300, 300     # palco B (a conta)
CX, CY = -300, 300    # palco C (Mar Vermelho)

def pulsos(loc, t, R, cor, n=3, gap=0.4, dur=1.2, unico=None):
    for k in range(n):
        tt = t + gap * k
        o = anel(_id("pulso"), loc, R, R * 0.025 + 0.2, cor, seg=48, unico=unico)
        visivel(o, tt, tt + dur)
        o.scale = (0.05,) * 3; o.keyframe_insert("scale", frame=f(tt)); o.scale = (1,) * 3; o.keyframe_insert("scale", frame=f(tt + dur))

def fumaca_col(nome, loc, t0, t1, altura=26, raio=2.6):
    bs = coluna_fumaca(nome, loc, altura=altura, raio=raio, t0=t0, t_fim=t1, n=18)
    for b in bs: visivel(b, t0, t1)
    return bs

def esteira(fn, t0, t1, r=0.35):
    respingo(fn, t0, t1, r=r, cada=0.12, vida=0.9)

def afundar(ob, t0, t1, z0, z1, inc=12.0, giro=0.0):
    """Navio aderna e afunda entre t0 e t1 (rotação em X = adernar para o lado)."""
    ob.rotation_mode = "XYZ"
    rz = ob.rotation_euler[2]
    ob.location.z = z0; ob.keyframe_insert("location", index=2, frame=f(t0))
    ob.rotation_euler = (0, 0, rz); ob.keyframe_insert("rotation_euler", frame=f(t0))
    ob.location.z = z1; ob.keyframe_insert("location", index=2, frame=f(t1))
    ob.rotation_euler = (math.radians(giro), math.radians(inc), rz); ob.keyframe_insert("rotation_euler", frame=f(t1))

def rota(ob, t0, t1, p0, p1, curva=None, esp=True, r=0.35):
    fn = (lambda u: bez(p0, curva, p1, u)) if curva else (lambda u: lerp(p0, p1, u))
    caminho(ob, t0, t1, fn, passo=1)
    if esp: esteira(lambda u: tuple(Vector(fn(u)) + Vector((0, 0, 0.4))), t0 + 0.05, t1, r=r)
    return fn

# câmera
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 26; cam_d.clip_end = 6000
cam = bpy.data.objects.new("cam", cam_d); scn.collection.objects.link(cam); scn.camera = cam
alvo = vazio("alvo")
tc = cam.constraints.new("TRACK_TO"); tc.target = alvo; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
def cam_key(t, loc, tgt):
    for ob, v in ((cam, loc), (alvo, tgt)):
        ob.location = v; ob.keyframe_insert("location", frame=f(t))
        for fc in ob.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if kp.co[0] == f(t): kp.interpolation = "BEZIER"
def corte(t, loc, tgt):
    for ob in (cam, alvo):
        ad = ob.animation_data
        if ad and ad.action:
            for fc in ad.action.fcurves:
                ant = [kp for kp in fc.keyframe_points if kp.co[0] < f(t)]
                if ant: max(ant, key=lambda kp: kp.co[0]).interpolation = "CONSTANT"
    cam_key(t, loc, tgt)

# =====================================================================
# CENÁRIO: mar com ondas; costa distante ao norte do palco A; Mar Vermelho (C) entre duas costas de areia
# =====================================================================
mar = mar_ondulado("mar", (0, 150, 0), (1500, 1300), MAR, res=120, altura=0.45, escala_onda=7.0, t_fim=FIM)
caixa("fundoMar", (0, 150, -1.2), (4000, 4000, 0.4), (0.06, 0.24, 0.38, 1))
costaA = caixa("costaA", (0, 180, 0.2), (500, 60, 2.4), AREIA)
for _ in range(16):
    m = esfera(_id("serraA"), (random.uniform(-220, 220), random.uniform(170, 220), -2), random.uniform(10, 24), random.choice([AREIA2, (0.45, 0.60, 0.35, 1)]), sub=1); m.scale = (1.7, 1.0, 0.5)
for lado in (-1, 1):   # Mar Vermelho: duas costas de areia/rocha
    caixa(_id("costaC"), (CX + lado * 120, CY, 0.2), (80, 400, 2.4), AREIA)
    for _ in range(10):
        m = esfera(_id("dunaC"), (CX + lado * random.uniform(110, 160), CY + random.uniform(-180, 180), -2), random.uniform(10, 20), AREIA2, sub=1); m.scale = (1.0, 1.8, 0.5)
for _ in range(6): nuvem((random.uniform(-250, 250), random.uniform(100, 320), random.uniform(130, 150)), random.uniform(3.0, 4.0))

# =====================================================================
# 0 — GANCHO: jet ski e drone naval correm lado a lado; o drone acerta a corveta aos ~2,3 s; ela aderna
# =====================================================================
t0, t1 = S[0]
T_HIT0 = 2.3
corvA = corveta("corvetaA", escala=EC); corvA.location = (0, 0, ZC); corvA.rotation_euler = (0, 0, math.radians(90))
visivel(corvA, 0, t1)
js = jet_ski("jetSki", escala=1.0)
visivel(js, 0, t1)
rota(js, 0, t1, (-46, -40, 0.2), (-14, 60, 0.2), curva=(-50, 0, 0.2))
dnA = drone_naval("droneA", escala=ED)
visivel(dnA, 0, T_HIT0)
rota(dnA, 0, T_HIT0, (-38, -44, ZD), (-1.5, -4.2, ZD), curva=(-34, -12, ZD), r=0.5)
pA = (0, -4.4, 1.0)
explosao(pA, T_HIT0, r=10, n=20); explosao(pA, T_HIT0 + 0.35, r=7, n=12)
fumaca_col("fumA", (0, -3, 2.0), T_HIT0 + 0.1, t1, altura=30, raio=2.8)
afundar(corvA, T_HIT0 + 0.4, t1, ZC, -2.2, inc=-14)
cam_key(0, (-50, -58, 5), (-28, -20, 1.5)); cam_key(T_HIT0, (-40, -52, 10), (0, -2, 3))
cam_key(T(0, "Como"), (-30, -70, 30), (0, 0, 2)); cam_key(t1 - 0.05, (-10, -110, 60), (0, 0, 0))

# =====================================================================
# 1 — O ALVO: corveta inteira; avião e míssil acima (o que ela enfrenta); faixa amarela na linha d'água
# =====================================================================
t0, t1 = S[1]
corvB = corveta("corvetaB", escala=EC); corvB.location = (0, 0, ZC); corvB.rotation_euler = (0, 0, math.radians(90))
visivel(corvB, t0, S[4][1])
av = aviao("aviaoAmeaca", cor=(0.55, 0.58, 0.62, 1), radome=False); av.scale = (1.3,) * 3
visivel(av, t0, T(1, "Mas"))
caminho(av, t0, T(1, "Mas"), lambda u: lerp((-120, 40, 50), (120, 30, 58), u), passo=2)
for k in range(2):
    pulsos((0, 0, 22), T(1, "aviões") + 0.5 * k, 40, AZUL, n=1, dur=1.4, unico="pulsoAzul")
faixa = caixa("faixaAgua", (0, 0, 0.15), (EC * 9.2, EC * 1.75, 0.6), AMARELO, unico="faixaAgua")
visivel(faixa, T(1, "linha"), t1 + 0.2); pop(faixa, T(1, "linha"))
pulsos((0, -EC * 0.9, 0.4), T(1, "fraco"), 10, VERMELHO, n=3, unico="pulsoAlerta")
corte(t0, (30, -70, 34), (0, 0, 8))
cam_key(T(1, "Mas"), (18, -40, 8), (0, 0, 1)); cam_key(t1 - 0.05, (10, -34, 4), (0, 0, 0.5))

# =====================================================================
# 2 — O DRONE: lancha com piloto -> o piloto some -> drone naval; régua de 5,5 m ao lado; rente ao mar
# =====================================================================
t0, t1 = S[2]
P2 = (-60, -60)
lancha = barco_rapido("lanchaTripulada", escala=2.4); lancha.location = (P2[0], P2[1], 0.3)
lancha.rotation_euler = (0, 0, math.radians(-90))
visivel(lancha, t0, T(2, "drone") - 0.05)
pil, _, _ = boneco("pilotoLancha", (P2[0], P2[1] - 0.3, 0.75), camisa=(0.95, 0.55, 0.12, 1), capacete=False); pil.scale = (0.75,) * 3
pil.rotation_euler = (0, 0, math.radians(-90))
visivel(pil, t0, T(2, "tripulação") + 0.6)
key(pil, "location", T(2, "tripulação"), (P2[0], P2[1] - 0.3, 0.75))
key(pil, "location", T(2, "tripulação") + 0.6, (P2[0], P2[1] - 0.3, 9.0))
dnH = drone_naval("droneHeroi", escala=ED); dnH.location = (P2[0], P2[1], ZD); dnH.rotation_euler = (0, 0, math.radians(-90))
visivel(dnH, T(2, "drone"), t1); pop(dnH, T(2, "drone"), escala=1.0)
regua = caixa("regua", (P2[0], P2[1] + 3.5, 0.6), (5.5, 0.25, 0.25), AMARELO, unico="regua")
for sx in (-1, 1): filho(regua, caixa(_id("reguaPonta"), (sx * 2.75, 0, 0), (0.15, 0.25, 1.0), AMARELO, unico="regua"))
visivel(regua, T(2, "cinco"), t1); pop(regua, T(2, "cinco"))
gente, _, _ = boneco("escalaPessoa", (P2[0] + 4.2, P2[1] - 4.0, 0.3), camisa=(0.2, 0.45, 0.8, 1), capacete=False); gente.scale = (0.75,) * 3
visivel(gente, T(2, "cinco"), T(2, "rente"))
corte(t0, (P2[0] + 10, P2[1] - 16, 5), (P2[0], P2[1], 1.0))
cam_key(T(2, "drone"), (P2[0] + 8, P2[1] - 13, 4), (P2[0], P2[1], 0.6))
cam_key(T(2, "rente"), (P2[0] + 3, P2[1] - 12, 1.2), (P2[0], P2[1], 0.4)); cam_key(t1 - 0.05, (P2[0] - 2, P2[1] - 12, 1.0), (P2[0], P2[1], 0.4))

# =====================================================================
# 3 — O DISFARCE: o radar da corveta varre; o drone, baixo e pequeno, passa por baixo dos pulsos
# =====================================================================
t0, t1 = S[3]
dnR = drone_naval("droneRadar", escala=ED)
visivel(dnR, t0, t1); rota(dnR, t0, t1, (-70, -70, ZD), (-36, -34, ZD))
for k in range(4):
    pulsos((0, 0, EC * 3.5), T(3, "radar") - 0.6 + 0.6 * k, 70, AZUL, n=1, dur=1.6, unico="pulsoAzul")
interr = texto3d("txtInterrog", "?", (-48, -48, 9), tam=7, cor=AMARELO, espessura=0.8, unico="txtInterrog")
interr.rotation_euler = (math.radians(80), 0, math.radians(-40))
visivel(interr, T(3, "demora"), t1); pop(interr, T(3, "demora"))
corte(t0, (-10, -100, 42), (-25, -25, 2))
cam_key(t1 - 0.05, (-20, -95, 36), (-30, -30, 2))

# =====================================================================
# 4 — O ENXAME: 6 drones de lados diferentes; o canhão derruba 2; os outros acertam; a corveta afunda
# =====================================================================
t0, t1 = S[4]
T_HIT4 = T(4, "afundou") - 0.4
origens = [(-80, -60), (-90, 10), (-60, 70), (70, -70), (90, 10), (60, 75)]
alvos = [(-4.2, -6), (-4.2, 4), (-4.0, 12), (4.2, -8), (4.2, 2), (4.0, 13)]
derrubados = (2, 3)
for k, ((x0, y0), (xa, ya)) in enumerate(zip(origens, alvos)):
    d = drone_naval(f"dnEnx{k}", escala=ED)
    tc0 = t0 + 0.1 * k
    if k in derrubados:
        tq = T(4, "conta") + 0.3 * (k - 1)
        visivel(d, tc0, tq); rota(d, tc0, tq, (x0, y0, ZD), lerp((x0, y0, ZD), (xa, ya, ZD), 0.55))
        pq = lerp((x0, y0, ZD), (xa, ya, ZD), 0.55)
        trac = lambda u, pq=pq: lerp((0, 10, 3.0), (pq[0], pq[1], 1.0), u)
        rastro(trac, tq - 0.35, tq, AMARELO, r=0.3, cada=0.03, vida=0.3)
        explosao((pq[0], pq[1], 1.0), tq, r=5, n=10)
    else:
        th = T_HIT4 + 0.25 * (k % 3)
        visivel(d, tc0, th); rota(d, tc0, th, (x0, y0, ZD), (xa, ya, ZD))
        explosao((xa, ya, 1.0), th, r=9, n=16)
        fumaca_col(f"fumEnx{k}", (xa * 0.6, ya, 2.0), th + 0.1, t1, altura=26, raio=2.4)
pulsos((0, 0, 3), t0 + 0.3, 30, VERMELHO, n=2, unico="pulsoAlerta")
afundar(corvB, T_HIT4 + 0.6, t1, ZC, -3.0, inc=16)
corte(t0, (0, -150, 90), (0, 0, 0))
cam_key(T(4, "conta"), (-30, -110, 60), (0, 0, 0))
cam_key(T_HIT4, (-50, -70, 26), (0, 0, 2)); cam_key(t1 - 0.05, (-60, -60, 18), (0, 0, 0))

# =====================================================================
# 5 — O CUSTO: drone + pilha baixa de dinheiro x corveta + torre de dinheiro que cresce
# =====================================================================
t0, t1 = S[5]
dnC = drone_naval("droneConta", escala=ED); dnC.location = (BX - 14, BY, ZD); dnC.rotation_euler = (0, 0, math.radians(90))
visivel(dnC, t0, t1)
corvC = corveta("corvetaConta", escala=EC * 0.7); corvC.location = (BX + 16, BY, ZC); corvC.rotation_euler = (0, 0, math.radians(90))
visivel(corvC, t0, t1)
pilhaD = caixa("pilhaDrone", (BX - 14, BY + 6, 0.4), (3.0, 1.6, 0.8), VERDE, unico="dinheiro")
filho(pilhaD, caixa(_id("cinta"), (0, 0, 0), (0.5, 1.7, 0.85), BRANCO, unico="cinta"))
visivel(pilhaD, T(5, "drone"), t1); pop(pilhaD, T(5, "drone"))
torre = caixa("torreDinheiro", (0, 0, 0.5), (3.0, 1.6, 1.0), VERDE, unico="dinheiro")
for k in range(6):
    filho(torre, caixa(_id("cintaT"), (0, 0, -0.5 + k * 0.2), (3.05, 1.65, 0.04), VERDE_ESC, unico="cintaT"))
torre.location = (BX + 16, BY + 10, 0.0)
T_TORRE = T(5, "corveta")
visivel(torre, T_TORRE, t1)
key(torre, "scale", T_TORRE, (1, 1, 0.01)); key(torre, "scale", T(5, "milhões") + 0.6, (1, 1, 56.0))
corte(t0, (BX - 4, BY - 34, 8), (BX - 6, BY + 4, 2))
cam_key(T_TORRE, (BX + 2, BY - 60, 14), (BX + 2, BY + 6, 8))
cam_key(t1 - 0.05, (BX + 4, BY - 95, 40), (BX + 6, BY + 6, 26))

# =====================================================================
# 6 — MAR VERMELHO: destróier lança míssil caro que derruba drone aéreo barato
# =====================================================================
t0, t1 = S[6]
dest = corveta("destroier", escala=EC, cinza=(0.48, 0.50, 0.55, 1)); dest.location = (CX, CY - 40, ZC); dest.rotation_euler = (0, 0, 0)
visivel(dest, t0, t1)
caminho(dest, t0, t1, lambda u: lerp((CX, CY - 60, ZC), (CX, CY - 30, ZC), u), passo=3)
for k, tq in enumerate((T(6, "mísseis"), T(6, "contra") + 0.4)):
    dd = drone_delta(f"droneAereo{k}", escala=2.0)
    p0 = (CX - 60 + 120 * k, CY + 120, 26 + 4 * k); pq = (CX - 15 + 30 * k, CY + 30, 24)
    visivel(dd, t0, tq); caminho(dd, t0, tq, lambda u, p0=p0, pq=pq: lerp(p0, pq, u), passo=1); girar_helice(dd, t0, tq)
    m = missil(f"missilDef{k}", escala=0.8); tl = tq - 1.4
    lan = (CX, CY - 40 + (t0 - t0) + 22, 3.0)
    fnm = lambda u, lan=lan, pq=pq: bez(lan, (lan[0], lan[1], 40), pq, u)
    visivel(m, tl, tq); caminho(m, tl, tq, fnm, passo=1)
    rastro(fnm, tl, tq, BRANCO, r=0.6, cada=0.05, vida=1.2)
    explosao(pq, tq, r=8, n=14)
corte(t0, (CX + 70, CY - 150, 30), (CX, CY, 16))
cam_key(T(6, "mísseis"), (CX + 60, CY - 130, 30), (CX, CY + 10, 18)); cam_key(t1 - 0.05, (CX + 50, CY - 120, 34), (CX, CY + 20, 20))

# =====================================================================
# 7 — O EFEITO: a frota sai (4 navios em fila rumo a leste, seta amarela)
# =====================================================================
t0, t1 = S[7]
for k in range(4):
    nv = corveta(f"frota{k}", escala=EC * 0.8)
    p0 = (-60 - k * 34, -20 + (k % 2) * 16, ZC); p1 = (120 - k * 34, -20 + (k % 2) * 16, ZC)
    visivel(nv, t0, t1); rota(nv, t0, t1 + 2, p0, p1, r=0.6)
seta = seta3d("setaSaida", 30, AMARELO); seta.location = (0, 30, 8); seta.rotation_euler = (0, math.radians(90), 0)
visivel(seta, T(7, "tirou"), t1); pop(seta, T(7, "tirou"))
corte(t0, (-20, -170, 70), (0, 0, 0))
cam_key(t1 - 0.05, (20, -170, 80), (30, 0, 0))

# =====================================================================
# 8/9 — FINAL: drones navais em círculo em volta de uma corveta; câmera sobe
# =====================================================================
t0 = S[8][0]; tF = FIM
corvF = corveta("corvetaFinal", escala=EC); corvF.location = (0, 0, ZC); corvF.rotation_euler = (0, 0, math.radians(90))
visivel(corvF, t0, tF)
for k in range(6):
    d = drone_naval(f"dnFinal{k}", escala=ED); R = 55 + 6 * (k % 2); a0 = k * math.pi / 3
    visivel(d, t0, tF)
    fn = lambda u, R=R, a0=a0: (R * math.cos(a0 + u * 2.2), R * math.sin(a0 + u * 2.2), ZD)
    caminho(d, t0, tF, fn, passo=2); esteira(lambda u, fn=fn: tuple(Vector(fn(u)) + Vector((0, 0, 0.4))), t0, tF)
corte(t0, (-60, -120, 40), (0, 0, 0))
cam_key(S[9][0], (-40, -160, 90), (0, 0, 0))
cam_key(tF, (20, -180, 170), (0, 0, 0))

# ---------- render ----------
if os.environ.get("REALISTA"):
    HD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "hdri")
    bg, sol = modo_realista(os.path.join(HD, "ceu_parcialmente_nublado_2k.hdr"), samples=int(os.environ.get("AMOSTRAS", "4")), foco=alvo)
    for nome in ("mar",):
        m = bpy.data.objects[nome].data.materials[0]
        if m.node_tree:
            b = m.node_tree.nodes.get("Principled BSDF")
            if b: b.inputs["Roughness"].default_value = 0.6
    for m in bpy.data.materials:   # explosões com emissão baixa (backlog 10)
        if tuple(round(c, 3) for c in m.diffuse_color) == tuple(round(c, 3) for c in C["laranja"]):
            b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Emission Color"].default_value = _lin((1.0, 0.42, 0.06, 1)); b.inputs["Emission Strength"].default_value = 1.2
    for chave, cor in (("pulsoAlerta", VERMELHO), ("pulsoAzul", AZUL), ("faixaAgua", AMARELO), ("regua", AMARELO), ("txtInterrog", AMARELO)):
        for k, v in _mats.items():
            if k[1] == chave:
                b = v.node_tree.nodes.get("Principled BSDF"); b.inputs["Emission Color"].default_value = _lin(cor); b.inputs["Emission Strength"].default_value = 0.8
if os.environ.get("DBG"): exec(open(os.environ["DBG"]).read())
saida = os.path.join(PASTA, "frames"); os.makedirs(saida, exist_ok=True)
if len(args) > 1 and args[1] == "preview":
    scn.render.resolution_percentage = int(os.environ.get("PCT", "50"))
    for t in [float(x) for x in args[2].split(",")]:
        scn.frame_set(f(t)); scn.render.filepath = os.path.join(PASTA, "preview", f"p_{t:06.2f}.jpg"); bpy.ops.render.render(write_still=True)
elif len(args) > 1 and args[1] == "range":
    a, b2 = [int(x) for x in args[2].split(",")]
    scn.frame_start, scn.frame_end = a, b2
    scn.frame_step = int(os.environ.get("PASSO", "1"))
    scn.render.filepath = os.path.join(saida, "f_")
    bpy.ops.render.render(animation=True)
else:
    print("FRAMES", scn.frame_end)

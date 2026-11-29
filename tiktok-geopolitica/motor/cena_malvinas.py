"""Vídeo 29/11 — 'Por que as Malvinas ainda dividem dois países?' (tribunal do mar nega pedido da Argentina contra o
petróleo Sea Lion). Uso:
REALISTA=1 blender -b --factory-startup -P cena_malvinas.py -- <pasta_producao> [preview t1,t2,... | range a,b]
Palco único (mapa estilizado, fora de escala): costa continental a oeste (x < -230), as duas ilhas no centro, vila no
leste da ilha leste, plataforma de petróleo ao norte (y ≈ 120). Sem bandeiras de países reais (só cores lisas)."""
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
random.seed(2911)
scn.world.color = (0.30, 0.60, 0.95)

MAR = (0.10, 0.34, 0.52, 1); GRAMA = (0.46, 0.62, 0.34, 1); GRAMA2 = (0.56, 0.66, 0.40, 1); ROCHA = (0.55, 0.52, 0.46, 1)
AREIA = (0.86, 0.76, 0.56, 1); CONT = (0.66, 0.62, 0.44, 1)
AZUL = (0.25, 0.55, 1.0, 1); VERMELHO = (0.92, 0.18, 0.14, 1); AMARELO = (0.98, 0.82, 0.15, 1)
BRANCO = (0.98, 0.98, 0.98, 1); VERDE = (0.20, 0.85, 0.35, 1); CELESTE = (0.55, 0.78, 0.98, 1)
ZN = 0.35
PX, PY = 10.0, 125.0           # plataforma Sea Lion (ao norte das ilhas)
VX, VY = 68.0, -6.0            # vila (leste da ilha leste)

def pulsos(loc, t, R, cor, n=3, gap=0.4, dur=1.2, unico=None):
    for k in range(n):
        tt = t + gap * k
        o = anel(_id("pulso"), loc, R, R * 0.025 + 0.2, cor, seg=48, unico=unico)
        visivel(o, tt, tt + dur)
        o.scale = (0.05,) * 3; o.keyframe_insert("scale", frame=f(tt)); o.scale = (1,) * 3; o.keyframe_insert("scale", frame=f(tt + dur))

def xis(nome, loc, t, fim, tam=10, cor=VERMELHO):
    a = caixa(nome + "a", loc, (tam, 1.0, tam * 0.16), cor, unico="xis"); a.rotation_euler = (0, math.radians(45), 0)
    b = caixa(nome + "b", (0, 0, 0), (tam, 1.0, tam * 0.16), cor, unico="xis"); filho(a, b); b.rotation_euler = (0, math.radians(90), 0)
    visivel(a, t, fim); pop(a, t); return a

def seta_plana(nome, loc, comp, cor, ang):
    """Seta deitada sobre o mar apontando no ângulo ang (graus, 0 = +X)."""
    s = seta3d(nome, comp, cor); s.location = loc; s.rotation_euler = (0, math.radians(90), 0); s.scale = (comp / 22, comp / 22, 1)
    piv = vazio(_id("pivSeta"), loc); s.location = (0, 0, 0); filho(piv, s); piv.rotation_euler = (0, 0, math.radians(ang))
    return piv, s

def ilha(nome, pts, cor, z=0.0, h=2.4):
    return prisma_ll(nome, pts, lambda lo, la: (lo, la), z=z + h / 2 - 0.6, h=h, cor=cor)

def bater(pivo, t, sobe=0.45):
    """Martelo: levanta e bate (rotação no X do pivô)."""
    pivo.rotation_euler = (0, 0, 0); pivo.keyframe_insert("rotation_euler", frame=max(1, f(t - sobe)))
    pivo.rotation_euler = (math.radians(-55), 0, 0); pivo.keyframe_insert("rotation_euler", frame=f(t - 0.12))
    pivo.rotation_euler = (math.radians(4), 0, 0); pivo.keyframe_insert("rotation_euler", frame=f(t))
    pivo.rotation_euler = (0, 0, 0); pivo.keyframe_insert("rotation_euler", frame=f(t + 0.2))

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
# CENÁRIO: mar com ondas, ilhas, costa continental a oeste, vila, ovelhas
# =====================================================================
mar = mar_ondulado("mar", (0, 0, 0), (1000, 800), MAR, res=110, altura=0.45, escala_onda=7.0, t_fim=FIM)
caixa("fundoMar", (0, 0, -1.2), (4000, 4000, 0.4), (0.06, 0.22, 0.36, 1))
OESTE = [(-75, -10), (-62, -30), (-40, -38), (-22, -30), (-14, -12), (-18, 10), (-30, 26), (-52, 30), (-70, 18)]
LESTE = [(-4, -14), (8, -36), (30, -44), (52, -34), (62, -18), (80, -12), (82, 4), (64, 14), (44, 30), (20, 32), (2, 18)]
ilha("ilhaOeste", OESTE, GRAMA); ilha("ilhaLeste", LESTE, GRAMA)
ilha("praiaO", [(x * 1.04 - 1.6, y * 1.06) for x, y in OESTE], AREIA, z=-0.5, h=1.6)
ilha("praiaL", [(x * 1.03 + 0.4, y * 1.05) for x, y in LESTE], AREIA, z=-0.5, h=1.6)
for _ in range(26):
    x, y = random.choice([(random.uniform(-62, -26), random.uniform(-26, 18)), (random.uniform(8, 58), random.uniform(-28, 20))])
    m = esfera(_id("morro"), (x, y, 1.2), random.uniform(5, 10), random.choice([GRAMA2, ROCHA, GRAMA]), sub=1); m.scale = (1.6, 1.0, 0.38)
costa = prisma_ll("continente", [(-1400, -900), (-235, -900), (-250, -400), (-232, -150), (-262, 40), (-240, 220), (-280, 600), (-1400, 600)],
                  lambda lo, la: (lo, la), z=0.6, h=2.4, cor=CONT)
for _ in range(24):
    x = random.uniform(-520, -280); y = random.uniform(-300, 400)
    m = esfera(_id("serra"), (x, y, -2), random.uniform(16, 36), random.choice([ROCHA, CONT]), sub=1); m.scale = (1.4, 1.0, 0.5)
casas = []
for k in range(16):
    x = VX - 12 + (k % 6) * 4.2 + random.uniform(-0.6, 0.6); y = VY - 3 + (k // 6) * 4.6
    casas.append(casa_vila(_id("casa"), (x, y), w=3.0, d=2.4, h=2.0, cor=random.choice([(0.95, 0.94, 0.90, 1), (0.92, 0.88, 0.78, 1)]),
                           teto=random.choice([(0.72, 0.22, 0.18, 1), (0.22, 0.46, 0.30, 1), (0.25, 0.40, 0.70, 1)]), rot=0.0))
for c in casas: c.location.z += 1.6
igreja = caixa("igreja", (VX + 14, VY + 8, 4.0), (4, 7, 4.8), (0.92, 0.90, 0.84, 1))
filho(igreja, cilindro(_id("torreIg"), (0, -3, 4.0), 1.0, 4.0, (0.92, 0.90, 0.84, 1), seg=4, r2=0.1))
for _ in range(22):
    o = esfera(_id("ovelha"), (random.uniform(20, 50), random.uniform(-24, 10), 2.2), 0.9, (0.96, 0.95, 0.92, 1), sub=1, unico="ovelha"); o.scale = (1.3, 0.9, 0.8)
for _ in range(5): nuvem((random.uniform(-250, 200), random.uniform(-100, 220), random.uniform(130, 150)), random.uniform(3.0, 4.0))

# plataforma Sea Lion e navio de apoio (existem desde o gancho)
plat, chama = plataforma_petroleo("plataforma", escala=2.2)
plat.location = (PX, PY, 6.0 * 2.2)
chama.scale = (1, 1, 1)
for k in range(int(FIM * 2.5)):   # chama tremulando
    t = k / 2.5; chama.scale = (1.0, 1.0, 0.8 + 0.4 * random.random()); chama.keyframe_insert("scale", frame=f(t))
apoio = graneleiro("navioApoio", escala=2.0, cor_casco=(0.85, 0.30, 0.15, 1), cor_conves=(0.50, 0.52, 0.55, 1))
caminho(apoio, 0, FIM, lambda u: (PX - 30 + 18 * math.cos(u * 2 * math.pi * 1.2), PY - 18 + 10 * math.sin(u * 2 * math.pi * 1.2), ZN), passo=6)
# martelo do tribunal (flutua sobre o mar, perto da plataforma)
mart, piv = martelo_juiz("martelo", escala=2.4); mart.location = (PX - 26, PY - 26, 3.0)
mart.rotation_euler = (0, 0, math.radians(-30))

# =====================================================================
# 0 — GANCHO: o martelo bate ao lado da plataforma; "18 x 3"; câmera sobe e mostra as ilhas
# =====================================================================
t0, t1 = S[0]
placar = texto3d("txtPlacar", "18 × 3", (PX - 26, PY - 22, 22), tam=11, cor=AMARELO, espessura=1.2, unico="txtPlacar")
placar.rotation_euler = (math.radians(80), 0, math.radians(-12))
visivel(placar, 1.4, T(0, "Por")); pop(placar, 1.4)
visivel_janelas(mart, [(0, t1), (S[6][0], S[7][0])])
bater(piv, T(0, "negou")); pulsos((PX - 26, PY - 26, 4), T(0, "negou"), 26, AMARELO, n=3, unico="pulsoAmarelo")
bater(piv, 0.9)
cam_key(t0, (PX - 60, PY - 80, 22), (PX - 18, PY - 18, 12)); cam_key(T(0, "negou"), (PX - 52, PY - 70, 24), (PX - 20, PY - 20, 10))
cam_key(T(0, "petróleo"), (PX - 40, PY - 72, 30), (PX - 5, PY - 5, 12))
cam_key(T(0, "Por"), (PX - 30, PY - 120, 70), (PX, PY - 30, 6)); cam_key(t1 - 0.05, (0, -150, 160), (-5, 10, 0))

# =====================================================================
# 1 — A DISPUTA: mapa; setas de 600 km (continente) e 13 mil km (para o leste)
# =====================================================================
t0, t1 = S[1]
s_ar, s_ar_o = seta_plana("setaContinente", (-228, -4, 6), 190, CELESTE, 0); s_ar.scale = (1, 1, 1)
visivel(s_ar, T(1, "seiscentos"), S[2][0] + 0.3); pop(s_ar, T(1, "seiscentos"))
s_uk, _ = seta_plana("setaLonge", (90, 0, 6), 160, VERMELHO, 0)
visivel(s_uk, T(1, "treze"), S[2][0] + 0.3); pop(s_uk, T(1, "treze"))
pulsos((0, -5, 3), T(1, "disputa"), 90, AMARELO, n=2, gap=0.5, dur=1.6, unico="pulsoAmarelo")
corte(t0, (-400, -10, 200), (-90, 0, 0))
cam_key(T(1, "treze"), (-360, -10, 220), (-20, 0, 0)); cam_key(t1 - 0.05, (-300, -10, 200), (0, 0, 0))

# =====================================================================
# 2 — A RAIZ (1833): mastro com bandeira vermelha na vila; reclamação do continente (azul-celeste)
# =====================================================================
t0, t1 = S[2]
b_uk = bandeira("bandVila", (VX + 2, VY - 10, 1.6), VERMELHO, h=9.0, larg=4.0, alt=2.4)
visivel(b_uk, T(2, "desde") - 0.3, S[4][1]); pop(b_uk, T(2, "desde") - 0.3)
txt1833 = texto3d("txt1833", "1833", (VX + 1, VY - 13, 15), tam=6, cor=BRANCO, espessura=0.8, unico="txtAno")
txt1833.rotation_euler = (math.radians(80), 0, 0); visivel(txt1833, T(2, "desde") + 0.3, t1); pop(txt1833, T(2, "desde") + 0.3)
b_ar = bandeira("bandCosta", (-238, -20, 1.6), CELESTE, h=14.0, larg=6.0, alt=3.6)
visivel(b_ar, T(2, "Buenos"), S[4][1]); pop(b_ar, T(2, "Buenos"))
pulsos((-238, -20, 4), T(2, "tomadas"), 30, CELESTE, n=2, unico="pulsoCeleste")
corte(t0, (VX - 4, VY - 46, 16), (VX, VY, 4))
cam_key(T(2, "Buenos") - 0.2, (VX - 10, VY - 52, 22), (VX + 2, VY, 6))
cam_key(T(2, "Buenos") + 0.4, (-200, -90, 40), (-238, -20, 6)); cam_key(t1 - 0.05, (-190, -80, 46), (-238, -14, 6))

# =====================================================================
# 3 — A GUERRA (1982): navios de guerra chegam, aviões, explosões no mar, soldados; "74 DIAS"
# =====================================================================
t0, t1 = S[3]
frota = []
for k in range(5):
    nv = navio_guerra(f"fragata{k}", escala=3.2); x0 = 260 + k * 22; y0 = 40 - k * 30
    visivel(nv, t0, t1); caminho(nv, t0, t1, lambda u, x0=x0, y0=y0: lerp((x0, y0, ZN), (110 + (x0 - 260) * 0.6, y0 * 0.6, ZN), suave(u)), passo=3)
    frota.append(nv)
for k in range(3):
    nv = corveta(f"corvetaCont{k}", escala=3.0); x0 = -200 + k * 10; y0 = -60 + k * 34
    visivel(nv, t0, t1); caminho(nv, t0, t1, lambda u, x0=x0, y0=y0: lerp((x0, y0, ZN), (x0 + 110, y0 * 0.7, ZN), suave(u)), passo=3)
for k in range(4):
    av = aviao(f"jato{k}", cor=(0.55, 0.58, 0.60, 1), radome=False); av.scale = (1.6,) * 3
    tt = T(3, "invadiu") + 0.5 * k
    visivel(av, tt, tt + 4.0); caminho(av, tt, tt + 4.0, lambda u, k=k: lerp((-180, -60 + k * 28, 40 + 4 * k), (160, -20 + k * 18, 50), u), passo=1)
for k, (x, y) in enumerate(((60, -60), (95, -30), (40, 50), (-10, -55), (120, 10))):
    tt = T(3, "retomou") + 0.6 * k
    explosao((x, y, 2), tt, r=10, n=12)
    fum = coluna_fumaca(_id("fumGuerra"), (x, y, 1), altura=28, raio=2.6, t0=tt, t_fim=t1, n=10)
    for b in fum: visivel(b, tt, t1)
sold = []
for k in range(8):
    sd, _, _ = boneco(f"soldado{k}", (VX - 30 + (k % 4) * 2.2, VY - 16 + (k // 4) * 2.4, 1.6)); sd.scale = (1.3,) * 3
    visivel(sd, T(3, "Argentina"), t1); sold.append(sd)
txt82 = texto3d("txt1982", "1982", (72, -28, 26), tam=12, cor=BRANCO, espessura=1.0, unico="txtAno"); txt82.rotation_euler = (math.radians(70), 0, 0)
visivel(txt82, T(3, "Em") + 0.5, T(3, "retomou")); pop(txt82, T(3, "Em") + 0.5)
txt74 = texto3d("txt74", "74 DIAS", (72, -28, 26), tam=11, cor=AMARELO, espessura=1.0, unico="txtPlacar"); txt74.rotation_euler = (math.radians(70), 0, 0)
visivel(txt74, T(3, "setenta"), T(3, "Morreram")); pop(txt74, T(3, "setenta"))
corte(t0, (150, -110, 40), (100, -10, 6))
cam_key(T(3, "invadiu"), (130, -105, 36), (80, -15, 8))
cam_key(T(3, "retomou"), (105, -105, 34), (70, -20, 6)); cam_key(T(3, "Morreram"), (90, -95, 30), (60, -20, 6))
cam_key(t1 - 0.05, (80, -90, 34), (50, -10, 4))

# =====================================================================
# 4 — O PLEBISCITO (2013): urna na praça da vila, fila de moradores, cédulas caindo
# =====================================================================
t0, t1 = S[4]
UX, UY = VX - 22, VY - 14
urna = caixa("urna", (UX, UY, 3.2), (3.0, 3.0, 3.2), BRANCO)
filho(urna, caixa(_id("fenda"), (0, 0, 1.62), (1.6, 0.25, 0.05), C["escuro"]))
filho(urna, caixa(_id("faixaUrna"), (0, -1.52, 0.2), (3.0, 0.05, 0.7), AZUL))
visivel(urna, t0, t1); pop(urna, t0 + 0.1)
for k in range(7):
    mo, bd, _ = boneco(f"morador{k}", (UX - 3.2 - k * 2.2, UY - 1.0, 1.6), camisa=random.choice(PREDIOS), capacete=False); mo.scale = (1.3,) * 3
    mo.rotation_euler = (0, 0, math.radians(-90)); visivel(mo, t0, t1)
for k in range(6):
    ced = caixa(_id("cedula"), (UX, UY, 9), (1.2, 0.8, 0.06), BRANCO, unico="cedula")
    tt = T(4, "votaram") + 0.35 * k; visivel(ced, tt, tt + 0.8)
    ced.location = (UX + random.uniform(-0.3, 0.3), UY, 9); ced.keyframe_insert("location", frame=f(tt))
    ced.location = (UX, UY, 4.6); ced.keyframe_insert("location", frame=f(tt + 0.8))
txt13 = texto3d("txt2013", "2013", (UX + 2, UY + 4, 13), tam=6, cor=BRANCO, espessura=0.8, unico="txtAno"); txt13.rotation_euler = (math.radians(75), 0, 0)
visivel(txt13, T(4, "Em") + 0.2, T(4, "Argentina")); pop(txt13, T(4, "Em") + 0.2)
pulsos((UX, UY, 2), T(4, "britânicos"), 12, VERDE, n=2, unico="pulsoVerde")
interr4 = texto3d("txtInterr4", "?", (UX + 2, UY + 4, 13), tam=9, cor=CELESTE, espessura=1.0, unico="txtInterr"); interr4.rotation_euler = (math.radians(75), 0, 0)
visivel(interr4, T(4, "reconhece"), t1); pop(interr4, T(4, "reconhece"))
corte(t0, (UX - 18, UY - 30, 14), (UX - 4, UY, 4))
cam_key(T(4, "votaram"), (UX - 10, UY - 24, 12), (UX, UY, 5)); cam_key(t1 - 0.05, (UX + 2, UY - 26, 16), (UX + 1, UY, 6))

# =====================================================================
# 5 — O PETRÓLEO: câmera voa das ilhas para o norte até a plataforma; óleo "sobe" (barris), pulso
# =====================================================================
t0, t1 = S[5]
mancha = cilindro("manchaFundo", (PX, PY, -0.6), 40, 0.4, (0.05, 0.05, 0.06, 1), seg=24)
visivel(mancha, T(5, "fundo"), t1)
for k in range(5):
    br = barril(_id("barrilSL"), escala=1.6, cor=(0.12, 0.12, 0.14, 1)); br.location = (PX + 16 + k * 4.2, PY - 14, 2.6)
    tt = T(5, "petróleo") + 0.15 * k; visivel(br, tt, S[7][0]); pop(br, tt, escala=1.0)
pulsos((PX, PY, 2), T(5, "Sea"), 34, AMARELO, n=3, unico="pulsoAmarelo")
corte(t0, (20, -40, 50), (10, 20, 2))
cam_key(T(5, "campo"), (0, 40, 60), (PX, PY, 8))
cam_key(T(5, "norte"), (PX - 50, PY - 60, 34), (PX, PY, 14)); cam_key(t1 - 0.05, (PX - 40, PY - 56, 30), (PX, PY, 14))

# =====================================================================
# 6 — O LIMITE: pedido (documento) leva um X; o martelo bate; a plataforma continua (pulso verde)
# =====================================================================
t0, t1 = S[6]
doc, selo = documento("pedido", (0, 0), w=6.0, d=8.0); doc.scale = (1.8,) * 3
doc.location = (PX - 46, PY - 20, 0.6); selo.location = (doc.location.x + 2.7, doc.location.y - 5.4, doc.location.z + 3.0); selo.scale = (1.8,) * 3
visivel(doc, t0, t1); visivel(selo, t0, t1); pop(doc, t0 + 0.1, escala=1.8); pop(selo, t0 + 0.1, escala=1.8)
xis("xisPedido", (PX - 46, PY - 22, 12), T(6, "parar"), t1, tam=10)
bater(piv, T(6, "não", 0)); bater(piv, T(6, "parar"))
pulsos((PX - 26, PY - 26, 4), T(6, "parar"), 22, AMARELO, n=2, unico="pulsoAmarelo")
interr6 = texto3d("txtDono", "?", (PX - 6, PY - 30, 18), tam=12, cor=CELESTE, espessura=1.2, unico="txtInterr"); interr6.rotation_euler = (math.radians(80), 0, 0)
visivel(interr6, T(6, "dono"), T(6, "então")); pop(interr6, T(6, "dono"))
pulsos((PX, PY, 2), T(6, "obra"), 30, VERDE, n=2, unico="pulsoVerde")
corte(t0, (PX - 80, PY - 70, 26), (PX - 40, PY - 20, 6))
cam_key(T(6, "juízes"), (PX - 70, PY - 74, 26), (PX - 30, PY - 24, 6))
cam_key(T(6, "parar"), (PX - 66, PY - 84, 30), (PX - 30, PY - 18, 8)); cam_key(t1 - 0.05, (PX - 56, PY - 90, 36), (PX - 20, PY - 8, 10))

# =====================================================================
# 7 — O IMPASSE: setas frente a frente entre o continente e as ilhas; "?"
# =====================================================================
t0, t1 = S[7]
sa, _ = seta_plana("setaArb1", (-200, -10, 8), 85, CELESTE, 0); visivel(sa, t0 + 0.1, FIM); pop(sa, t0 + 0.1)
sb, _ = seta_plana("setaArb2", (-20, -10, 8), 85, VERMELHO, 180); visivel(sb, T(7, "caso"), FIM); pop(sb, T(7, "caso"))
interr7 = texto3d("txtImpasse", "?", (-110, -20, 26), tam=26, cor=AMARELO, espessura=2.0, unico="txtPlacar"); interr7.rotation_euler = (math.radians(70), 0, math.radians(-90))
visivel(interr7, T(7, "impasse") - 0.2, FIM); pop(interr7, T(7, "impasse") - 0.2)
corte(t0, (-290, -14, 70), (-100, -10, 8))
cam_key(t1 - 0.05, (-300, -14, 90), (-90, -10, 8))

# =====================================================================
# 8/9 — FINAL: plano geral subindo (continente, ilhas e plataforma)
# =====================================================================
t0 = S[8][0]; tF = FIM
cam_key(t0 + 0.5, (-320, -60, 150), (-60, 0, 0))
cam_key(S[9][0], (-340, -80, 210), (-40, 20, 0))
cam_key(tF, (-360, -100, 280), (-20, 30, 0))

# ---------- render ----------
if os.environ.get("REALISTA"):
    HD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "hdri")
    bg, sol = modo_realista(os.path.join(HD, "ceu_parcialmente_nublado_2k.hdr"), samples=int(os.environ.get("AMOSTRAS", "4")), foco=alvo)
    m = bpy.data.objects["mar"].data.materials[0]
    if m.node_tree:   # backlog bloqueio-naval: reflexo do sol estourava em branco -> mar menos espelhado
        b = m.node_tree.nodes.get("Principled BSDF")
        if b:
            b.inputs["Roughness"].default_value = 0.62
            try: b.inputs["Specular IOR Level"].default_value = 0.3
            except Exception: pass
    for mt in bpy.data.materials:
        if tuple(round(c, 3) for c in mt.diffuse_color) == tuple(round(c, 3) for c in C["laranja"]) and mt.node_tree:
            b = mt.node_tree.nodes.get("Principled BSDF"); b.inputs["Emission Color"].default_value = _lin((1.0, 0.42, 0.06, 1)); b.inputs["Emission Strength"].default_value = 1.6
    for chave, cor in (("pulsoAmarelo", AMARELO), ("pulsoVerde", VERDE), ("pulsoCeleste", CELESTE), ("xis", VERMELHO), ("txtPlacar", AMARELO)):
        for k, v in _mats.items():
            if k[1] == chave and v.node_tree:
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

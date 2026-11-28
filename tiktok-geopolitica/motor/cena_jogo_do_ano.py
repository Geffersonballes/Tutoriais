"""Série 2 — 'Como se escolhe o Jogo do Ano? (The Game Awards)' (29/11; estilo C cartoon, mascote Pixel, visual nível 2).
Mecanismo em objetos genéricos (sem logo, sem estatueta oficial, sem arte de jogo; jogos = caixinhas coloridas lisas).
Blocos: gancho (calendário 17 INDICADO x 19 LOJA, '?') · júri (100+, globo, cédula secreta com 5 favoritos embaralhados, urna) ·
contagem (barras de cédulas, top 5 + empate na 5ª vaga = 6) · prazo (portão 20 NOV, caixinha passa no 19, '1 DIA') ·
quem decide (barras 90% júri x 10% você + celular) · Voz dos Jogadores (torcida + barra 100%) · festa (9 DEZ trancado, palco 10 DEZ,
8 medalhas) · CTA MERECE x NÃO. Base: cena_cs2_major.py.
Backlog aplicado (QC mocap 28/11): texto 3D nasce depois da capa (1,3 s) e com x <= alvo+1,2; objetos-chave acima da legenda.
Uso: blender -b --factory-startup -P cena_jogo_do_ano.py -- <pasta> [preview t1,t2 | range a,b]"""
import bpy, bmesh, sys, os, json, math, random, re, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lowpoly import *
from lowpoly import _id
from cartoon import *

args = sys.argv[sys.argv.index("--") + 1:]
PASTA = args[0]
LEG = json.load(open(os.path.join(PASTA, "legendas.json"), encoding="utf-8"))
FIM = LEG[-1]["e"] + 4.6          # cobre também o pedido de like
NSEG = max(x["seg"] for x in LEG) + 1
def seg_ini(i): return 0.0 if i == 0 else min(x["s"] for x in LEG if x["seg"] == i) - 0.15
def seg_fim(i): return seg_ini(i + 1) if i < NSEG - 1 else FIM
_norm = lambda s: re.sub(r"[^a-z0-9-]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def T(i, palavra, n=0):
    hits = [x["s"] for x in LEG if x["seg"] == i and _norm(x["w"]) == _norm(palavra)]
    if not hits:
        hits = [x["s"] for x in LEG if x["seg"] == i and palavra.lower() in x["w"].lower()]
    return hits[min(n, len(hits) - 1)] if hits else seg_ini(i) + 0.5
S = [(seg_ini(i), seg_fim(i)) for i in range(NSEG)]

bpy.ops.wm.read_factory_settings(use_empty=True)
configurar_render()
scn = bpy.context.scene
scn.frame_start, scn.frame_end = 1, f(FIM)
random.seed(2911)

AMARELO = (1.0, 0.82, 0.12, 1); VERDE = (0.20, 0.85, 0.40, 1); VERMELHO = (0.95, 0.22, 0.20, 1)
AZUL = (0.20, 0.55, 1.0, 1); BRANCO = (0.97, 0.97, 0.98, 1); CIANO = (0.25, 0.95, 1.0, 1)
ESCURO = (0.10, 0.11, 0.14, 1); CINZA = (0.40, 0.42, 0.48, 1); OURO = (1.0, 0.72, 0.10, 1)
ROXO = (0.55, 0.35, 0.95, 1); ROSA = (1.0, 0.45, 0.70, 1); LARANJA = (1.0, 0.55, 0.15, 1); CHIPV = (0.10, 0.55, 0.30, 1)
PRATA = (0.80, 0.82, 0.86, 1)
BRILHO = []
def brilha(ob): BRILHO.append(ob.data.materials[0]); return ob
def girarZ(ob, graus): ob.rotation_euler = (0, 0, math.radians(graus))

# ---------------------------------------------------------------- zonas (melhoria do backlog: render mais leve)
ZONAS = []
_antes = [set()]
def zona_ini(): _antes[0] = set(bpy.data.objects.keys())
def zona_fim(janelas):
    novos = [bpy.data.objects[n] for n in bpy.data.objects.keys() if n not in _antes[0]]
    ZONAS.append((novos, janelas))

def _tem_hide(o):
    ad = o.animation_data
    return bool(ad and ad.action and any(fc.data_path == "hide_render" for fc in ad.action.fcurves))

def aplicar_zonas():
    """Objeto sem animação de visibilidade: só renderiza nas janelas da sua zona. Objeto que já tem chaves de
    visibilidade (visivel/pop): ganha um 'esconder' depois da última janela, se ainda estiver visível."""
    for obs, jan in ZONAS:
        ult = max(b for a, b in jan)
        for o in obs:
            if o.type not in ("MESH", "CURVE", "FONT"): continue
            if not _tem_hide(o):
                o.hide_render = True; o.keyframe_insert("hide_render", frame=1)
                for a, b in jan:
                    o.hide_render = False; o.keyframe_insert("hide_render", frame=max(1, f(a)))
                    o.hide_render = True; o.keyframe_insert("hide_render", frame=f(b))
                o.hide_render = True
            elif len(jan) == 1:
                fc = next(fc for fc in o.animation_data.action.fcurves if fc.data_path == "hide_render")
                kps = sorted(fc.keyframe_points, key=lambda k: k.co.x)
                if kps and kps[-1].co.y < 0.5 and kps[-1].co.x < f(ult):
                    o.hide_render = True; o.keyframe_insert("hide_render", frame=f(ult))

# ---------------------------------------------------------------- cenário (anti-borda)
def piso_xadrez(nome, x, c1, c2, larg=24, y0=-10, y1=4.4, lado=2.0):
    nx = int(larg / lado); ny = int((y1 - y0) / lado)
    for i in range(nx):
        for j in range(ny):
            par = (i + j) % 2 == 0
            caixa(_id(nome + "lad"), (x - larg / 2 + lado / 2 + i * lado, y0 + lado / 2 + j * lado, -0.1), (lado, lado, 0.2),
                  c1 if par else c2, unico=f"{nome}lad{int(par)}")

def parede_alta(nome, x, prof, cor, larg=24):
    caixa(nome + "ParedeAlta", (x, prof + 0.05, 10.5), (larg, 0.4, 7.0), tuple(c * 0.85 for c in cor[:3]) + (1,))
    caixa(nome + "Friso", (x, prof - 0.2, 7.05), (larg, 0.15, 0.25), (0.95, 0.75, 0.25, 1))
    for k in range(8):
        caixa(_id(nome + "painel"), (x - 10.5 + k * 3, prof - 0.2, 9.6 + (k % 2) * 1.6), (1.8, 0.08, 0.9), (0.70, 0.88, 1.0, 1), unico="painelLuz")
    BRILHO.append(mat((0.70, 0.88, 1.0, 1), "painelLuz"))

def sala(nome, x, piso1, piso2, parede, prof=4.6):
    sala_fechada(nome, x, piso1, parede, prof=prof, larg=24)
    piso_xadrez(nome, x, piso1, piso2, y1=prof - 0.2)
    parede_alta(nome, x, prof, parede)
    for k in range(4):
        caixa(_id(nome + "prat"), (x - 8.5 + k * 5.6, prof - 0.25, 5.4), (2.2, 0.35, 0.08), (0.98, 0.84, 0.40, 1), unico="prat")
        caixa(_id(nome + "enf"), (x - 9.0 + k * 5.6, prof - 0.3, 5.65), (0.3, 0.25, 0.4), [ROSA, CIANO, VERDE, LARANJA][k], unico=f"enf{k}")

from mathutils import Vector
def texto3d(nome, body, loc, s=1.0, cor=AMARELO, extr=0.12):
    """Texto extrudado convertido em malha (ganha o contorno do nível 2)."""
    cu = bpy.data.curves.new(_id("txt"), "FONT"); cu.body = body; cu.extrude = extr; cu.size = 1.0 * s
    cu.align_x = "CENTER"; cu.align_y = "CENTER"
    tmp = bpy.data.objects.new(_id("txtTmp"), cu); bpy.context.collection.objects.link(tmp)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp); ob = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(ob)
    ob.location = loc; ob.rotation_euler = (math.radians(90), 0, 0)
    m = mat(cor, "txt" + nome); ob.data.materials.append(m); BRILHO.append(m)
    return ob

def interroga(nome, loc, s=1.0, cor=AMARELO):
    return texto3d(nome, "?", loc, 1.6 * s, cor)

def xis(nome, loc, s=0.6, cor=VERMELHO):
    a = caixa(nome, loc, (s, 0.12, s * 0.22), cor); a.rotation_euler = (0, math.radians(45), 0)
    b = caixa(_id("xb"), (0, 0, 0), (s, 0.12, s * 0.22), cor); filho(a, b); b.rotation_euler = (0, math.radians(-90), 0)
    return a

def check(nome, loc, s=1.0, cor=VERDE):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = caixa(_id("chkA"), (0, 0, 0), (0.5, 0.14, 0.16), cor); filho(v, a); a.location = (-0.3, 0, 0.0); a.rotation_euler = (0, math.radians(45), 0)
    b = caixa(_id("chkB"), (0, 0, 0), (1.0, 0.14, 0.16), cor); filho(v, b); b.location = (0.12, 0, 0.18); b.rotation_euler = (0, math.radians(-55), 0)
    return v


def barra(nome, x, y, z0, h, w=0.7, cor=VERDE, moldura=ESCURO):
    """Medidor vertical: moldura + enchimento (escala Z animável a partir da base)."""
    m = caixa(nome + "Mold", (x, y + 0.08, z0 + h / 2), (w + 0.2, 0.15, h + 0.2), moldura)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.translate(bm, vec=Vector((0, 0, 0.5)), verts=bm.verts)
    bmesh.ops.scale(bm, vec=Vector((w, 0.2, h)), verts=bm.verts)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(ob); ob.location = (x, y - 0.05, z0)
    mm = mat(cor, nome); ob.data.materials.append(mm)   # cor animada: sem emissão (fixaria a cor)
    return m, ob, mm

def encher(ob, t0, t1, u0=0.0, u1=1.0):
    ob.scale = (1, 1, max(0.001, u0)); ob.keyframe_insert("scale", frame=f(t0))
    ob.scale = (1, 1, max(0.001, u1)); ob.keyframe_insert("scale", frame=f(t1))


def calendario(nome, loc, s=1.0, cor=VERMELHO):
    x, y, z = loc
    b = caixa(nome, (x, y, z), (1.2 * s, 0.12 * s, 1.3 * s), BRANCO); liso(b)
    caixa(_id("topoCal"), (x, y - 0.02, z + 0.55 * s), (1.22 * s, 0.14 * s, 0.3 * s), cor)
    for i in range(3):
        for j in range(3):
            caixa(_id("diaCal"), (x + (i - 1) * 0.32 * s, y - 0.07 * s, z + (0.12 - j * 0.28) * s), (0.2 * s, 0.01 * s, 0.16 * s), (0.75, 0.77, 0.82, 1), unico="diaCal")
    return b


# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca)
TOKEN_CORES = [(0.20, 0.55, 1.0, 1), (0.95, 0.30, 0.25, 1), (0.25, 0.80, 0.45, 1), (1.0, 0.75, 0.15, 1),
               (0.65, 0.40, 0.95, 1), (1.0, 0.50, 0.75, 1), (0.25, 0.85, 0.90, 1), (1.0, 0.55, 0.20, 1)]
def escurecer(c, k=0.6): return (c[0] * k, c[1] * k, c[2] * k, 1)

def ficha(nome, loc, cor, s=1.0, listras=False):
    """'Time' genérico: disco em pé virado para a câmera, aro branco e miolo mais escuro (sem logo)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("disco"), (0, 0, 0), 0.5, 0.18, cor, seg=28); filho(v, d); d.location = (0, 0, 0); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("aro"), (0, 0, 0), 0.5, 0.05, BRANCO, seg=28, unico="aroFicha"); filho(v, a); a.location = (0, -0.02, 0); a.rotation_euler = (math.radians(90), 0, 0)
    m = cilindro(_id("miolo"), (0, 0, 0), 0.24, 0.08, escurecer(cor) if not listras else BRANCO, seg=20); filho(v, m); m.location = (0, -0.1, 0); m.rotation_euler = (math.radians(90), 0, 0)
    if listras:
        for k, dz in enumerate((-0.3, -0.1, 0.1, 0.3)):
            l = caixa(_id("listraZ"), (0, 0, 0), (0.9 - abs(dz) * 1.2, 0.02, 0.08), ESCURO, unico="listraZebra"); filho(v, l); l.location = (0, -0.11, dz)
    return v

def mover(ob, t0, t1, p1, p0=None):
    if p0 is not None: key(ob, "location", t0, p0)
    else: ob.keyframe_insert("location", frame=f(t0))
    key(ob, "location", t1, p1)

def luz(nome, loc, cor_off, r=0.17):
    e = esfera(nome, loc, r, cor_off, sub=2, unico=nome); liso(e)
    m = e.data.materials[0]; cor_key(m, 0, cor_off, "CONSTANT")
    return e, m

def osso(nome, a, b, r, cor, unico):
    a = Vector(a); b = Vector(b); d = b - a
    c = cilindro(nome, tuple((a + b) / 2), r, d.length, cor, seg=8, unico=unico)
    c.rotation_mode = "QUATERNION"; c.rotation_quaternion = d.to_track_quat("Z", "Y")
    return c

def trofeu(nome, loc, s=1.0):
    x, y, z = loc
    b = caixa(nome, (x, y, z), (0.7, 0.5, 0.25), (0.30, 0.20, 0.12, 1)); liso(b); b.scale = (s, s, s)
    h = cilindro(_id("haste"), (0, 0, 0), 0.08, 0.45, OURO, seg=12); filho(b, h); h.location = (0, 0, 0.35 / 1)
    c = cilindro(_id("taca"), (0, 0, 0), 0.18, 0.6, OURO, seg=20, r2=0.45); filho(b, c); c.location = (0, 0, 0.85); liso(c)
    for sx in (-1, 1):
        a = anel(_id("alcaT"), (0, 0, 0), 0.17, 0.04, OURO, seg=16, unico="alcaT"); filho(b, a); a.location = (sx * 0.45, 0, 0.9); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(OURO))
    return b

def tile_mapa(nome, loc, s=1.0, cores=((0.45, 0.75, 0.35, 1), (0.95, 0.82, 0.55, 1))):
    """Quadro de 'mapa' genérico: moldura escura com blocos coloridos (nada de mapa real de jogo)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    fr = caixa(_id("molduraM"), (0, 0, 0), (1.5, 0.1, 1.5), ESCURO); filho(v, fr); fr.location = (0, 0, 0)
    for i in range(3):
        for j in range(3):
            c = caixa(_id("blocoM"), (0, 0, 0), (0.42, 0.06, 0.42), cores[(i + j) % 2], unico=f"blocoM{(i + j) % 2}"); filho(v, c); c.location = ((i - 1) * 0.45, -0.06, (j - 1) * 0.45)
    return v

def degrau(nome, x, y, topo, larg=1.3, cor=AZUL):
    d = caixa(nome, (x, y, topo / 2), (larg, 1.2, topo), cor); liso(d); return d


# ---------------------------------------------------------------- modelos desta cena (genéricos)
def caixa_jogo(nome, loc, cor, s=1.0):
    """Estojo de jogo genérico: caixa fina colorida com faixa branca e '?' (sem capa/arte real)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("estojo"), (0, 0, 0), (0.75, 0.12, 1.0), cor); filho(v, b); b.location = (0, 0, 0); liso(b)
    fx = caixa(_id("faixaJ"), (0, 0, 0), (0.77, 0.13, 0.16), BRANCO, unico="faixaJ"); filho(v, fx); fx.location = (0, -0.005, 0.36)
    q = texto3d(_id("qJ"), "?", (0, 0, 0), 0.5, BRANCO, 0.04); filho(v, q); q.location = (0, -0.09, -0.08)
    return v

def cal(nome, loc, dia, mes, s=1.0, cor=VERMELHO):
    """Calendário de mesa com o dia escrito (texto 3D)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("calB"), (0, 0, 0), (1.2, 0.12, 1.3), BRANCO); filho(v, b); b.location = (0, 0, 0); liso(b)
    t = caixa(_id("calT"), (0, 0, 0), (1.22, 0.14, 0.34), cor); filho(v, t); t.location = (0, -0.02, 0.5)
    m = texto3d(_id("calM"), mes, (0, 0, 0), 0.26, BRANCO, 0.03); filho(v, m); m.location = (0, -0.12, 0.5)
    d = texto3d(_id("calD"), dia, (0, 0, 0), 0.62, ESCURO, 0.05); filho(v, d); d.location = (0, -0.1, -0.12)
    return v

def taca(nome, loc, s=1.0):
    """Taça genérica com estrela no topo (não é a estatueta de nenhum prêmio real)."""
    v = trofeu(nome, loc, s)
    st = esfera(_id("estrelaT"), (0, 0, 0), 0.16, AMARELO, sub=1); filho(v, st); st.location = (0, 0, 1.45); BRILHO.append(st.data.materials[0])
    return v

def medalha(nome, loc, s=1.0, cor=OURO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    fita = caixa(_id("fitaM"), (0, 0, 0), (0.22, 0.04, 0.4), AZUL, unico="fitaM"); filho(v, fita); fita.location = (0, 0.04, 0.32)
    d = cilindro(_id("discoM"), (0, 0, 0), 0.25, 0.07, cor, seg=24); filho(v, d); d.location = (0, 0, 0); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    BRILHO.append(d.data.materials[0])
    return v

def fa_(nome, loc, cor, s=1.0):
    """Torcedor genérico (cápsula + cabeça), braços para cima animáveis via escala."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("faC"), (0, 0, 0), 0.22, 0.35, cor); filho(v, c); c.location = (0, 0, 0.45)
    h = esfera(_id("faH"), (0, 0, 0), 0.22, PELE, sub=3, unico="pele"); filho(v, h); h.location = (0, 0, 1.0); liso(h)
    return v

def pular(ob, t0, t1, dz=0.25, periodo=0.35):
    z0 = ob.location.z; t = t0; k = 0
    while t < t1:
        ob.location.z = z0 + (dz if k % 2 else 0); ob.keyframe_insert("location", index=2, frame=f(t)); t += periodo / 2; k += 1
    ob.location.z = z0; ob.keyframe_insert("location", index=2, frame=f(t))

import cartoon as _ct
from cartoon import PELE
_ct.PLANOS["geral"] = (7.4, 1.2, 0.3)
cam, alvo, cam_key, plano = camera_cartoon(24)
PX = 0.85
CAPA = 1.3

# =====================================================================
# ZONA A (x = 0) — gancho: caixinha de jogo + taça; calendários 17 (INDICADO) e 19 (NA LOJA); '?' ; CTA (bloco 7)
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.30, 0.32, 0.55, 1), (0.22, 0.24, 0.44, 1), (0.55, 0.38, 0.85, 1))
tin = T(0, "indicado"); tdo = T(0, "dois"); tlo = T(0, "lojas"); tco = T(0, "Como"); tpo = T(0, "possível")
ped = caixa("pedA", (X + 1.9, 2.6, 0.7), (1.0, 0.9, 1.4), (0.85, 0.85, 0.90, 1)); liso(ped)
tA = taca("tacaA", (X + 1.9, 2.6, 1.55), 1.1)
jA = caixa_jogo("jogoA", (X + 0.4, 1.3, 2.9), TOKEN_CORES[1], 1.2); pop(jA, 0.0, 1.2, 0.3); visivel(jA, 0.0, t1 + 0.3)
c17 = cal("cal17", (X + 0.3, 1.5, 3.5), "17", "NOV", 0.8, AZUL); visivel(c17, max(CAPA, tin - 0.1), t1 + 0.3); pop(c17, max(CAPA, tin - 0.1), 0.8)
key(jA, "location", max(CAPA, tin - 0.1), (X + 0.4, 1.3, 2.9)); key(jA, "location", max(CAPA, tin - 0.1) + 0.4, (X + 0.3, 1.3, 2.0))
tIn = texto3d("txtIndicado", "INDICADO", (X + 0.3, 1.3, 4.35), 0.36, AZUL, 0.1); visivel(tIn, max(CAPA, tin), t1 + 0.3); pop(tIn, max(CAPA, tin), 1.0)
c19 = cal("cal19", (X + 1.75, 1.5, 3.5), "19", "NOV", 0.8, VERMELHO); visivel(c19, tdo - 0.1, t1 + 0.3); pop(c19, tdo - 0.1, 0.8)
tLo = texto3d("txtLoja", "NA LOJA", (X + 1.75, 1.3, 4.35), 0.36, VERMELHO, 0.1); visivel(tLo, tlo - 0.15, t1 + 0.3); pop(tLo, tlo - 0.15, 1.0)
iqA = interroga("iqA", (X + 1.05, 1.1, 2.4), 0.55, AMARELO); visivel(iqA, tco - 0.1, t1 + 0.3); pop(iqA, tco - 0.1, 1.0)
# CTA (bloco 7): taça no centro; check (MERECE) x X (NÃO)
t7 = S[7][0]; tme = T(7, "merece", 1); tna = T(7, "não", 1)
jC = caixa_jogo("jogoCTA", (X + 0.4, 1.3, 2.6), TOKEN_CORES[1], 1.1); visivel(jC, t7 - 0.3); pop(jC, t7 - 0.3, 1.1)
iqC = interroga("iqC", (X + 1.2, 1.2, 3.9), 0.5, AMARELO); visivel(iqC, t7 - 0.3, tme - 0.3); pop(iqC, t7 - 0.1, 1.0)
ckC = check("ckCTA", (X + 0.4, 1.1, 3.95), 1.0); visivel(ckC, tme - 0.3); pop(ckC, tme - 0.3, 1.0)
xC = xis("xCTA", (X + 1.9, 1.1, 3.95), 1.0); visivel(xC, tna - 0.3); pop(xC, tna - 0.3, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
espanto(px, tdo - 0.1, 1.3); pensar(px, tco, 1.5)
acenar(px, t7 + 0.1, 1.4); apontar(px, tme - 0.2, 1.2, "D", 70); apontar(px, tna - 0.2, 1.2, "D", 40)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tco - 0.2, (CX + 0.05, 1.8), "geral", altura=2.35); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.3)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — júri: '100+', globo; cédula secreta com 5 faixas (favoritos) que se embaralham; vai para a urna (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.25, 0.30, 0.55, 1))
tju = T(1, "júri"); tce = T(1, "cem"); tmu = T(1, "mundo"); tca = T(1, "Cada"); tcd = T(1, "cédula"); tse = T(1, "secreta"); tci = T(1, "cinco"); tsm = T(1, "sem"); tor = T(1, "ordem")
t100 = texto3d("t100", "100+", (X + 0.6, 1.3, 4.1), 0.6, AMARELO, 0.14); visivel(t100, t0 - 0.3, tca - 0.1); pop(t100, tce - 0.15, 1.0)
glob = esfera("globoB", (X + 0.6, 2.0, 2.7), 0.85, (0.25, 0.55, 0.95, 1), sub=3); liso(glob); visivel(glob, t0 - 0.3, tca - 0.1); pop(glob, t0, 1.0)
for k in range(7):
    a = random.uniform(0, 6.28); b = random.uniform(-0.9, 0.9)
    pt = (X + 0.6 + 0.8 * math.cos(b) * math.cos(a), 2.0 + 0.8 * math.cos(b) * math.sin(a) * 0.3 - 0.55, 2.7 + 0.8 * math.sin(b))
    c = esfera(_id("contB"), pt, 0.22, (0.35, 0.80, 0.40, 1), sub=1, unico="contB"); visivel(c, t0 - 0.3, tca - 0.1)
key(glob, "rotation_euler", t0, (0, 0, 0)); key(glob, "rotation_euler", tca, (0, 0, math.radians(60)))
for k in range(5):   # 'veículos': pequenos microfones ao redor do globo
    mk = cilindro(_id("micB"), (X - 0.2 + 0.45 * k, 1.2, 1.55), 0.09, 0.5, ESCURO, seg=10, unico="micB")
    hd = esfera(_id("micH"), (X - 0.2 + 0.45 * k, 1.2, 1.9), 0.14, CINZA, sub=2, unico="micH")
    for o in (mk, hd): visivel(o, tmu - 0.6, tca - 0.1); pop(o, tju + 0.1 * k, 1.0)
ced = caixa("cedula", (X + 0.9, 1.6, 2.9), (1.5, 0.08, 2.0), (0.98, 0.97, 0.92, 1)); visivel(ced, tca - 0.15); pop(ced, tca - 0.15, 1.0)
ZF = [3.55, 3.2, 2.85, 2.5, 2.15]
FAV = []
for k in range(5):
    fv = caixa(_id("fav"), (X + 0.9, 1.5, ZF[k]), (1.1, 0.06, 0.22), TOKEN_CORES[k], unico=f"fav{k}")
    visivel(fv, tci - 0.1 + 0.12 * k); pop(fv, tci - 0.1 + 0.12 * k, 1.0); FAV.append(fv)
t5 = texto3d("top5", "TOP 5", (X + 0.9, 1.3, 4.25), 0.4, VERDE, 0.12); visivel(t5, tci - 0.1); pop(t5, tci - 0.1, 1.0)
# 'sem ordem': as faixas trocam de lugar
perm = [3, 0, 4, 1, 2]
for k, fv in enumerate(FAV):
    key(fv, "location", tsm - 0.05, (X + 0.9, 1.5, ZF[k])); key(fv, "location", tor + 0.35, (X + 0.9, 1.5, ZF[perm[k]]))
# 'secreta': cadeado sobre a cédula
cad = caixa("cadB", (X + 1.55, 1.3, 2.0), (0.42, 0.12, 0.36), OURO); liso(cad); visivel(cad, tse - 0.1); pop(cad, tse - 0.1, 1.0)
arc = anel("cadArc", (X + 1.55, 1.3, 2.22), 0.13, 0.04, PRATA, seg=16); arc.rotation_euler = (math.radians(90), 0, 0); visivel(arc, tse - 0.1); pop(arc, tse - 0.1, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, tce - 0.2, 1.2, "D", 60); pensar(pxB, tse - 0.1, 1.3); apontar(pxB, tci - 0.2, 1.3, "D", 50); espanto(pxB, tsm - 0.1, 1.2)
plano(t0, (CX, 1.8), "geral", altura=2.3); plano(tca - 0.15, (CX + 0.05, 1.8), "geral", altura=2.35); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — contagem: 7 barras (cédulas por jogo); top 5 ganham check; 5ª e 6ª empatam ('='); a 6ª entra; '6' (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.85, 0.45, 0.35, 1))
tap = T(2, "aparecem"); tvi = T(2, "viram"); tem = T(2, "empate"); tli = T(2, "lista"); tcr = T(2, "cresce"); tes = T(2, "Este"); tsx = T(2, "seis")
quadroC = caixa("quadroC", (X + 1.1, 2.9, 3.0), (4.0, 0.12, 3.0), (0.96, 0.96, 0.92, 1))
HB = [1.76, 1.6, 1.48, 1.32, 1.12, 1.12, 0.64]; Z0 = 1.75
BX = [X + 0.25 + 0.42 * k for k in range(7)]
for k in range(7):
    m_, ob_, mm_ = barra(_id("barC"), BX[k], 2.3, Z0, HB[k], w=0.3, cor=TOKEN_CORES[k], moldura=(0.85, 0.85, 0.88, 1))
    encher(ob_, t0 - 0.05, tap + 0.6 + 0.08 * k, 0.0, 1.0)
    jk = caixa_jogo(_id("jogoC"), (BX[k], 2.0, Z0 - 0.35), TOKEN_CORES[k], 0.35)
for k in range(5):
    ck = check(_id("ckC"), (BX[k], 2.0, Z0 + HB[k] + 0.35), 0.38); pk = tvi - 0.1 + 0.08 * k if k < 4 else tvi - 0.1 + 0.32
    visivel(ck, pk); pop(ck, pk, 0.38)
eq = texto3d("eqC", "=", (BX[4] + 0.21, 2.0, Z0 + 1.12 + 0.3), 0.45, VERMELHO, 0.1); visivel(eq, tem - 0.1); pop(eq, tem - 0.1, 1.0)
ck6 = check("ck6", (BX[5], 2.0, Z0 + HB[5] + 0.35), 0.38); visivel(ck6, tcr - 0.1); pop(ck6, tcr - 0.1, 0.38)
x7 = xis("x7", (BX[6], 2.0, Z0 + HB[6] + 0.35), 0.3); visivel(x7, tvi + 0.3); pop(x7, tvi + 0.3, 1.0)
t6 = texto3d("t6", "6 NA DISPUTA", (X + 1.4, 1.6, 4.3), 0.38, AMARELO, 0.12); visivel(t6, tes - 0.1); pop(t6, tes - 0.1, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, t0 + 0.05, 1.3); apontar(pxC, tvi - 0.2, 1.2, "D", 60); espanto(pxC, tem - 0.1, 1.2); comemorar(pxC, tsx - 0.2, 1.3)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tem - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — prazo: portão vermelho '20 NOV'; caixinha anda e passa no dia 19; '1 DIA' (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.95, 0.60, 0.30, 1))
tpr = T(3, "prazo"); tve = T(3, "venda"); tvn = T(3, "vinte"); tgt = T(3, "GTA"); tsa = T(3, "saiu"); tdz = T(3, "dezenove"); ten = T(3, "Entrou"); tud = T(3, "dia", 1)
c20 = cal("cal20", (X + 1.8, 1.8, 3.5), "20", "NOV", 0.85, VERMELHO); visivel(c20, t0 - 0.3); pop(c20, max(t0, tvn - 0.2), 0.85)
caixa("posteD", (X + 1.25, 1.5, 1.2), (0.16, 0.16, 2.4), VERMELHO)
porta = caixa("portaD", (X + 1.25, 1.45, 2.1), (0.08, 0.08, 1.2), (0.98, 0.98, 0.98, 1))
tPz = texto3d("tPrazo", "PRAZO", (X + 1.25, 1.3, 2.85), 0.3, VERMELHO, 0.1); visivel(tPz, tpr - 0.1); pop(tPz, tpr - 0.1, 1.0)
jD = caixa_jogo("jogoD", (X - 0.2, 1.4, 2.2), TOKEN_CORES[1], 0.9); visivel(jD, t0 - 0.3); pop(jD, t0, 0.9)
c19d = cal("cal19d", (X + 0.0, 1.8, 3.6), "19", "NOV", 0.7, AZUL); visivel(c19d, tdz - 0.25); pop(c19d, tdz - 0.25, 0.7)
mover(jD, tsa - 0.1, tdz + 0.3, (X + 0.85, 1.4, 2.2))
mover(jD, ten - 0.1, ten + 0.45, (X + 1.75, 1.4, 2.2))
t1d = texto3d("t1dia", "1 DIA!", (X + 0.9, 1.2, 4.3), 0.5, VERDE, 0.12); visivel(t1d, tud - 0.2); pop(t1d, tud - 0.2, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, t0 + 0.05, 1.2); apontar(pxD, tvn - 0.2, 1.3, "D", 70); comemorar(pxD, ten - 0.05, 1.3)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(tgt - 0.1, (CX + 0.05, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — quem decide: barra JÚRI enche até 90%; barra VOCÊ só 10%; celular na mão do Pixel (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tjr = T(4, "júri"); tno = T(4, "noventa"); tvc = T(4, "Você"); tsi = T(4, "site"); tdzz = T(4, "dez")
mJ, bJ, mmJ = barra("barJuri", X + 0.4, 1.9, 1.6, 2.4, w=0.7, cor=AZUL); encher(bJ, tjr, tno + 0.6, 0.0, 0.9)
mV, bV, mmV = barra("barVoce", X + 1.5, 1.9, 1.6, 2.4, w=0.7, cor=LARANJA); encher(bV, tvc + 0.2, tdzz + 0.3, 0.0, 0.1)
visivel(bV, tvc - 0.1); visivel(mV, tvc - 0.1); pop(mV, tvc - 0.1, 1.0)
lJ = texto3d("lJuri", "JÚRI", (X + 0.4, 1.4, 2.6), 0.3, BRANCO, 0.08); visivel(lJ, tjr - 0.1); pop(lJ, tjr - 0.1, 1.0)
l90 = texto3d("l90", "90%", (X + 0.4, 1.4, 4.4), 0.42, AZUL, 0.12); visivel(l90, tno - 0.1); pop(l90, tno - 0.1, 1.0)
lV = texto3d("lVoce", "VOCÊ", (X + 1.5, 1.4, 2.95), 0.3, BRANCO, 0.08); visivel(lV, tvc - 0.1); pop(lV, tvc - 0.1, 1.0)
l10 = texto3d("l10", "10%", (X + 1.5, 1.4, 2.35), 0.42, LARANJA, 0.12); visivel(l10, tdzz - 0.15); pop(l10, tdzz - 0.15, 1.0)
cel = caixa("celE", (CX - 1.05, 0.0, 1.75), (0.32, 0.05, 0.55), ESCURO); liso(cel)
celT = caixa("celT", (CX - 1.05, -0.03, 1.75), (0.27, 0.02, 0.46), (0.30, 0.85, 1.0, 1), unico="celT"); BRILHO.append(celT.data.materials[0])
for o in (cel, celT): visivel(o, tsi - 0.5); pop(o, tsi - 0.5, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, t0 + 0.05, 1.3); apontar(pxE, tno - 0.2, 1.3, "D", 60); espanto(pxE, tdzz - 0.2, 1.2)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(tvc - 0.1, (CX + 0.05, 1.8), "geral", altura=2.35); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — Voz dos Jogadores: torcida pulando + megafone; barra 100% FÃS (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.95, 0.75, 0.40, 1))
tpu = T(5, "público"); tvz = T(5, "Voz"); tal = T(5, "Ali"); tcm = T(5, "cem"); tfa = T(5, "fãs")
FAS = []
for k in range(8):
    fx = X + 0.45 + 0.42 * (k % 4) + (0.2 if k >= 4 else 0); fy = 2.0 + (0.6 if k >= 4 else 0)
    ff = fa_(_id("fa"), (fx, fy, 1.0 if k >= 4 else 1.1), TOKEN_CORES[k], 0.95); FAS.append(ff)
    visivel(ff, t0 - 0.3); pop(ff, tpu - 0.2 + 0.06 * k, 0.95)
    pular(ff, tvz + 0.05 * k, t1 + 0.3, 0.22, 0.4)
mF, bF, mmF = barra("barFas", X + 2.3, 1.7, 1.4, 2.6, w=0.6, cor=VERDE); encher(bF, tcm - 0.1, tfa + 0.2, 0.0, 1.0)
visivel(bF, tal - 0.3); visivel(mF, tal - 0.3); pop(mF, tal - 0.3, 1.0)
t100f = texto3d("t100f", "100%", (X + 1.6, 1.3, 4.35), 0.42, VERDE, 0.12); visivel(t100f, tcm - 0.1); pop(t100f, tcm - 0.1, 1.0)
meg = cilindro("megaF", (X + 0.05, 0.1, 1.95), 0.1, 0.55, VERMELHO, seg=16, r2=0.28); meg.rotation_euler = (0, math.radians(75), 0); liso(meg)
visivel(meg, tvz - 0.2); pop(meg, tvz - 0.2, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
apontar(pxF, tpu - 0.2, 1.2, "D", 50); comemorar(pxF, tcm - 0.1, 1.3); comemorar(pxF, tfa + 0.2, 1.2)
plano(t0, (CX, 1.8), "geral", altura=2.3); plano(tal - 0.1, (CX + 0.05, 1.8), "geral", altura=2.35); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA G (x = 240) — festa: calendário 9 DEZ + cadeado; palco com holofotes e taça 10 DEZ; 8 medalhas (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[6]; X = 240; CX = X + 0.9
sala("G", X, (0.40, 0.42, 0.62, 1), (0.28, 0.30, 0.48, 1), (0.85, 0.35, 0.45, 1))
tvt = T(6, "votação"); tfe = T(6, "fecha"); trs = T(6, "resultado"); tft = T(6, "festa"); tla = T(6, "Los"); tgg = T(6, "GTA"); tli2 = T(6, "liderando"); tit = T(6, "oito")
c9 = cal("cal9", (X + 0.3, 1.5, 3.4), "9", "DEZ", 0.85, VERMELHO); visivel(c9, t0 - 0.3, trs + 0.2); pop(c9, t0, 0.85)
cadG = caixa("cadG", (X + 0.3, 1.2, 2.6), (0.5, 0.14, 0.42), OURO); liso(cadG); visivel(cadG, tfe - 0.1, trs + 0.2); pop(cadG, tfe - 0.1, 1.0)
arcG = anel("cadArcG", (X + 0.3, 1.2, 2.86), 0.15, 0.045, PRATA, seg=16); arcG.rotation_euler = (math.radians(90), 0, 0); visivel(arcG, tfe - 0.1, trs + 0.2); pop(arcG, tfe - 0.1, 1.0)
palco = caixa("palcoG", (X + 1.4, 2.6, 0.5), (3.6, 1.8, 1.0), (0.55, 0.20, 0.30, 1)); liso(palco)
cortina = caixa("cortG", (X + 1.4, 3.6, 3.2), (4.2, 0.2, 4.4), (0.70, 0.12, 0.18, 1))
taG = taca("tacaG", (X + 2.2, 2.4, 1.15), 1.0); visivel(taG, trs - 0.2); pop(taG, trs - 0.2, 1.0)
c10 = cal("cal10", (X + 2.4, 1.5, 3.4), "10", "DEZ", 0.75, AZUL); visivel(c10, tft - 0.2, tgg - 0.1); pop(c10, tft - 0.2, 0.75)
for k, dx in enumerate((-0.4, 3.2)):
    hol = cilindro(_id("holG"), (X + dx, 2.0, 4.6), 0.18, 0.5, ESCURO, seg=12, unico="holG"); hol.rotation_euler = (math.radians(35), 0, math.radians(-40 if k == 0 else 40))
    fe = cilindro(_id("feixeG"), (X + 2.2 + (dx - 2.2) * 0.45, 2.1, 3.1), 0.12, 2.6, (1.0, 0.95, 0.7, 1), seg=16, r2=0.55, unico="feixeG")
    fe.rotation_euler = (0, math.radians(25 if k == 0 else -25), 0); BRILHO.append(fe.data.materials[0])
    visivel(fe, tft - 0.2)
jG = caixa_jogo("jogoG", (X + 0.7, 1.6, 2.4), TOKEN_CORES[1], 0.9); visivel(jG, tgg - 0.2); pop(jG, tgg - 0.2, 0.9)
for k in range(8):
    md = medalha(_id("medG"), (X + 0.15 + 0.36 * (k % 4) + 0.85, 1.3, 3.0 + 0.0 + (0.62 if k < 4 else 0) + 0.25), 0.55)
    visivel(md, tit - 0.5 + 0.07 * k); pop(md, tit - 0.5 + 0.07 * k, 0.55)
t8 = texto3d("t8", "8", (X + 1.45, 1.2, 2.35), 0.7, AMARELO, 0.14); visivel(t8, tit - 0.1); pop(t8, tit - 0.1, 1.0)
pxG = pixel("pixelG", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxG["raiz"], 16); respirar(pxG, t0 - 0.3, t1 + 0.3)
apontar(pxG, tvt - 0.1, 1.2, "D", 50); espanto(pxG, tfe, 1.0); comemorar(pxG, tft - 0.1, 1.3); apontar(pxG, tli2 - 0.2, 1.3, "D", 60)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(trs - 0.2, (CX + 0.1, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.1, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# ---------- corte seco entre zonas + visibilidade por zona ----------
corte_seco(cam, alvo)
aplicar_zonas()
# ---------- render ----------
modo_cartoon(samples=int(os.environ.get("AMOSTRAS", "8")))
for m in set(BRILHO):
    b = m.node_tree.nodes.get("Principled BSDF")
    if b:
        b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value
        b.inputs["Emission Strength"].default_value = 0.8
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
    scn.render.use_overwrite = False   # retomada: quadros já prontos são pulados
    bpy.ops.render.render(animation=True)
else:
    print("FRAMES", scn.frame_end)

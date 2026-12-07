"""Série 2 — 'Como funciona um assalto grande no GTA 6?' (lote semanal 06/12, vídeo 4; post 08/12 10:00; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, brasão, uniforme real, personagem ou arte da Rockstar; SEM armas, tiro, refém ou sangue):
porta de cofre girando + "6 MISSÕES ANTES" + 6 cartões · quadro de planejamento com 6 cartões que ganham check ·
4 pinos coloridos com plaquinhas CHEFE/COFRE/COFRE/VOLANTE · cofre de treino + broca de brinquedo + câmera num cabo ·
relógio "QUASE 11 MIN" · sirene de alarme + 10 pilhas de "$" sumindo · caminhão de brinquedo (saída limpa) x ônibus na pista ·
CTA LIMPA x ÔNIBUS + martelo de juiz "NA VIDA REAL: CADEIA".
Base: cena_gta6_zerar_sem_crime.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_assalto.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(812)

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
CINZA_B = (0.46, 0.48, 0.52, 1); CINZA_E = (0.28, 0.29, 0.33, 1); TELA = (0.10, 0.16, 0.30, 1)
def mover(ob, t0, t1, p1, p0=None):
    if p0 is not None: key(ob, "location", t0, p0)
    else: ob.keyframe_insert("location", frame=f(t0))
    key(ob, "location", t1, p1)

def celular(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("ceC"), (0, 0, 0), (0.42, 0.06, 0.8), ESCURO, unico="ceC"); filho(v, c); liso(c)
    t = caixa(_id("ceT"), (0, 0, 0), (0.36, 0.02, 0.68), (0.95, 0.45, 0.70, 1), unico="ceT"); filho(v, t); t.location = (0, -0.04, 0)
    BRILHO.append(mat((0.95, 0.45, 0.70, 1), "ceT"))
    return v

import cartoon as _ct
_ct.PLANOS["geral"] = (7.4, 1.2, 0.3)
cam, alvo, cam_key, plano = camera_cartoon(24)
PX = 0.85
CAPA = 1.3
ZT = 4.05          # texto 3D do topo abaixo das pílulas (backlog 29/11)
CORES_P = [AZUL, VERMELHO, VERDE, ROXO, LARANJA]

from cartoon import PELE
random.seed(3011)
# ---------------------------------------------------------------- modelos reaproveitados de cena_gta6_cheats.py
def olho(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("olB"), (0, 0, 0), 0.4, BRANCO, sub=3, unico="olB"); filho(v, b); b.scale = (1.35, 0.5, 0.85); liso(b)
    i = cilindro(_id("olI"), (0, 0, 0), 0.2, 0.05, AZUL, seg=24, unico="olI"); filho(v, i); i.location = (0, -0.2, 0); i.rotation_euler = (math.radians(90), 0, 0)
    p = cilindro(_id("olP"), (0, 0, 0), 0.09, 0.05, ESCURO, seg=20, unico="olP"); filho(v, p); p.location = (0, -0.23, 0); p.rotation_euler = (math.radians(90), 0, 0)
    for sz in (-1, 1):
        c = caixa(_id("olC"), (0, 0, 0), (1.15, 0.08, 0.08), ESCURO, unico="olC"); filho(v, c); c.location = (0, -0.05, sz * 0.36)
    return v

def carrinho(nome, loc, cor, s=1.0, giroflex=False):
    """Carro genérico de brinquedo (sem marca, sem texto). Frente = +X local."""
    r = vazio(nome, loc); r.scale = (s,) * 3
    c = caixa(_id("carC"), (0, 0, 0), (2.4, 1.1, 0.55), cor, unico="carC" + str(cor[:3])); filho(r, c); c.location = (0, 0, 0.55); liso(c)
    cb = caixa(_id("carB"), (0, 0, 0), (1.2, 0.96, 0.5), (0.78, 0.92, 1.0, 1), unico="carB"); filho(r, cb); cb.location = (-0.15, 0, 1.05)
    for x in (-0.75, 0.75):
        rd = cilindro(_id("roda"), (0, 0, 0), 0.28, 1.2, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(r, rd); rd.location = (x, 0, 0.28)
    fr = caixa(_id("farol"), (0, 0, 0), (0.06, 0.8, 0.14), (1.0, 0.95, 0.6, 1), unico="farol"); filho(r, fr); fr.location = (1.21, 0, 0.6)
    if giroflex:
        pt = caixa(_id("carP"), (0, 0, 0), (0.4, 1.12, 0.12), AZUL, unico="carPorta"); filho(r, pt); pt.location = (0.05, 0, 0.62)
        for dy, cc in ((-0.22, VERMELHO), (0.22, AZUL)):
            g = caixa(_id("gir"), (0, 0, 0), (0.3, 0.38, 0.16), cc, unico="gir" + str(cc[0])); filho(r, g); g.location = (-0.15, dy, 1.38)
            BRILHO.append(mat(cc, "gir" + str(cc[0])))
    return r

def tenis(nome, loc, s=1.0, cor=VERDE):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("teC"), (0, 0, 0), (0.8, 0.35, 0.28), cor, unico="teC"); filho(v, c); liso(c)
    b = caixa(_id("teB"), (0, 0, 0), (0.85, 0.37, 0.1), BRANCO, unico="teB"); filho(v, b); b.location = (0, 0, -0.17)
    p = caixa(_id("teP"), (0, 0, 0), (0.35, 0.33, 0.25), cor, unico="teC"); filho(v, p); p.location = (-0.22, 0, 0.22)
    return v

def lupa(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("lupaA"), (0, 0, 0), 0.45, 0.07, ESCURO, seg=28, unico="lupaA"); filho(v, a); a.location = (0, 0, 0); a.rotation_euler = (math.radians(90), 0, 0)
    vd = cilindro(_id("lupaV"), (0, 0, 0), 0.42, 0.03, (0.75, 0.92, 1.0, 1), seg=28, unico="lupaV"); filho(v, vd); vd.location = (0, 0, 0); vd.rotation_euler = (math.radians(90), 0, 0)
    c = cilindro(_id("lupaC"), (0, 0, 0), 0.07, 0.6, LARANJA, seg=10, unico="lupaC"); filho(v, c); c.location = (0.45, 0, -0.45); c.rotation_euler = (0, math.radians(45), 0)
    return v

def piscar(ob, t0, t1, periodo=0.4):
    jan = []; t = t0
    while t < t1:
        jan.append((t, min(t1, t + periodo * 0.55))); t += periodo
    visivel_janelas(ob, jan)

def relogio(nome, loc, s=1.0):
    """Relógio de parede genérico. Devolve (raiz, ponteiro)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("rlD"), (0, 0, 0), 0.5, 0.12, BRANCO, seg=32, unico="rlD"); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("rlA"), (0, 0, 0), 0.5, 0.06, AZUL, seg=32, unico="rlA"); filho(v, a); a.rotation_euler = (math.radians(90), 0, 0)
    for k in range(4):
        m = caixa(_id("rlM"), (0, 0, 0), (0.06, 0.04, 0.1), ESCURO, unico="rlM"); filho(v, m); ang = k * math.pi / 2; m.location = (0.38 * math.sin(ang), -0.08, 0.38 * math.cos(ang))
    pv = vazio(_id("rlP")); filho(v, pv); pv.location = (0, -0.09, 0)
    p = caixa(_id("rlPt"), (0, 0, 0), (0.05, 0.03, 0.34), ESCURO, unico="rlM"); filho(pv, p); p.location = (0, 0, 0.15)
    return v, pv

# ---------------------------------------------------------------- modelos novos desta cena (genéricos, sem marca, sem armas)
def predio(nome, loc, dim=(0.9, 0.6, 2.0), cor=ROSA):
    """Prédio genérico com janelas acesas na frente."""
    v = vazio(nome, loc)
    c = caixa(_id("prC"), (0, 0, 0), dim, cor, unico="prC" + str(cor[:3])); filho(v, c); c.location = (0, 0, dim[2] / 2); liso(c)
    for i in range(2):
        for j in range(4):
            w = caixa(_id("prJ"), (0, 0, 0), (0.16, 0.04, 0.22), (0.95, 0.90, 0.55, 1), unico="prJ"); filho(v, w)
            w.location = (-dim[0] / 4 + i * dim[0] / 2, -dim[1] / 2 - 0.01, 0.35 + j * (dim[2] - 0.5) / 4)
    BRILHO.append(mat((0.95, 0.90, 0.55, 1), "prJ"))
    return v

def arbusto(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx, dz, r in ((-0.3, 0.25, 0.32), (0.0, 0.42, 0.40), (0.32, 0.25, 0.32)):
        b = esfera(_id("abB"), (0, 0, 0), r, (0.20, 0.62, 0.28, 1), sub=2, unico="abB"); filho(v, b); b.location = (dx, 0, dz); liso(b)
    return v

def cao(nome, loc, s=1.0, cor=(0.62, 0.42, 0.22, 1)):
    """Cão de desenho genérico, de perfil, olhando para -X (esquerda). Devolve (raiz, cabeça)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("caoC"), (0, 0, 0), 0.22, 0.55, cor, unico="caoC"); filho(v, c); c.location = (0, 0, 0.55); c.rotation_euler = (0, math.radians(90), 0)
    for dx in (-0.3, 0.3):
        for dy in (-0.12, 0.12):
            p = cilindro(_id("caoP"), (0, 0, 0), 0.06, 0.4, cor, seg=8, unico="caoC"); filho(v, p); p.location = (dx, dy, 0.2)
    cb = vazio(_id("caoCb")); filho(v, cb); cb.location = (-0.5, 0, 0.8)
    h = esfera(_id("caoH"), (0, 0, 0), 0.22, cor, sub=3, unico="caoC"); filho(cb, h); liso(h)
    fo = esfera(_id("caoF"), (0, 0, 0), 0.12, (0.85, 0.70, 0.50, 1), sub=2, unico="caoFo"); filho(cb, fo); fo.location = (-0.2, 0, -0.06); liso(fo)
    na = esfera(_id("caoN"), (0, 0, 0), 0.06, ESCURO, sub=2, unico="caoN"); filho(cb, na); na.location = (-0.31, 0, -0.03)
    for dy in (-0.14, 0.14):
        o = caixa(_id("caoO"), (0, 0, 0), (0.12, 0.06, 0.26), (0.35, 0.22, 0.12, 1), unico="caoO"); filho(cb, o); o.location = (0.05, dy, 0.18); o.rotation_euler = (0, math.radians(-20), 0)
    ol = esfera(_id("caoOl"), (0, 0, 0), 0.04, ESCURO, sub=1, unico="caoN"); filho(cb, ol); ol.location = (-0.12, -0.18, 0.06)
    cd = cilindro(_id("caoR"), (0, 0, 0), 0.04, 0.35, cor, seg=6, unico="caoC"); filho(v, cd); cd.location = (0.48, 0, 0.8); cd.rotation_euler = (0, math.radians(-40), 0)
    co = caixa(_id("caoCo"), (0, 0, 0), (0.08, 0.46, 0.1), AZUL, unico="caoCo"); filho(v, co); co.location = (-0.32, 0, 0.68)
    return v, cb

def pegada(nome, loc, cor=(0.30, 0.20, 0.12, 1)):
    v = vazio(nome, loc)
    a = cilindro(_id("pgA"), (0, 0, 0), 0.07, 0.02, cor, seg=10, unico="pg" + str(cor[0])); filho(v, a)
    for k in range(3):
        d = cilindro(_id("pgD"), (0, 0, 0), 0.03, 0.02, cor, seg=8, unico="pg" + str(cor[0])); filho(v, d); d.location = (-0.09, -0.07 + 0.07 * k, 0)
    return v

def seta_h(nome, loc, para_direita=True, cor=AMARELO, s=0.4):
    """Seta deitada (horizontal) para a direita ou esquerda."""
    a = seta3d(nome, 1.0, cor); a.location = loc
    a.rotation_euler = (0, math.radians(90 if para_direita else -90), 0); BRILHO.append(a.data.materials[0])
    return a

def figura(nome, loc, cor, s=1.0, brilho=False):
    """Silhueta genérica (pino com cabeça), sem uniforme nem acessório."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("fgC"), (0, 0, 0), 0.2, 0.4, cor, unico="fg" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.42)
    h = esfera(_id("fgH"), (0, 0, 0), 0.2, cor, sub=3, unico="fg" + str(cor[:3])); filho(v, h); h.location = (0, 0, 0.98); liso(h)
    if brilho: BRILHO.append(mat(cor, "fg" + str(cor[:3])))
    return v

def faixas_pista(X, y, z, t0, t1, n=4, larg=4.4, vel=5.0):
    """Faixas brancas da pista correndo para a esquerda (sensação de velocidade)."""
    obs = []
    for k in range(n):
        fx = caixa(_id("faixa"), (X, y, z), (0.45, 0.12, 0.02), BRANCO, unico="faixa"); obs.append(fx)
        x0 = X - larg / 2 + (k + 0.5) * larg / n
        t = t0; per = larg / vel
        while t < t1:
            u = ((t - t0) * vel) % larg
            key(fx, "location", t, (X + larg / 2 - ((x0 - X + larg / 2 + u) % larg), y, z), interp="LINEAR")
            t += 0.1
    return obs


# ---------------------------------------------------------------- modelos novos desta cena (genéricos, sem marca, sem armas)
def placa(nome, loc, larg=2.2, alt=1.0, cor=BRANCO, borda=ESCURO):
    """Placa/quadro em pé (frente para -Y)."""
    v = vazio(nome, loc)
    b = caixa(_id("plB"), (0, 0, 0), (larg + 0.12, 0.08, alt + 0.12), borda, unico="plB" + str(borda[:3])); filho(v, b)
    c = caixa(_id("plC"), (0, 0, 0), (larg, 0.1, alt), cor, unico="plC" + str(cor[:3])); filho(v, c); c.location = (0, -0.02, 0)
    return v

def cela(nome, loc, larg=1.6, alt=1.9, n=6):
    """Grade de cela de desenho (barras + travessas)."""
    v = vazio(nome, loc)
    for k in range(n):
        g = cilindro(_id("grB"), (0, 0, 0), 0.04, alt, CINZA, seg=8, unico="grB"); filho(v, g); g.location = (-larg / 2 + k * larg / (n - 1), 0, alt / 2)
    for z in (0.05, alt - 0.05, alt * 0.55):
        t = caixa(_id("grT"), (0, 0, 0), (larg + 0.1, 0.08, 0.08), CINZA_E, unico="grT"); filho(v, t); t.location = (0, 0, z)
    return v

def ficha(nome, loc, s=1.0):
    """Folha de ficha: papel + linhas + mancha escura."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    p = caixa(_id("fiP"), (0, 0, 0), (0.8, 0.04, 1.05), BRANCO, unico="fiP"); filho(v, p)
    for k in range(4):
        l = caixa(_id("fiL"), (0, 0, 0), (0.55, 0.02, 0.05), CINZA, unico="fiL"); filho(v, l); l.location = (0.05, -0.03, 0.3 - k * 0.18)
    f_ = esfera(_id("fiF"), (0, 0, 0), 0.12, AZUL, sub=2, unico="fiF"); filho(v, f_); f_.location = (-0.22, -0.03, 0.32); f_.scale = (1, 0.2, 1.2)
    return v

def mancha(nome, loc, s=1.0):
    m = esfera(nome, loc, 0.28 * s, ESCURO, sub=2, unico="mancha"); m.scale = (1.3, 0.12, 0.9); return m

def cartao(nome, loc, cor, s=1.0):
    """Cartão de missão: retângulo colorido com 'faixas' de texto."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("caC"), (0, 0, 0), (0.62, 0.06, 0.42), cor, unico="caC" + str(cor[:3])); filho(v, c); liso(c)
    for k in range(2):
        l = caixa(_id("caL"), (0, 0, 0), (0.42 - k * 0.12, 0.02, 0.05), BRANCO, unico="caL"); filho(v, l); l.location = (-0.04, -0.04, 0.08 - k * 0.14)
    return v

def cofre(nome, loc, s=1.0):
    """Porta de cofre de banco genérica (redonda, com volante)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("cfD"), (0, 0, 0), 0.6, 0.18, PRATA, seg=32, unico="cfD"); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("cfA"), (0, 0, 0), 0.6, 0.06, CINZA_E, seg=32, unico="cfA"); filho(v, a); a.rotation_euler = (math.radians(90), 0, 0)
    w = vazio(_id("cfW")); filho(v, w); w.location = (0, -0.12, 0)
    for ang in (0, 60, 120):
        r = caixa(_id("cfR"), (0, 0, 0), (0.7, 0.05, 0.06), OURO, unico="cfR"); filho(w, r); r.rotation_euler = (0, math.radians(ang), 0)
    return v, w

def corrente(nome, loc, n=5, passo=0.42):
    v = vazio(nome, loc)
    for k in range(n):
        e = anel(_id("crE"), (0, 0, 0), 0.16, 0.04, OURO, seg=16, unico="crE"); filho(v, e); e.location = (k * passo - (n - 1) * passo / 2, 0, 0)
        e.rotation_euler = (math.radians(90) if k % 2 == 0 else 0, 0, 0)
    return v

def cofrinho(nome, loc, s=1.0):
    """Porquinho de moedas genérico."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("pqC"), (0, 0, 0), 0.5, ROSA, sub=3, unico="pqC"); filho(v, c); c.scale = (1.25, 0.9, 0.9); c.location = (0, 0, 0.6); liso(c)
    fo = cilindro(_id("pqF"), (0, 0, 0), 0.16, 0.14, (1.0, 0.62, 0.78, 1), seg=16, unico="pqF"); filho(v, fo); fo.location = (-0.66, 0, 0.62); fo.rotation_euler = (0, math.radians(90), 0)
    for dx in (-0.3, 0.3):
        for dy in (-0.2, 0.2):
            p = cilindro(_id("pqP"), (0, 0, 0), 0.08, 0.3, ROSA, seg=8, unico="pqC"); filho(v, p); p.location = (dx, dy, 0.15)
    r = caixa(_id("pqR"), (0, 0, 0), (0.3, 0.06, 0.04), ESCURO, unico="pqR"); filho(v, r); r.location = (0, 0, 1.05)
    return v

def moeda(nome, loc, s=1.0):
    m = cilindro(nome, loc, 0.2 * s, 0.06 * s, OURO, seg=20, unico="moedaO"); m.rotation_euler = (math.radians(90), 0, 0); BRILHO.append(m.data.materials[0]); return m

def cadeado(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cdC"), (0, 0, 0), (0.5, 0.2, 0.42), OURO, unico="cdC"); filho(v, c); liso(c)
    a = anel(_id("cdA"), (0, 0, 0), 0.17, 0.05, CINZA, seg=20, unico="cdA"); filho(v, a); a.location = (0, 0, 0.24); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(OURO, "cdC"))
    return v

def trofeu(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("trB"), (0, 0, 0), (0.6, 0.4, 0.2), ESCURO, unico="trB"); filho(v, b); b.location = (0, 0, 0.1)
    h = cilindro(_id("trH"), (0, 0, 0), 0.07, 0.35, OURO, seg=10, unico="trO"); filho(v, h); h.location = (0, 0, 0.37)
    t = cilindro(_id("trT"), (0, 0, 0), 0.18, 0.5, OURO, seg=20, r2=0.36, unico="trO"); filho(v, t); t.location = (0, 0, 0.78)
    for dx in (-1, 1):
        a = anel(_id("trA"), (0, 0, 0), 0.14, 0.035, OURO, seg=14, unico="trO"); filho(v, a); a.location = (dx * 0.38, 0, 0.85); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(OURO, "trO"))
    return v

def disquete(nome, loc, s=1.0):
    """Ícone de salvar (disquete genérico)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("dqC"), (0, 0, 0), (0.9, 0.1, 0.9), AZUL, unico="dqC"); filho(v, c); liso(c)
    e = caixa(_id("dqE"), (0, 0, 0), (0.5, 0.04, 0.26), PRATA, unico="dqE"); filho(v, e); e.location = (0.05, -0.06, 0.28)
    r = caixa(_id("dqR"), (0, 0, 0), (0.6, 0.04, 0.36), BRANCO, unico="dqR"); filho(v, r); r.location = (0, -0.06, -0.18)
    return v

def claquete(nome, loc, s=1.0):
    """Claquete de cinema genérica: 'cena pronta'. Devolve (raiz, tampa)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("clC"), (0, 0, 0), (1.0, 0.08, 0.7), ESCURO, unico="clC"); filho(v, c)
    for k in range(3):
        l = caixa(_id("clL"), (0, 0, 0), (0.7, 0.02, 0.05), BRANCO, unico="clL"); filho(v, l); l.location = (0, -0.05, 0.15 - k * 0.18)
    p = vazio(_id("clP")); filho(v, p); p.location = (-0.5, 0, 0.38)
    t = caixa(_id("clT"), (0, 0, 0), (1.0, 0.08, 0.16), BRANCO, unico="clT"); filho(p, t); t.location = (0.5, 0, 0.06)
    for k in range(4):
        d = caixa(_id("clD"), (0, 0, 0), (0.1, 0.09, 0.17), ESCURO, unico="clC"); filho(p, d); d.location = (0.15 + k * 0.25, -0.01, 0.06); d.rotation_euler = (0, math.radians(25), 0)
    return v, p

def seta_volta(nome, loc, s=1.0, cor=VERDE):
    """Seta circular de 'voltar' (anel aberto + ponta)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(9):
        ang = math.radians(40 + k * 32)
        b = caixa(_id("svB"), (0, 0, 0), (0.12, 0.08, 0.2), cor, unico="sv" + str(cor[:3])); filho(v, b)
        b.location = (0.45 * math.cos(ang), 0, 0.45 * math.sin(ang)); b.rotation_euler = (0, -ang, 0)
    pt = cilindro(_id("svP"), (0, 0, 0), 0.18, 0.3, cor, seg=3, r2=0.0, unico="sv" + str(cor[:3])); filho(v, pt)
    pt.location = (0.45 * math.cos(math.radians(40)), 0, 0.45 * math.sin(math.radians(40)) - 0.05); pt.rotation_euler = (0, math.radians(180), 0)
    BRILHO.append(mat(cor, "sv" + str(cor[:3])))
    return v


# ---------------------------------------------------------------- modelos novos desta cena (genéricos, sem marca, sem armas)
VERDE_D = (0.25, 0.62, 0.32, 1)
def pilha(nome, loc, s=1.0):
    """Pilha de cédulas de desenho (bloco verde + cinta branca + '$')."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("piC"), (0, 0, 0), (0.55, 0.32, 0.26), VERDE_D, unico="piC"); filho(v, c); c.location = (0, 0, 0.13); liso(c)
    b = caixa(_id("piB"), (0, 0, 0), (0.12, 0.34, 0.27), BRANCO, unico="piB"); filho(v, b); b.location = (0, 0, 0.13)
    return v

def onibus(nome, loc, cor=AMARELO, s=1.0):
    """Ônibus genérico de brinquedo (sem marca nem texto). Frente = +X local."""
    r = vazio(nome, loc); r.scale = (s,) * 3
    c = caixa(_id("onC"), (0, 0, 0), (3.6, 1.2, 1.3), cor, unico="onC" + str(cor[:3])); filho(r, c); c.location = (0, 0, 0.95); liso(c)
    for k in range(5):
        j = caixa(_id("onJ"), (0, 0, 0), (0.5, 1.22, 0.45), (0.78, 0.92, 1.0, 1), unico="carB"); filho(r, j); j.location = (-1.3 + k * 0.62, 0, 1.25)
    for x in (-1.1, 1.1):
        rd = cilindro(_id("roda"), (0, 0, 0), 0.32, 1.25, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(r, rd); rd.location = (x, 0, 0.32)
    fr = caixa(_id("farol"), (0, 0, 0), (0.06, 0.9, 0.16), (1.0, 0.95, 0.6, 1), unico="farol"); filho(r, fr); fr.location = (1.81, 0, 0.6)
    return r

def caminhao_fuga(nome, loc, cor=BRANCO, s=1.0):
    """Caminhão-baú genérico de brinquedo (sem marca). Frente = +X local."""
    r = vazio(nome, loc); r.scale = (s,) * 3
    b = caixa(_id("cmB"), (0, 0, 0), (2.2, 1.2, 1.5), cor, unico="cmB" + str(cor[:3])); filho(r, b); b.location = (-0.4, 0, 1.1); liso(b)
    c = caixa(_id("cmC"), (0, 0, 0), (0.9, 1.15, 1.0), AZUL, unico="cmC"); filho(r, c); c.location = (1.2, 0, 0.85); liso(c)
    j = caixa(_id("cmJ"), (0, 0, 0), (0.06, 0.9, 0.4), (0.78, 0.92, 1.0, 1), unico="carB"); filho(r, j); j.location = (1.66, 0, 1.05)
    for x in (-1.0, 0.0, 1.2):
        rd = cilindro(_id("roda"), (0, 0, 0), 0.3, 1.25, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(r, rd); rd.location = (x, 0, 0.3)
    return r

def broca(nome, loc, s=1.0):
    """Furadeira de brinquedo de lado (ponta para +X). Devolve (raiz, ponta giratória)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = cilindro(_id("brC"), (0, 0, 0), 0.22, 0.9, LARANJA, seg=16, unico="brC"); filho(v, c); c.rotation_euler = (0, math.radians(90), 0); liso(c)
    m = caixa(_id("brM"), (0, 0, 0), (0.25, 0.3, 0.6), ESCURO, unico="brM"); filho(v, m); m.location = (-0.15, 0, -0.38)
    p = vazio(_id("brP")); filho(v, p); p.location = (0.45, 0, 0)
    pt = cilindro(_id("brPt"), (0, 0, 0), 0.07, 0.6, PRATA, seg=6, r2=0.0, unico="brPt"); filho(p, pt); pt.location = (0.3, 0, 0); pt.rotation_euler = (0, math.radians(90), 0)
    return v, p

def camera_cabo(nome, loc, s=1.0):
    """Câmera pequena na ponta de um cabo (sonda de minigame)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    e = esfera(_id("cbE"), (0, 0, 0), 0.16, ESCURO, sub=2, unico="cbE"); filho(v, e); liso(e)
    l = cilindro(_id("cbL"), (0, 0, 0), 0.08, 0.05, CIANO, seg=16, unico="cbL"); filho(v, l); l.location = (0, -0.16, 0); l.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(CIANO, "cbL"))
    pts = [(0, 0, 0), (0.35, 0, -0.25), (0.55, 0, -0.65), (0.9, 0, -0.9)]
    for a, b in zip(pts, pts[1:]):
        k = cabo(_id("cbF"), a, b, 0.04, ESCURO, unico="cbF"); filho(v, k)
    return v

def sirene(nome, loc, s=1.0):
    """Sirene de alarme de desenho. Devolve (raiz, cúpula)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = cilindro(_id("srB"), (0, 0, 0), 0.4, 0.2, ESCURO, seg=20, unico="srB"); filho(v, b)
    d = esfera(_id("srD"), (0, 0, 0), 0.34, (0.55, 0.12, 0.12, 1), sub=3, unico="srD"); filho(v, d); d.location = (0, 0, 0.2); d.scale = (1, 1, 0.9); liso(d)
    return v, d

def sirene_acesa(nome, loc, s=1.0):
    v = esfera(nome, loc, 0.36 * s, VERMELHO, sub=3, unico="srAcesa"); liso(v); BRILHO.append(mat(VERMELHO, "srAcesa")); return v

def volante(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("vlA"), (0, 0, 0), 0.3, 0.05, ESCURO, seg=24, unico="vlA"); filho(v, a); a.rotation_euler = (math.radians(90), 0, 0)
    for ang in (0, 120, 240):
        r = caixa(_id("vlR"), (0, 0, 0), (0.3, 0.04, 0.05), CINZA, unico="vlR"); filho(v, r); r.rotation_euler = (0, math.radians(ang), 0); r.location = (0.15 * math.cos(math.radians(ang)), 0, -0.15 * math.sin(math.radians(ang)))
    return v

# =====================================================================
# ZONA A (x = 0) — gancho: cofre girando + "6 MISSÕES ANTES" + 6 cartões; "SÓ ENTRAR?" + X; "NADA DISSO". CTA: LIMPA x ÔNIBUS
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tse = T(0, "seis", 1); tmi = T(0, "missões"); tcf = T(0, "cofre"); tso = T(0, "Só"); ten = T(0, "entrar"); tdi = T(0, "dinheiro"); tnd = T(0, "Nada")
cfA, cwA = cofre("cofreA", (X + 1.25, 1.6, 2.15), 1.1); visivel(cfA, 0.0, t1 + 0.3); pop(cfA, 0.05, 1.1)
key(cwA, "rotation_euler", 0.0, (0, 0, 0)); key(cwA, "rotation_euler", t1 + 0.3, (0, math.radians(400), 0))
l6A = texto3d("l6Missoes", "6 MISSÕES ANTES", (X + 1.0, 1.3, 3.35), 0.28, AMARELO, 0.08); visivel(l6A, 0.0, tso - 0.1); pop(l6A, 0.15, 1.0)
for k in range(6):
    cc = cartao(_id("cartA"), (X + 0.05 + k * 0.48, 1.2, 0.35), CORES_P[k % 5], 0.75); visivel(cc, 0.2 + 0.12 * k, t1 + 0.3); pop(cc, 0.2 + 0.12 * k, 0.75)
lsA = texto3d("lSoEntrar", "SÓ ENTRAR E PEGAR?", (X + 1.0, 1.3, 3.35), 0.22, BRANCO, 0.06); visivel(lsA, tso - 0.1, tnd - 0.05); pop(lsA, tso - 0.1, 1.0)
for k in range(3):
    pa = pilha(_id("pilhaA"), (X + 0.75 + k * 0.5, 1.15, 0.95), 0.9); visivel(pa, tdi - 0.2, tnd); pop(pa, tdi - 0.2 + 0.06 * k, 0.9)
xA = xis("xA", (X + 1.25, 1.0, 2.15), 1.4); visivel(xA, tnd - 0.1, t1 + 0.3); pop(xA, tnd - 0.1, 1.4)
lnA = texto3d("lNadaDisso", "NADA DISSO", (X + 1.0, 1.3, 3.35), 0.34, VERMELHO, 0.1); visivel(lnA, tnd - 0.05, t1 + 0.3); pop(lnA, tnd - 0.05, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tve = T(7, "vence"); tpl = T(7, "planeja"); tvi = T(7, "vida"); tca = T(7, "cadeia"); tvc = T(7, "você"); tli = T(7, "limpa"); ton = T(7, "ônibus"); tco = T(7, "Comenta")
lvC = texto3d("lVence", "VENCE QUEM PLANEJA", (X + 1.0, 1.2, 3.35), 0.22, VERDE, 0.06); visivel(lvC, t7 - 0.3, tvi - 0.1); pop(lvC, tve - 0.2, 1.0)
qdC = placa("quadroCTA", (X + 1.25, 1.75, 2.15), 2.4, 1.4, (0.20, 0.32, 0.30, 1), (0.55, 0.36, 0.20, 1)); visivel(qdC, t7 - 0.3, tvi - 0.1); pop(qdC, t7, 1.0)
for k in range(6):
    ck = check(_id("ckCTA"), (X + 0.45 + (k % 3) * 0.8, 1.6, 2.5 - (k // 3) * 0.6), 0.5); visivel(ck, tpl - 0.3 + 0.05 * k, tvi - 0.1); pop(ck, tpl - 0.3 + 0.05 * k, 0.5)
mjC, pvC = martelo_juiz("marteloCTA", 0.35); mjC.location = (X + 1.25, 1.6, 0.07); visivel(mjC, tvi - 0.2, tvc - 0.1); pop(mjC, tvi - 0.2, 1.0)
key(pvC, "rotation_euler", tca - 0.45, (math.radians(-35), 0, 0)); key(pvC, "rotation_euler", tca - 0.1, (0, 0, 0))
lrC = texto3d("lVidaReal", "NA VIDA REAL: CADEIA", (X + 1.0, 1.2, 3.35), 0.2, VERMELHO, 0.06); visivel(lrC, tvi - 0.2, tvc - 0.1); pop(lrC, tvi - 0.2, 1.0)
peC1 = caixa("pedC1", (X + 0.35, 1.5, 0.3), (1.5, 1.0, 0.6), (0.96, 0.92, 0.85, 1)); liso(peC1); visivel(peC1, tvc - 0.1)
peC2 = caixa("pedC2", (X + 2.15, 1.5, 0.3), (1.5, 1.0, 0.6), (0.96, 0.92, 0.85, 1)); liso(peC2); visivel(peC2, tvc - 0.1)
cmC = caminhao_fuga("caminhaoCTA", (X + 0.35, 1.5, 0.6), BRANCO, 0.4); visivel(cmC, tvc - 0.1); pop(cmC, tli - 0.2, 0.4)
onC = onibus("onibusCTA", (X + 2.15, 1.5, 0.6), AMARELO, 0.4); visivel(onC, tvc - 0.1); pop(onC, ton - 0.2, 0.4)
llC = texto3d("lLimpa", "LIMPA", (X + 0.35, 1.2, 2.5), 0.3, VERDE, 0.1); visivel(llC, tvc - 0.1); pop(llC, tli - 0.25, 1.0)
loC = texto3d("lOnibus", "ÔNIBUS", (X + 2.15, 1.2, 2.5), 0.3, LARANJA, 0.1); visivel(loC, tvc - 0.1); pop(loC, ton - 0.25, 1.0)
iqC = interroga("iqCTA", (X + 1.25, 1.3, 3.35), 0.35, AMARELO); visivel(iqC, tvc - 0.1); pop(iqC, tvc, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
acenar(px, 0.05, 1.0); apontar(px, tmi - 0.2, 1.0, "D", 40); pensar(px, tso, 1.0); espanto(px, tnd - 0.1, 1.0)
comemorar(px, tpl - 0.2, 1.0); espanto(px, tca - 0.3, 1.0); apontar(px, tli - 0.2, 1.0, "D", 30); apontar(px, ton - 0.2, 1.0, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tso, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: o plano. Pino roxo (o chefe); quadro com 6 cartões; banco de desenho; checks "TUDO PRONTO" (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.75, 0.78, 0.82, 1), (0.58, 0.60, 0.66, 1), (0.30, 0.34, 0.48, 1))
tpc = T(1, "Peça"); tra = T(1, "Raul"); teq = T(1, "equipe"); tba = T(1, "banco"); tgo = T(1, "golpe"); tpr = T(1, "preparação"); tpo = T(1, "pronta")
tP1 = texto3d("tPeca1", "PEÇA 1: O PLANO", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
qdB = placa("quadroB", (X + 1.45, 1.75, 2.15), 2.2, 1.5, (0.20, 0.32, 0.30, 1), (0.55, 0.36, 0.20, 1)); visivel(qdB, t0 - 0.3); pop(qdB, t0, 1.0)
for k in range(6):
    i, j = k % 3, k // 3
    cc = cartao(_id("cartB"), (X + 0.8 + i * 0.65, 1.65, 2.5 - j * 0.65), CORES_P[k % 5], 0.9); visivel(cc, t0 + 0.1 * k); pop(cc, t0 + 0.1 * k, 0.9)
    ck = check(_id("ckB"), (X + 0.8 + i * 0.65, 1.5, 2.5 - j * 0.65), 0.45); visivel(ck, tpr + 0.08 * k); pop(ck, tpr + 0.08 * k, 0.45)
fgB = figura("pinoB", (X + 0.55, 1.2, 0.0), ROXO, 1.0); visivel(fgB, tra - 0.2); pop(fgB, tra - 0.2, 1.0)
for k, cor in enumerate((ROSA, LARANJA, AZUL)):
    fg = figura(_id("pinoEqB"), (X + 1.3 + k * 0.5, 1.2, 0.0), cor, 0.7); visivel(fg, teq - 0.2 + 0.08 * k); pop(fg, teq - 0.2 + 0.08 * k, 0.7)
pdB = predio("bancoB", (X + 2.65, 1.3, 0.0), (0.9, 0.6, 1.4), CINZA_B); visivel(pdB, tba - 0.2); pop(pdB, tba - 0.2, 1.0)
lbB = texto3d("lBanco", "O BANCO", (X + 1.0, 1.2, 3.4), 0.3, CIANO, 0.08); visivel(lbB, tba - 0.2, tgo - 0.1); pop(lbB, tba - 0.2, 1.0)
ltB = texto3d("lTudoPronto", "SÓ COM TUDO PRONTO", (X + 1.0, 1.2, 3.4), 0.22, VERDE, 0.06); visivel(ltB, tgo - 0.1); pop(ltB, tgo - 0.1, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tpc, 1.0); apontar(pxB, tra - 0.2, 1.0, "D", 30); apontar(pxB, tba - 0.2, 1.0, "D", 50); comemorar(pxB, tpo - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tba, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: a equipe. 4 pinos com plaquinhas CHEFE / COFRE / COFRE / VOLANTE (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tra = T(2, "Raul"); tlu = T(2, "Lucia"); tni = T(2, "Nicole"); tcf = T(2, "cofre"); tfe = T(2, "Felipe"); tvo = T(2, "volante")
tP2 = texto3d("tPeca2", "PEÇA 2: A EQUIPE", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
EQ = [(ROXO, "CHEFE", tra), (ROSA, "COFRE", tlu), (LARANJA, "COFRE", tni), (AZUL, "VOLANTE", tfe)]
for k, (cor, rot, tt) in enumerate(EQ):
    x = X + 0.35 + k * 0.72
    fg = figura(_id("pinoC"), (x, 1.5, 0.0), cor, 0.95); visivel(fg, tt - 0.25); pop(fg, tt - 0.25, 0.95)
    lb = texto3d(_id("lEq"), rot, (x, 1.2, 2.0), 0.13, BRANCO, 0.04); visivel(lb, tt - 0.15); pop(lb, tt - 0.15, 1.0)
cfC, cwC = cofre("cofreC", (X + 1.15, 1.9, 2.7), 0.5); visivel(cfC, tcf - 0.25); pop(cfC, tcf - 0.25, 0.55)
key(cwC, "rotation_euler", tcf, (0, 0, 0)); key(cwC, "rotation_euler", t1, (0, math.radians(200), 0))
vlC = volante("volanteC", (X + 2.51, 1.3, 2.3), 1.2); visivel(vlC, tvo - 0.2); pop(vlC, tvo - 0.2, 1.2)
key(vlC, "rotation_euler", tvo, (0, 0, 0)); key(vlC, "rotation_euler", t1, (0, math.radians(-90), 0))
lfC = texto3d("lFuncao", "CADA UM, UMA FUNÇÃO", (X + 1.0, 1.2, 3.4), 0.2, CIANO, 0.06); visivel(lfC, t0 - 0.3); pop(lfC, tpc + 0.6, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
apontar(pxC, tra - 0.2, 1.0, "D", 40); apontar(pxC, tlu - 0.1, 1.0, "D", 30); apontar(pxC, tfe - 0.2, 1.0, "D", 20)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tlu, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o treino. Cofre de treino; broca de brinquedo; câmera num cabo; "TREINO = DIA" (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.98, 0.85, 0.45, 1), (0.85, 0.68, 0.30, 1), (0.30, 0.40, 0.30, 1))
tpc = T(3, "Peça"); ttr = T(3, "treino"); tar = T(3, "arruma"); tcf = T(3, "cofre"); tpa = T(3, "pratica"); tbr = T(3, "broca"); tca = T(3, "câmera"); tdi = T(3, "dia")
tP3 = texto3d("tPeca3", "PEÇA 3: O TREINO", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
cfD, cwD = cofre("cofreD", (X + 1.9, 1.7, 2.1), 0.95); visivel(cfD, tar - 0.2); pop(cfD, tar - 0.2, 1.1)
ltD = texto3d("lTreino", "COFRE DE TREINO", (X + 1.0, 1.2, 3.4), 0.22, BRANCO, 0.06); visivel(ltD, tcf - 0.2, tpa - 0.1); pop(ltD, tcf - 0.2, 1.0)
brD, ptD = broca("brocaD", (X + 0.6, 1.4, 2.1), 1.0); visivel(brD, tbr - 0.25); pop(brD, tbr - 0.25, 1.0)
key(ptD, "rotation_euler", tbr, (0, 0, 0)); key(ptD, "rotation_euler", t1, (math.radians(3600), 0, 0), interp="LINEAR")
key(brD, "location", tbr, (X + 0.4, 1.4, 2.1)); key(brD, "location", tbr + 0.5, (X + 0.75, 1.4, 2.1))
cmD = camera_cabo("cameraD", (X + 2.75, 1.3, 2.4), 1.0); visivel(cmD, tca - 0.25); pop(cmD, tca - 0.25, 1.0)
lbD = texto3d("lBrocaCam", "BROCA + CÂMERA NO CABO", (X + 1.0, 1.2, 3.4), 0.17, LARANJA, 0.05); visivel(lbD, tpa - 0.1, tdi - 0.2); pop(lbD, tpa - 0.1, 1.0)
ldD = texto3d("lTreinoDia", "TREINO = DIA DO GOLPE", (X + 1.0, 1.2, 3.4), 0.19, VERDE, 0.06); visivel(ldD, tdi - 0.2); pop(ldD, tdi - 0.2, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); apontar(pxD, tcf - 0.2, 1.0, "D", 40); apontar(pxD, tbr - 0.2, 1.0, "D", 20); comemorar(pxD, tdi - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tbr - 0.3, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — a preparação compra tempo: relógio grande + "QUASE 11 MIN"; viatura genérica ao longe parada (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.70, 0.55, 0.40, 1), (0.55, 0.40, 0.28, 1), (0.35, 0.25, 0.20, 1))
tpr = T(4, "preparação"); tco = T(4, "compra"); tte = T(4, "tempo"); ttu = T(4, "tudo"); tqu = T(4, "quase"); ton = T(4, "onze"); tpo = T(4, "polícia")
lcE = texto3d("lCompraTempo", "PREPARAÇÃO = TEMPO", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(lcE, t0 - 0.3); pop(lcE, tco - 0.15, 1.0)
rlE, pvE = relogio("relogioE", (X + 1.2, 1.5, 2.25), 1.6); visivel(rlE, t0 - 0.3); pop(rlE, t0, 1.6)
key(pvE, "rotation_euler", t0, (0, 0, 0)); key(pvE, "rotation_euler", t1 + 0.3, (0, math.radians(-330), 0))
l11E = texto3d("l11min", "QUASE 11 MIN", (X + 1.0, 1.2, 3.4), 0.32, CIANO, 0.08); visivel(l11E, tqu - 0.2); pop(l11E, ton - 0.2, 1.0)
for k in range(3):
    ck = check(_id("ckE"), (X + 2.6, 1.3, 2.8 - k * 0.45), 0.45); visivel(ck, ttu - 0.2 + 0.08 * k); pop(ck, ttu - 0.2 + 0.08 * k, 0.45)
vtE = carrinho("viaturaE", (X + 2.5, 2.6, 0.0), BRANCO, 0.35, giroflex=True); visivel(vtE, tpo - 0.25); pop(vtE, tpo - 0.25, 0.35)
iqE = interroga("iqE", (X + 2.5, 2.4, 1.15), 0.2, LARANJA); visivel(iqE, tpo); pop(iqE, tpo, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, t0, 1.0); apontar(pxE, tte - 0.2, 1.0, "D", 50); espanto(pxE, ton - 0.2, 1.0); apontar(pxE, tpo - 0.2, 1.0, "D", 20)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tqu, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — peça 4: a abordagem. Sirene de alarme (apagada) + relógio; 10 pilhas de "$" sumindo; "PEGA TUDO?" (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tpc = T(5, "Peça"); tab = T(5, "abordagem"); tal = T(5, "alarme"); tre = T(5, "relógio"); tpe = T(5, "pegar"); tpi = T(5, "pilhas"); tto = T(5, "tocar")
tP4 = texto3d("tPeca4", "PEÇA 4: A ABORDAGEM", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
srF, sdF = sirene("sireneF", (X + 0.7, 1.6, 2.35), 1.0); visivel(srF, tal - 0.25); pop(srF, tal - 0.25, 1.0)
saF = sirene_acesa("sireneAcesaF", (X + 0.7, 1.55, 2.55), 1.05); visivel(saF, tto - 0.1); piscar(saF, tto - 0.1, t1 + 0.3, 0.3)
rlF, pvF = relogio("relogioF", (X + 1.6, 1.6, 2.45), 0.8); visivel(rlF, tre - 0.25); pop(rlF, tre - 0.25, 0.8)
key(pvF, "rotation_euler", tre, (0, 0, 0)); key(pvF, "rotation_euler", t1 + 0.3, (0, math.radians(360), 0))
laF = texto3d("lAlarme", "ALARME = RELÓGIO", (X + 1.0, 1.2, 3.4), 0.24, VERMELHO, 0.06); visivel(laF, tal - 0.15, tpe - 0.1); pop(laF, tal - 0.15, 1.0)
for k in range(10):
    i, j = k % 5, k // 5
    pf = pilha(_id("pilhaF"), (X + 0.6 + i * 0.5, 1.3 - j * 0.35, 0.45 + j * 0.0), 0.85)
    visivel(pf, tpi - 0.3, tpi + 0.25 + 0.12 * k); pop(pf, tpi - 0.3 + 0.03 * k, 0.85)
mesa = caixa("mesaF", (X + 1.6, 1.15, 0.22), (2.8, 1.0, 0.44), PRATA); liso(mesa); visivel(mesa, t0 - 0.3)
lpF = texto3d("lPegaTudo", "PEGA TUDO ANTES?", (X + 1.0, 1.2, 3.4), 0.24, VERDE, 0.06); visivel(lpF, tpe - 0.1); pop(lpF, tpe - 0.1, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
pensar(pxF, tab - 0.2, 1.0); apontar(pxF, tal - 0.2, 1.0, "D", 60); apontar(pxF, tpi - 0.2, 1.0, "D", 20); espanto(pxF, tto - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tpe - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA G (x = 240) — a virada: a fuga. Caminhão chega + check "SAÍDA LIMPA"; depois ônibus correndo na pista "FUGA DE ÔNIBUS" (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[6]; X = 240; CX = X + 0.9
sala("G", X, (0.70, 0.85, 0.55, 1), (0.55, 0.70, 0.40, 1), (0.28, 0.40, 0.30, 1))
tvi = T(6, "virada"); tfu = T(6, "fuga"); tpg = T(6, "Pegou"); tfe = T(6, "Felipe"); tcm = T(6, "caminhão"); tli = T(6, "limpa"); tde = T(6, "Deixou"); tmo = T(6, "motorista"); tso = T(6, "some"); ton = T(6, "ônibus"); tro = T(6, "rodovia")
lvG = texto3d("lVirada", "A VIRADA: A FUGA", (X + 1.0, 1.3, ZT), 0.26, VERDE, 0.08); visivel(lvG, t0 - 0.3); pop(lvG, tvi - 0.15, 1.0)
pista = caixa("pistaG", (X + 1.5, 1.4, 0.02), (4.6, 1.6, 0.04), (0.25, 0.26, 0.30, 1)); visivel(pista, t0 - 0.3)
cmG = caminhao_fuga("caminhaoG", (X + 1.5, 1.4, 0.05), BRANCO, 0.45); visivel(cmG, tcm - 0.3, tde - 0.1); girarZ(cmG, 180)
mover(cmG, tcm - 0.3, tcm + 0.4, (X + 1.5, 1.4, 0.05), (X + 4.5, 1.4, 0.05))
ckG = check("ckG", (X + 1.5, 1.1, 2.3), 0.9); visivel(ckG, tli - 0.15, tde - 0.1); pop(ckG, tli - 0.15, 0.9)
lsG = texto3d("lSaidaLimpa", "PEGOU TUDO: SAÍDA LIMPA", (X + 1.0, 1.2, 3.4), 0.17, VERDE, 0.05); visivel(lsG, tpg - 0.1, tde - 0.1); pop(lsG, tpg - 0.1, 1.0)
pgG = pilha("pilhaG", (X + 0.8, 1.2, 0.05), 1.0); visivel(pgG, tde - 0.1, tmo - 0.1); pop(pgG, tde - 0.1, 1.0)
ldG = texto3d("lDeixou", "DEIXOU $ PARA TRÁS?", (X + 1.0, 1.2, 3.4), 0.2, LARANJA, 0.06); visivel(ldG, tde - 0.1, ton - 0.25); pop(ldG, tde - 0.1, 1.0)
iqG = interroga("iqG", (X + 2.2, 1.3, 1.6), 0.35, LARANJA); visivel(iqG, tmo - 0.15, ton - 0.25); pop(iqG, tso - 0.1, 1.0)
onG = onibus("onibusG", (X + 1.5, 1.4, 0.05), AMARELO, 0.5); visivel(onG, ton - 0.25); pop(onG, ton - 0.25, 0.5)
for o in faixas_pista(X + 1.5, 1.0, 0.06, ton - 0.25, t1 + 0.3, n=4, larg=4.4, vel=6.0): visivel(o, ton - 0.25)
loG = texto3d("lOnibusG", "FUGA DE ÔNIBUS", (X + 1.0, 1.2, 3.4), 0.28, VERMELHO, 0.08); visivel(loG, ton - 0.25); pop(loG, ton - 0.25, 1.0)
pxG = pixel("pixelG", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxG["raiz"], 16); respirar(pxG, t0 - 0.3, t1 + 0.3)
espanto(pxG, tvi - 0.2, 1.0); apontar(pxG, tcm - 0.2, 1.0, "D", 20); comemorar(pxG, tli - 0.2, 1.0); espanto(pxG, tso - 0.2, 1.0); apontar(pxG, ton - 0.1, 1.2, "D", 20)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tde - 0.1, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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
    if os.environ.get("PCT"): scn.render.resolution_percentage = int(os.environ["PCT"])   # prévia na nuvem (no PC não se usa PCT)
    scn.render.filepath = os.path.join(saida, "f_")
    scn.render.use_overwrite = False   # retomada: quadros já prontos são pulados
    bpy.ops.render.render(animation=True)
else:
    print("FRAMES", scn.frame_end)




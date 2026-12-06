"""Série 2 — 'Por que as Keys do GTA 6 parecem tão reais?' (lote semanal 06/12, vídeo 5; post 08/12 15:30; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, brasão, personagem ou arte da Rockstar; SEM armas, tiro ou sangue):
ilha de desenho com palmeira e ponte + "?" · "NÃO É MÁGICA" + 4 cartões · fileira de ilhotas "LEONIDA KEYS = FLORIDA KEYS",
placa de estrada "KEY LENTO ≈ KEY LARGO", notas musicais "DEVAGAR" · carrinho na ponte de "MIAMI" a "KEY WEST",
helicóptero de brinquedo com câmera e flashes · sol com raio que bate e rebate, canto de sombra que clareia, rio com
reflexo · lupa sobre a ilha, "NÃO É TOTALMENTE REAL", moldura de quadro "IMPRESSÃO DE REAL" · CTA "NÃO É CÓPIA", SIM x NÃO.
Base: cena_gta6_zerar_sem_crime.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_keys_reais.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(712)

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
AREIA = (0.98, 0.86, 0.58, 1); MAR = (0.12, 0.62, 0.86, 1); MAR_CLARO = (0.45, 0.85, 0.95, 1); FOLHA = (0.18, 0.70, 0.32, 1)
TRONCO = (0.55, 0.36, 0.18, 1); VERDE_PLACA = (0.05, 0.45, 0.25, 1)

def mar(nome, loc, dim=(3.0, 1.4, 0.06)):
    m = caixa(nome, loc, dim, MAR, unico="mar"); liso(m); return m

def palmeira(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(5):
        t = cilindro(_id("pmT"), (0, 0, 0), 0.09 - 0.008 * k, 0.36, TRONCO, seg=8, unico="pmT"); filho(v, t)
        t.location = (0.03 * k * k * 0.5, 0, 0.18 + 0.34 * k); t.rotation_euler = (0, math.radians(4 * k), 0)
    topo = (0.2, 0, 1.72)
    for k in range(6):
        ang = k * 60
        fo = caixa(_id("pmF"), (0, 0, 0), (0.75, 0.22, 0.04), FOLHA, unico="pmF"); filho(v, fo)
        fo.location = (topo[0] + 0.32 * math.cos(math.radians(ang)), 0.32 * math.sin(math.radians(ang)), topo[2] - 0.08)
        fo.rotation_euler = (0, math.radians(22), math.radians(ang))
    for dx in (-0.06, 0.08):
        c = esfera(_id("pmC"), (0, 0, 0), 0.08, TRONCO, sub=2, unico="pmC"); filho(v, c); c.location = (topo[0] + dx, -0.05, topo[2] - 0.15)
    return v

def ilha(nome, loc, s=1.0, com_palmeira=True):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = cilindro(_id("ilA"), (0, 0, 0), 0.6, 0.16, AREIA, seg=24, r2=0.5, unico="ilA"); filho(v, a); a.location = (0, 0, 0.08); liso(a)
    if com_palmeira:
        p = palmeira(_id("ilP"), (0, 0, 0), 0.75); filho(v, p); p.location = (0.05, 0.05, 0.14)
    return v

def ponte(nome, loc, comp=1.2, s=1.0):
    """Ponte baixa ao longo de X (tabuleiro + pilares)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = caixa(_id("ptD"), (0, 0, 0), (comp, 0.32, 0.07), (0.88, 0.88, 0.85, 1), unico="ptD"); filho(v, d); d.location = (0, 0, 0.32)
    n = max(2, int(comp / 0.45) + 1)
    for k in range(n):
        p = caixa(_id("ptP"), (0, 0, 0), (0.08, 0.26, 0.3), (0.70, 0.70, 0.68, 1), unico="ptP"); filho(v, p); p.location = (-comp / 2 + k * comp / (n - 1), 0, 0.15)
    return v

def placa_estrada(nome, loc, texto, s=1.0, larg=1.5):
    """Placa verde de estrada genérica (sem marca), com texto 3D."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx in (-larg * 0.35, larg * 0.35):
        p = cilindro(_id("peP"), (0, 0, 0), 0.04, 2.0, CINZA, seg=8, unico="peP"); filho(v, p); p.location = (dx, 0.04, 1.0)
    b = caixa(_id("peB"), (0, 0, 0), (larg, 0.06, 0.5), VERDE_PLACA, unico="peB"); filho(v, b); b.location = (0, 0, 2.05)
    bo = caixa(_id("peBo"), (0, 0, 0), (larg + 0.08, 0.05, 0.58), BRANCO, unico="peBo"); filho(v, bo); bo.location = (0, 0.02, 2.05)
    t = texto3d(_id("peT"), texto, (0, 0, 0), 0.26 * (1.5 / max(1.5, len(texto) * 0.17)) if len(texto) > 9 else 0.26, BRANCO, 0.03); filho(v, t)
    t.location = (0, -0.05, 2.03)
    return v

def nota_musical(nome, loc, s=1.0, cor=ROXO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("ntC"), (0, 0, 0), 0.16, cor, sub=2, unico="nt" + str(cor[:3])); filho(v, c); c.scale = (1.3, 0.6, 1.0); liso(c)
    h = caixa(_id("ntH"), (0, 0, 0), (0.05, 0.05, 0.6), cor, unico="nt" + str(cor[:3])); filho(v, h); h.location = (0.17, 0, 0.3)
    fl = caixa(_id("ntF"), (0, 0, 0), (0.22, 0.05, 0.08), cor, unico="nt" + str(cor[:3])); filho(v, fl); fl.location = (0.27, 0, 0.55); fl.rotation_euler = (0, math.radians(-25), 0)
    BRILHO.append(mat(cor, "nt" + str(cor[:3])))
    return v

def helicoptero(nome, loc, s=1.0, cor=LARANJA):
    """Helicóptero de brinquedo genérico. Devolve (raiz, rotor)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("hcC"), (0, 0, 0), 0.5, cor, sub=3, unico="hcC"); filho(v, c); c.scale = (1.3, 0.8, 0.8); liso(c)
    j = esfera(_id("hcJ"), (0, 0, 0), 0.3, (0.75, 0.92, 1.0, 1), sub=2, unico="hcJ"); filho(v, j); j.location = (-0.38, -0.15, 0.08); j.scale = (1, 0.8, 0.9)
    cd = cilindro(_id("hcR"), (0, 0, 0), 0.1, 1.1, cor, seg=8, r2=0.05, unico="hcC"); filho(v, cd); cd.location = (1.05, 0, 0.12); cd.rotation_euler = (0, math.radians(90), 0)
    for dy in (-0.32, 0.32):
        sk = caixa(_id("hcS"), (0, 0, 0), (1.2, 0.06, 0.06), ESCURO, unico="hcS"); filho(v, sk); sk.location = (0, dy, -0.55)
        for dx in (-0.3, 0.3):
            pe = caixa(_id("hcSp"), (0, 0, 0), (0.05, 0.05, 0.2), ESCURO, unico="hcS"); filho(v, pe); pe.location = (dx, dy, -0.45)
    mast = cilindro(_id("hcM"), (0, 0, 0), 0.05, 0.2, ESCURO, seg=8, unico="hcS"); filho(v, mast); mast.location = (0, 0, 0.5)
    rot = vazio(_id("hcRot")); filho(v, rot); rot.location = (0, 0, 0.6)
    for ang in (0, 90):
        p = caixa(_id("hcP"), (0, 0, 0), (2.2, 0.12, 0.03), ESCURO, unico="hcP"); filho(rot, p); p.rotation_euler = (0, 0, math.radians(ang))
    return v, rot

def camera_foto(nome, loc, s=1.0):
    """Câmera fotográfica genérica (frente -Y) + flash. Devolve (raiz, flash)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cfC"), (0, 0, 0), (0.7, 0.35, 0.45), ESCURO, unico="cfCam"); filho(v, c); liso(c)
    l = cilindro(_id("cfL"), (0, 0, 0), 0.16, 0.25, CINZA, seg=20, unico="cfL"); filho(v, l); l.location = (0, -0.25, 0); l.rotation_euler = (math.radians(90), 0, 0)
    fl = caixa(_id("cfF"), (0, 0, 0), (0.18, 0.06, 0.1), BRANCO, unico="cfFlash"); filho(v, fl); fl.location = (0.22, -0.19, 0.14)
    BRILHO.append(mat(BRANCO, "cfFlash"))
    return v, fl

def sol(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("solB"), (0, 0, 0), 0.5, OURO, sub=3, unico="solB"); filho(v, b); liso(b)
    for k in range(8):
        ang = math.radians(k * 45)
        r = caixa(_id("solR"), (0, 0, 0), (0.1, 0.06, 0.3), AMARELO, unico="solR"); filho(v, r)
        r.location = (0.75 * math.cos(ang), 0, 0.75 * math.sin(ang)); r.rotation_euler = (0, -ang + math.radians(90), 0)
    BRILHO.append(mat(OURO, "solB")); BRILHO.append(mat(AMARELO, "solR"))
    return v

def raio_luz(nome, a, b):
    r = cabo(nome, a, b, 0.05, AMARELO, unico="raioLuz"); BRILHO.append(mat(AMARELO, "raioLuz")); return r

def moldura(nome, loc, larg=2.2, alt=1.9, cor=OURO):
    """Moldura de quadro (frente -Y)."""
    v = vazio(nome, loc)
    for dz in (-alt / 2, alt / 2):
        b = caixa(_id("mdH"), (0, 0, 0), (larg + 0.2, 0.12, 0.16), cor, unico="mold"); filho(v, b); b.location = (0, 0, dz)
    for dx in (-larg / 2, larg / 2):
        b = caixa(_id("mdV"), (0, 0, 0), (0.16, 0.12, alt + 0.2), cor, unico="mold"); filho(v, b); b.location = (dx, 0, 0)
    BRILHO.append(mat(cor, "mold"))
    return v

def flutuar(ob, t0, t1, dz=0.12, periodo=1.2):
    z0 = ob.location.z; t = t0; k = 0
    while t < t1:
        key(ob, "location", t, (ob.location.x, ob.location.y, z0 + (dz if k % 2 else 0))); t += periodo / 2; k += 1

def girar_rotor(ob, t0, t1, rps=3.0):
    key(ob, "rotation_euler", t0, (0, 0, 0), interp="LINEAR")
    key(ob, "rotation_euler", t1, (0, 0, math.radians(360 * rps * (t1 - t0))), interp="LINEAR")

# =====================================================================
# ZONA A (x = 0) — gancho: ilha com palmeira e ponte; "?" → "PARECEM REAIS?" → "NÃO É MÁGICA" → 4 cartões.
#                 CTA (bloco 5): "NÃO É CÓPIA", "É A FLÓRIDA DA ROCKSTAR", placa KEY LENTO, SIM x NÃO
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.98, 0.86, 0.58, 1), (0.90, 0.76, 0.48, 1), (0.25, 0.55, 0.75, 1))
tke = T(0, "Keys"); tna = T(0, "Não"); tma = T(0, "mágica"); tsa = T(0, "São"); tul = T(0, "última"); tjo = T(0, "jogo")
mA = mar("marA", (X + 1.3, 1.9, 0.03), (3.2, 1.5, 0.06)); visivel(mA, 0.0, t1 + 0.3)
ilA = ilha("ilhaA", (X + 0.95, 1.9, 0.06), 1.1); visivel(ilA, 0.0, t1 + 0.3); pop(ilA, 0.05, 1.1)
il2A = ilha("ilha2A", (X + 2.35, 2.1, 0.06), 0.7); visivel(il2A, 0.0, t1 + 0.3); pop(il2A, 0.12, 0.7)
ptA = ponte("ponteA", (X + 1.65, 2.0, 0.0), 0.9, 1.0); visivel(ptA, 0.0, t1 + 0.3); pop(ptA, 0.18, 1.0)
iqA = interroga("iqA", (X + 1.0, 1.3, 3.35), 0.4, AMARELO); visivel(iqA, 0.0, tke); pop(iqA, 0.15, 1.0)
lrA = texto3d("lReais", "PARECEM REAIS?", (X + 1.0, 1.3, 3.35), 0.3, AMARELO, 0.08); visivel(lrA, tke, tna - 0.1); pop(lrA, tke, 1.0)
lmA = texto3d("lMagica", "NÃO É MÁGICA", (X + 1.0, 1.3, 3.35), 0.32, VERMELHO, 0.08); visivel(lmA, tna - 0.1, tsa - 0.1); pop(lmA, tna - 0.1, 1.0)
xA = xis("xA", (X + 1.6, 1.2, 2.6), 0.7); visivel(xA, tma - 0.1, tsa - 0.1); pop(xA, tma - 0.1, 0.7)
l4A = texto3d("l4Pecas", "4 PEÇAS", (X + 1.0, 1.3, 3.35), 0.4, AMARELO, 0.1); visivel(l4A, tsa - 0.1, t1 + 0.3); pop(l4A, tsa - 0.1, 1.0)
for k in range(4):
    ca = cartao(_id("cartA"), (X + 0.6 + k * 0.62, 1.4, 2.55), [AZUL, VERDE, LARANJA, VERMELHO][k], 0.85); visivel(ca, tsa + 0.12 * k, t1 + 0.3)
    pop(ca, tsa + 0.12 * k, 0.85 if k < 3 else 1.0)
    if k == 3: key(ca, "rotation_euler", tul, (0, 0, 0)); key(ca, "rotation_euler", tjo, (0, math.radians(360), 0))
# CTA (bloco 5)
t5 = S[5][0]; tco = T(5, "cópia"); tfl = T(5, "Flórida"); tvc = T(5, "você"); tmo = T(5, "Moraria"); tsim = T(5, "sim"); tnao = T(5, "não", 1)
mC = mar("marC", (X + 1.3, 1.9, 0.03), (3.2, 1.5, 0.06)); visivel(mC, t5 - 0.3)
ilC = ilha("ilhaC", (X + 1.25, 2.0, 0.06), 1.0); visivel(ilC, t5 - 0.3)
lcC = texto3d("lCopia", "NÃO É CÓPIA", (X + 1.0, 1.3, 3.35), 0.32, LARANJA, 0.08); visivel(lcC, t5 - 0.3, tfl - 0.1); pop(lcC, tco - 0.3, 1.0)
lfC = texto3d("lFlorida", "A FLÓRIDA DA ROCKSTAR", (X + 1.0, 1.3, 3.35), 0.2, AMARELO, 0.06); visivel(lfC, tfl - 0.1, tvc - 0.1); pop(lfC, tfl - 0.1, 1.0)
pkC = placa_estrada("placaCTA", (X + 1.25, 1.35, 0.0), "KEY LENTO", 0.9); visivel(pkC, tmo - 0.2); pop(pkC, tmo - 0.2, 0.9)
lsC = texto3d("lSim", "SIM", (X + 0.35, 1.2, 2.9), 0.34, VERDE, 0.1); visivel(lsC, tvc - 0.1); pop(lsC, tsim - 0.3, 1.0)
lnC = texto3d("lNaoC", "NÃO", (X + 2.15, 1.2, 2.9), 0.34, LARANJA, 0.1); visivel(lnC, tvc - 0.1); pop(lnC, tnao - 0.3, 1.0)
ckC = check("ckCTA", (X + 0.35, 1.1, 2.3), 0.7); visivel(ckC, tsim - 0.2); pop(ckC, tsim - 0.2, 0.7)
iqC = interroga("iqCTA", (X + 2.15, 1.3, 2.25), 0.3, LARANJA); visivel(iqC, tnao - 0.2); pop(iqC, tnao - 0.2, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t5 - 0.3, FIM)
acenar(px, 0.05, 1.0); pensar(px, tke + 0.2, 1.0); espanto(px, tna - 0.1, 1.0); apontar(px, tsa, 1.1, "D", 40); apontar(px, tul - 0.1, 0.9, "D", 60)
apontar(px, tco - 0.2, 1.0, "D", 30); comemorar(px, tfl - 0.1, 1.0); apontar(px, tsim - 0.2, 0.8, "D", 40); apontar(px, tnao - 0.2, 0.8, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tna, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t5, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t5 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: o lugar. Fileira de ilhotas com pontes "LEONIDA KEYS" → "= FLORIDA KEYS";
#                 placa de estrada "KEY LENTO" → "LEMBRA KEY LARGO"; notas musicais "LENTO · LARGO = DEVAGAR" (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.98, 0.86, 0.58, 1), (0.90, 0.76, 0.48, 1), (0.20, 0.50, 0.70, 1))
tpc = T(1, "Peça"); tle = T(1, "Leonida"); tfl = T(1, "Florida"); tmi = T(1, "Miami"); tpi = T(1, "pista"); tkl = T(1, "Lento"); tla = T(1, "Largo"); tl2 = T(1, "Lento", 1); tmu = T(1, "música"); tde = T(1, "devagar")
tP1 = texto3d("tPeca1", "PEÇA 1: O LUGAR", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
mB = mar("marB", (X + 1.3, 2.3, 0.03), (3.4, 1.2, 0.06)); visivel(mB, t0 - 0.3)
for k in range(4):
    ilB = ilha(_id("ilhaB"), (X + 0.1 + k * 0.8, 2.4 - 0.08 * k, 0.06), 0.55 - 0.05 * k, k % 2 == 0); visivel(ilB, tle - 0.2 + 0.12 * k); pop(ilB, tle - 0.2 + 0.12 * k, 0.55 - 0.05 * k)
    if k < 3:
        pB = ponte(_id("ponteB"), (X + 0.5 + k * 0.8, 2.36 - 0.08 * k, 0.0), 0.5, 0.8); visivel(pB, tle + 0.12 * k); pop(pB, tle + 0.12 * k, 0.8)
llB = texto3d("lLeonida", "LEONIDA KEYS", (X + 1.0, 1.3, 3.4), 0.3, CIANO, 0.08); visivel(llB, tle - 0.2, tfl - 0.1); pop(llB, tle - 0.2, 1.0)
lfB = texto3d("lFlorida", "= FLORIDA KEYS", (X + 1.0, 1.3, 3.4), 0.3, AMARELO, 0.08); visivel(lfB, tfl - 0.1, tpi - 0.1); pop(lfB, tfl - 0.1, 1.0)
pkB = placa_estrada("placaB", (X + 0.95, 1.4, 0.0), "KEY LENTO", 1.0); visivel(pkB, tpi - 0.2); pop(pkB, tkl - 0.2, 1.0)
lkB = texto3d("lLargo", "LEMBRA KEY LARGO", (X + 1.0, 1.3, 3.4), 0.24, VERDE, 0.06); visivel(lkB, tpi - 0.1, tl2 - 0.1); pop(lkB, tla - 0.2, 1.0)
for k in range(3):
    nB = nota_musical(_id("notaB"), (X + 1.85 + k * 0.38, 1.3, 1.95 + 0.3 * (k % 2)), 0.9, [ROXO, ROSA, AZUL][k]); visivel(nB, tl2 - 0.1)
    pop(nB, tl2 - 0.1 + 0.15 * k, 0.9); flutuar(nB, tl2 + 0.4, t1 + 0.3, 0.15, 1.6)
ldB = texto3d("lDevagar", "LENTO · LARGO = DEVAGAR", (X + 1.0, 1.3, 3.4), 0.18, ROSA, 0.05); visivel(ldB, tl2 - 0.1); pop(ldB, tl2 - 0.1, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tpc, 1.0); apontar(pxB, tle - 0.1, 1.0, "D", 30); comemorar(pxB, tfl, 1.0); apontar(pxB, tkl - 0.2, 1.1, "D", 40); espanto(pxB, tla - 0.1, 1.0)
apontar(pxB, tmu - 0.2, 1.0, "D", 60)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tpi, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: a viagem. Ponte longa de "MIAMI" a "KEY WEST"; carrinho atravessa; helicóptero de brinquedo
#                 com câmera e flashes "FOTOS DO ALTO" (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.98, 0.86, 0.58, 1), (0.90, 0.76, 0.48, 1), (0.95, 0.55, 0.35, 1))
tpc = T(2, "Peça"); tsg = T(2, "Segundo"); tgr = T(2, "grupo"); tdi = T(2, "dirigiu"); tmi = T(2, "Miami"); tke = T(2, "Keys"); twe = T(2, "West"); tpe = T(2, "pesquisador"); tfo = T(2, "fotografou"); the = T(2, "helicóptero")
tP2 = texto3d("tPeca2", "PEÇA 2: A VIAGEM", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
mC2 = mar("marC2", (X + 1.25, 2.0, 0.03), (3.4, 1.4, 0.06)); visivel(mC2, t0 - 0.3)
ptC = ponte("ponteC", (X + 1.25, 1.95, 0.0), 2.9, 1.0); visivel(ptC, t0 - 0.3); pop(ptC, tsg - 0.2, 1.0)
pmC = placa_estrada("placaMiami", (X + 0.05, 2.35, 0.0), "MIAMI", 0.75); visivel(pmC, tmi - 0.3, tpe - 0.1); pop(pmC, tmi - 0.3, 0.75)
pwC = placa_estrada("placaKW", (X + 2.45, 2.35, 0.0), "KEY WEST", 0.75); visivel(pwC, tmi - 0.3, tpe - 0.1); pop(pwC, twe - 0.3, 0.75)
lgC = texto3d("lGarbut", "SEGUNDO AARON GARBUT", (X + 1.0, 1.3, 3.45), 0.18, BRANCO, 0.05); visivel(lgC, tsg - 0.1, tgr - 0.1); pop(lgC, tsg - 0.1, 1.0)
lcC2 = texto3d("lDeCarro", "DE CARRO ATÉ KEY WEST", (X + 1.0, 1.3, 3.45), 0.2, AMARELO, 0.06); visivel(lcC2, tgr - 0.1, tpe - 0.1); pop(lcC2, tgr - 0.1, 1.0)
caC = carrinho("carroC", (X + 0.15, 1.95, 0.36), AMARELO, 0.28); visivel(caC, tdi - 0.2, tpe - 0.1); pop(caC, tdi - 0.2, 0.28)
key(caC, "location", tdi, (X + 0.15, 1.95, 0.36)); key(caC, "location", twe, (X + 2.35, 1.95, 0.36))
hcC, rtC = helicoptero("heliC", (X + 1.35, 1.6, 2.1), 0.7); visivel(hcC, tpe - 0.2); pop(hcC, tpe - 0.2, 0.7); girar_rotor(rtC, tpe - 0.2, t1 + 0.3)
key(hcC, "location", tpe, (X + 0.9, 1.6, 2.0)); key(hcC, "location", t1, (X + 1.7, 1.6, 2.25))
cmC, flC = camera_foto("cameraC", (X + 1.4, 1.3, 0.62), 0.7); visivel(cmC, tfo - 0.2); pop(cmC, tfo - 0.2, 0.8)
piscar(flC, tfo, t1 + 0.3, 0.45)
il3C = ilha("ilhaFotoC", (X + 2.2, 2.2, 0.06), 0.6); visivel(il3C, tpe - 0.2); pop(il3C, tpe - 0.2, 0.6)
lfC2 = texto3d("lFotos", "FOTOS DO ALTO", (X + 1.0, 1.3, 3.45), 0.26, CIANO, 0.07); visivel(lfC2, tpe - 0.1); pop(lfC2, tfo - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tpc, 1.0); apontar(pxC, tdi - 0.1, 1.2, "D", 20); comemorar(pxC, twe - 0.1, 1.0); espanto(pxC, the - 0.3, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tdi - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: a luz. Sol com raio que bate no chão e rebate na sombra (a sombra clareia);
#                 "TRAÇADO DE RAIOS", "BATE E REBATE"; rio com reflexo do carrinho "REFLEXO NA ÁGUA" (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.98, 0.86, 0.58, 1), (0.90, 0.76, 0.48, 1), (0.30, 0.35, 0.65, 1))
tpc = T(3, "Peça"); tlz = T(3, "luz"); tsg = T(3, "Segundo"); ttr = T(3, "traçado"); tso = T(3, "sol"); tba = T(3, "bate"); trb = T(3, "rebate"); tcl = T(3, "clareia"); tre = T(3, "reflexo"); tri = T(3, "rios")
tP3 = texto3d("tPeca3", "PEÇA 3: A LUZ", (X + 1.0, 1.3, ZT), 0.28, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
soD = sol("solD", (X + 2.3, 2.0, 2.75), 0.55); visivel(soD, t0 - 0.3); pop(soD, tlz - 0.2, 0.55)
key(soD, "rotation_euler", tlz, (0, 0, 0)); key(soD, "rotation_euler", t1, (0, math.radians(90), 0))
ilD = ilha("ilhaD", (X + 1.45, 2.1, 0.06), 0.9); visivel(ilD, t0 - 0.3); pop(ilD, tlz, 0.9)
sbD = caixa("sombraD", (X + 0.45, 1.75, 0.03), (1.0, 0.9, 0.04), (0.20, 0.20, 0.30, 1)); visivel(sbD, t0 - 0.3, tcl - 0.05)
scD = caixa("sombraClara", (X + 0.45, 1.75, 0.03), (1.0, 0.9, 0.04), (1.0, 0.90, 0.55, 1)); visivel(scD, tcl - 0.05); pop(scD, tcl - 0.05, 1.0)
r1D = raio_luz("raio1D", (X + 2.1, 2.0, 2.5), (X + 1.6, 1.75, 0.08)); visivel(r1D, tba - 0.1, tre - 0.1); pop(r1D, tba - 0.1, 1.0)
r2D = raio_luz("raio2D", (X + 1.6, 1.75, 0.08), (X + 0.9, 1.75, 1.2)); visivel(r2D, trb - 0.1, tre - 0.1); pop(r2D, trb - 0.1, 1.0)
r3D = raio_luz("raio3D", (X + 0.9, 1.75, 1.2), (X + 0.5, 1.75, 0.08)); visivel(r3D, trb + 0.25, tre - 0.1); pop(r3D, trb + 0.25, 1.0)
ltD = texto3d("lTracado", "TRAÇADO DE RAIOS", (X + 1.0, 1.3, 3.4), 0.24, AMARELO, 0.06); visivel(ltD, ttr - 0.2, tba - 0.1); pop(ltD, ttr - 0.2, 1.0)
lbD = texto3d("lRebate", "BATE E REBATE", (X + 1.0, 1.3, 3.4), 0.28, LARANJA, 0.07); visivel(lbD, tba - 0.1, tre - 0.1); pop(lbD, tba - 0.1, 1.0)
rioD = caixa("rioD", (X + 1.25, 1.25, 0.03), (3.0, 0.7, 0.05), MAR, unico="mar"); visivel(rioD, tre - 0.2); pop(rioD, tre - 0.2, 1.0)
caD = carrinho("carroD", (X + 1.45, 1.75, 0.06), VERMELHO, 0.3); visivel(caD, tre - 0.2); pop(caD, tre - 0.2, 0.3)
rfD = carrinho("reflexoD", (X + 1.45, 1.25, 0.065), (1.0, 0.55, 0.60, 1), 0.3); visivel(rfD, tri - 0.2)
rfD.rotation_euler = (math.radians(-90), 0, 0); pop(rfD, tri - 0.2, 0.3); rfD.keyframe_insert("rotation_euler", frame=1)
lrD = texto3d("lReflexo", "REFLEXO NA ÁGUA", (X + 1.0, 1.3, 3.4), 0.26, CIANO, 0.07); visivel(lrD, tre - 0.1); pop(lrD, tre - 0.1, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); apontar(pxD, tso - 0.2, 1.0, "D", 70); espanto(pxD, tcl - 0.2, 1.0); apontar(pxD, tre - 0.1, 1.1, "D", 20)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tba - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: o segredo. Lupa sobre a ilha "NÃO É TOTALMENTE REAL"; "NEM É O OBJETIVO";
#                 moldura de quadro em volta da ilha "IMPRESSÃO DE REAL" (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.86, 0.58, 1), (0.90, 0.76, 0.48, 1), (0.45, 0.30, 0.60, 1))
tpc = T(4, "Peça"); tse = T(4, "segredo"); tsg = T(4, "Segundo"); tjo = T(4, "jogo"); tto = T(4, "totalmente"); tnm = T(4, "nem"); tob = T(4, "objetivo"); tid = T(4, "ideia"); tim = T(4, "impressão")
tP4 = texto3d("tPeca4", "PEÇA 4: O SEGREDO", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
mE = mar("marE", (X + 1.5, 2.0, 0.03), (2.6, 1.3, 0.06)); visivel(mE, t0 - 0.3)
ilE = ilha("ilhaE", (X + 1.5, 2.05, 0.06), 1.1); visivel(ilE, t0 - 0.3); pop(ilE, tse - 0.2, 1.1)
lnE = texto3d("lNelson", "SEGUNDO ROB NELSON, DA ROCKSTAR", (X + 1.0, 1.3, 3.45), 0.15, BRANCO, 0.04); visivel(lnE, tsg - 0.1, tjo - 0.1); pop(lnE, tsg - 0.1, 1.0)
luE = lupa("lupaE", (X + 1.2, 1.3, 2.15), 1.0); visivel(luE, tjo - 0.2, tid - 0.1); pop(luE, tjo - 0.2, 1.1)
key(luE, "location", tjo, (X + 1.1, 1.3, 2.15)); key(luE, "location", tnm, (X + 1.8, 1.3, 2.05))
ltE = texto3d("lTotal", "NÃO É TOTALMENTE REAL", (X + 1.0, 1.3, 3.4), 0.2, VERMELHO, 0.06); visivel(ltE, tjo - 0.1, tnm - 0.1); pop(ltE, tjo - 0.1, 1.0)
loE = texto3d("lObjetivo", "NEM É O OBJETIVO", (X + 1.0, 1.3, 3.4), 0.26, LARANJA, 0.07); visivel(loE, tnm - 0.1, tid - 0.1); pop(loE, tnm - 0.1, 1.0)
moE = moldura("molduraE", (X + 1.5, 1.35, 2.18), 1.8, 1.1); visivel(moE, tid - 0.2); pop(moE, tid - 0.2, 1.0)
fqE = caixa("fundoQuadroE", (X + 1.5, 1.42, 2.18), (1.8, 0.04, 1.1), (0.55, 0.85, 1.0, 1)); visivel(fqE, tid - 0.2); pop(fqE, tid - 0.2, 1.0)
mqE = caixa("marQuadroE", (X + 1.5, 1.38, 1.8), (1.6, 0.03, 0.25), MAR, unico="mar"); visivel(mqE, tid - 0.1); pop(mqE, tid - 0.1, 1.0)
iqE = ilha("ilhaQuadroE", (X + 1.5, 1.3, 1.78), 0.45); visivel(iqE, tid - 0.1); pop(iqE, tid - 0.1, 0.45)
liE = texto3d("lImpressao", "IMPRESSÃO DE REAL", (X + 1.0, 1.3, 3.4), 0.24, VERDE, 0.06); visivel(liE, tid - 0.1); pop(liE, tim - 0.2, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, tpc, 1.0); apontar(pxE, tjo - 0.1, 1.0, "D", 30); espanto(pxE, tnm - 0.1, 1.0); comemorar(pxE, tim - 0.2, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tnm - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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




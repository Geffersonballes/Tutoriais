"""Série 2 — 'Dá para zerar o GTA 6 sem cometer crime?' (lote semanal 06/12, vídeo 2; post 07/12 15:30; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, brasão, uniforme real, personagem ou arte da Rockstar; SEM armas, tiro ou sangue):
placar "CRIMES: 0?" + X "NÃO" + "QUASE" · cela de desenho com um pino roxo atrás das grades e a ficha manchada ·
quadro de missões (90+) com carrinho, cofre de banco e corrente "SEM PULAR" · cofrinho vazio, cadeado na próxima
missão, "SEGUNDO ROB NELSON" · martelo de juiz + carrinho "É CRIME" · troféu "0 VÍTIMAS" + relógio "45 H" ·
disquete de salvar + seta de voltar, claquete "CENA PRONTA" e viatura genérica · CTA SEM CRIME x SEM VÍTIMA, ENCARO x NUNCA.
Base: cena_gta6_despistar_policia.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_zerar_sem_crime.py -- <pasta> [preview t1,t2 | range a,b]"""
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

# =====================================================================
# ZONA A (x = 0) — gancho: placar "CRIMES: 0?"; X "NÃO"; "QUASE"/"CHEGAR PERTO". CTA: SEM CRIME x SEM VÍTIMA, ENCARO x NUNCA
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tze = T(0, "zerar"); tcr = T(0, "crime"); tre = T(0, "Resposta"); tna = T(0, "não"); tma = T(0, "Mas"); tpe = T(0, "perto")
iqA = interroga("iqA", (X + 1.0, 1.3, 3.35), 0.4, AMARELO); visivel(iqA, 0.0, tcr - 0.1); pop(iqA, 0.15, 1.0)
plA = placa("placarA", (X + 1.25, 1.6, 1.75), 2.3, 1.2, (0.12, 0.16, 0.30, 1), AMARELO); visivel(plA, 0.0, t1 + 0.3); pop(plA, 0.1, 1.0)
lcA = texto3d("lCrimes", "CRIMES: 0", (X + 1.25, 1.45, 1.75), 0.36, CIANO, 0.06); visivel(lcA, 0.0, t1 + 0.3); pop(lcA, 0.2, 1.0)
for k in range(3):
    cr = caixa(_id("pisca"), (X + 0.35 + k * 0.9, 1.5, 2.48), (0.18, 0.1, 0.1), [VERMELHO, AMARELO, VERDE][k], unico=f"lampA{k}")
    BRILHO.append(mat([VERMELHO, AMARELO, VERDE][k], f"lampA{k}")); visivel(cr, 0.0, t1 + 0.3); piscar(cr, 0.0, t1 + 0.3, 0.5 + 0.1 * k)
lzA = texto3d("lZerar", "ZERAR SEM CRIME?", (X + 1.0, 1.3, 3.35), 0.3, AMARELO, 0.08); visivel(lzA, tcr - 0.1, tre - 0.1); pop(lzA, tcr - 0.1, 1.0)
xA = xis("xA", (X + 1.25, 1.2, 1.75), 1.4); visivel(xA, tna - 0.1, tma - 0.05); pop(xA, tna - 0.1, 1.4)
lnA = texto3d("lNao", "NÃO", (X + 1.0, 1.3, 3.35), 0.5, VERMELHO, 0.12); visivel(lnA, tre - 0.1, tma - 0.05); pop(lnA, tna - 0.1, 1.0)
lqA = texto3d("lQuase", "MAS DÁ PARA CHEGAR PERTO", (X + 1.0, 1.3, 3.35), 0.2, VERDE, 0.06); visivel(lqA, tma - 0.05, t1 + 0.3); pop(lqA, tma - 0.05, 1.0)
seA = seta_h("setaA", (X + 2.75, 1.3, 1.75), False, VERDE); seA.scale = (0.25, 0.25, 0.25); visivel(seA, tpe - 0.2, t1 + 0.3); pop(seA, tpe - 0.2, 0.25)
# CTA (bloco 7)
t7 = S[7][0]; tsc = T(7, "crime"); tsv = T(7, "vítima"); tvc = T(7, "você"); tde = T(7, "desafio"); tenc = T(7, "encaro"); tnu = T(7, "nunca")
peC1 = caixa("pedC1", (X + 0.35, 1.5, 0.45), (1.4, 1.0, 0.9), (0.96, 0.92, 0.85, 1)); liso(peC1); visivel(peC1, t7 - 0.3)
peC2 = caixa("pedC2", (X + 2.05, 1.5, 0.45), (1.4, 1.0, 0.9), (0.96, 0.92, 0.85, 1)); liso(peC2); visivel(peC2, t7 - 0.3)
xC = xis("xCTA", (X + 0.35, 1.2, 1.5), 0.9); visivel(xC, tsc - 0.2, tvc - 0.1); pop(xC, tsc - 0.2, 0.9)
lsC = texto3d("lSemCrime", "SEM CRIME", (X + 0.35, 1.2, 2.9), 0.26, VERMELHO, 0.08); visivel(lsC, t7 - 0.3, tvc - 0.1); pop(lsC, t7, 1.0)
tfC = trofeu("trofeuCTA", (X + 2.05, 1.5, 0.92), 0.9); visivel(tfC, tsv - 0.2, tvc - 0.1); pop(tfC, tsv - 0.2, 0.9)
lvC = texto3d("lSemVit", "SEM VÍTIMA", (X + 2.05, 1.2, 2.9), 0.26, VERDE, 0.08); visivel(lvC, tsv - 0.3, tvc - 0.1); pop(lvC, tsv - 0.3, 1.0)
ckC = check("ckCTA", (X + 2.05, 1.1, 2.2), 0.8); visivel(ckC, tsv, tvc - 0.1); pop(ckC, tsv, 0.8)
leC = texto3d("lEncaro", "ENCARO", (X + 0.35, 1.2, 2.9), 0.3, AMARELO, 0.1); visivel(leC, tvc - 0.1); pop(leC, tenc - 0.3, 1.0)
lnC = texto3d("lNunca", "NUNCA", (X + 2.05, 1.2, 2.9), 0.3, LARANJA, 0.1); visivel(lnC, tvc - 0.1); pop(lnC, tnu - 0.3, 1.0)
tcC = trofeu("trofeuEnc", (X + 0.35, 1.5, 0.92), 0.9); visivel(tcC, tvc - 0.1); pop(tcC, tde - 0.2, 0.9)
iqC = interroga("iqCTA", (X + 2.05, 1.4, 1.5), 0.35, LARANJA); visivel(iqC, tvc - 0.1); pop(iqC, tde, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
acenar(px, 0.05, 1.0); pensar(px, tze + 0.4, 1.0); espanto(px, tna - 0.1, 1.0); apontar(px, tpe - 0.3, 1.1, "D", 50)
apontar(px, tsc - 0.2, 1.0, "D", 30); comemorar(px, tsv - 0.1, 1.0); apontar(px, tenc - 0.2, 1.0, "D", 40); apontar(px, tnu - 0.2, 1.0, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tre, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: o começo. Cela de desenho com pino roxo atrás das grades; ficha manchada "FICHA SUJA" (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.75, 0.78, 0.82, 1), (0.58, 0.60, 0.66, 1), (0.30, 0.34, 0.48, 1))
tpc = T(1, "Peça"); tco = T(1, "começo"); tab = T(1, "abre"); tlu = T(1, "Lucia"); tpr = T(1, "presa"); tan = T(1, "Antes"); tbo = T(1, "botão"); tfi = T(1, "ficha"); tsu = T(1, "suja")
tP1 = texto3d("tPeca1", "PEÇA 1: O COMEÇO", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
fgB = figura("pinoB", (X + 0.75, 2.0, 0.0), ROXO, 1.0); visivel(fgB, t0 - 0.3); pop(fgB, tlu - 0.2, 1.0)
ceB = cela("celaB", (X + 0.75, 1.6, 0.0), 1.5, 1.9, 6); visivel(ceB, t0 - 0.3); pop(ceB, tpr - 0.2, 1.0)
key(ceB, "location", tpr - 0.2, (X + 0.75, 1.6, 2.6)); key(ceB, "location", tpr + 0.15, (X + 0.75, 1.6, 0.0))
lpB = texto3d("lPresa", "PRESA", (X + 1.0, 1.2, 3.4), 0.3, VERMELHO, 0.08); visivel(lpB, tpr - 0.2, tan - 0.1); pop(lpB, tpr - 0.2, 1.0)
cbB = caixa("controleB", (X + 2.15, 1.4, 0.95), (0.8, 0.3, 0.4), ESCURO); liso(cbB); visivel(cbB, tan - 0.2, tfi); pop(cbB, tan - 0.2, 1.0)
btB = cilindro("botaoB", (X + 2.3, 1.22, 1.0), 0.09, 0.08, VERDE, seg=16, unico="botaoB"); btB.rotation_euler = (math.radians(90), 0, 0); BRILHO.append(mat(VERDE, "botaoB")); visivel(btB, tan - 0.2, tfi); pop(btB, tbo - 0.2, 1.4)
fiB = ficha("fichaB", (X + 2.15, 1.35, 1.35), 1.2); visivel(fiB, tfi - 0.2); pop(fiB, tfi - 0.2, 1.2)
for k, (dx, dz) in enumerate(((-0.15, -0.1), (0.2, -0.3), (0.0, 0.1))):
    mc = mancha(_id("manchaB"), (X + 2.15 + dx, 1.25, 1.35 + dz), 0.9); visivel(mc, tsu - 0.15 + 0.08 * k); pop(mc, tsu - 0.15 + 0.08 * k, 1.0)
lsB = texto3d("lFicha", "FICHA SUJA", (X + 1.0, 1.2, 3.4), 0.3, LARANJA, 0.08); visivel(lsB, tfi - 0.2); pop(lsB, tfi - 0.2, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tpc, 1.0); apontar(pxB, tlu - 0.2, 1.0, "D", 40); espanto(pxB, tpr - 0.1, 1.0); apontar(pxB, tfi - 0.2, 1.2, "D", 60)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tan, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: as missões. Quadro com cartões (90+); carrinho, cofre de banco; corrente "SEM PULAR" (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tmi = T(2, "missões"); tno = T(2, "noventa"); tro = T(2, "roubar"); tca = T(2, "carro"); tas = T(2, "assalto"); tba = T(2, "banco"); tpu = T(2, "pular")
tP2 = texto3d("tPeca2", "PEÇA 2: AS MISSÕES", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
qdC = placa("quadroC", (X + 1.25, 1.75, 1.75), 2.6, 2.1, (0.20, 0.32, 0.30, 1), (0.55, 0.36, 0.20, 1)); visivel(qdC, t0 - 0.3); pop(qdC, tmi - 0.2, 1.0)
CORC = [AZUL, VERMELHO, VERDE, ROXO, LARANJA, ROSA]
for i in range(3):
    for j in range(3):
        k = i * 3 + j
        cc = cartao(_id("cartC"), (X + 0.5 + i * 0.75, 1.65, 2.4 - j * 0.6), CORC[k % 6], 1.0); visivel(cc, tmi - 0.1 + 0.05 * k); pop(cc, tmi - 0.1 + 0.05 * k, 1.0)
l9C = texto3d("l90", "90+", (X + 1.0, 1.2, 3.4), 0.45, AMARELO, 0.12); visivel(l9C, tno - 0.2, tro - 0.1); pop(l9C, tno - 0.2, 1.0)
caC = carrinho("carroC", (X + 0.6, 1.2, 0.0), AMARELO, 0.4); visivel(caC, tro - 0.2); pop(caC, tro - 0.2, 0.4)
saC = caixa("sacoC", (X + 1.35, 1.2, 0.35), (0.5, 0.4, 0.6), (0.65, 0.50, 0.30, 1)); liso(saC); visivel(saC, tas - 0.2); pop(saC, tas - 0.2, 1.0)
cfC, cwC = cofre("cofreC", (X + 2.2, 1.2, 0.65), 0.75); visivel(cfC, tba - 0.25); pop(cfC, tba - 0.25, 0.75)
key(cwC, "rotation_euler", tba, (0, 0, 0)); key(cwC, "rotation_euler", t1, (0, math.radians(240), 0))
lrC = texto3d("lRoubo", "CARRO · ASSALTO · BANCO", (X + 1.0, 1.2, 3.4), 0.18, VERMELHO, 0.05); visivel(lrC, tro - 0.1, tpu - 0.2); pop(lrC, tro - 0.1, 1.0)
chC = corrente("correnteC", (X + 1.25, 1.4, 1.2), 7, 0.36); visivel(chC, tpu - 0.25); pop(chC, tpu - 0.25, 1.0)
lpC = texto3d("lPular", "SEM PULAR", (X + 1.0, 1.2, 3.4), 0.32, LARANJA, 0.08); visivel(lpC, tpu - 0.2); pop(lpC, tpu - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
apontar(pxC, tmi - 0.1, 1.0, "D", 60); espanto(pxC, tno - 0.2, 1.0); apontar(pxC, tro, 1.2, "D", 20); pensar(pxC, tpu - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tro - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o dinheiro. Cofrinho quase vazio; cadeado na próxima missão; "SEGUNDO ROB NELSON" (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.98, 0.85, 0.45, 1), (0.85, 0.68, 0.30, 1), (0.30, 0.40, 0.30, 1))
tpc = T(3, "Peça"); tdi = T(3, "dinheiro"); tsg = T(3, "Segundo"); tne = T(3, "Nelson"); tmi = T(3, "missões"); tav = T(3, "avançar"); tci = T(3, "cita"); tve = T(3, "vender"); tas = T(3, "assaltar")
tP3 = texto3d("tPeca3", "PEÇA 3: O DINHEIRO", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
pqD = cofrinho("cofrinhoD", (X + 0.85, 1.5, 0.0), 0.95); visivel(pqD, t0 - 0.3); pop(pqD, tdi - 0.2, 0.95)
for k in range(3):
    mo = moeda(_id("moedaD"), (X + 0.85, 1.5, 2.2), 1.0); visivel(mo, tdi + 0.1 * k, tdi + 0.6 + 0.1 * k)
    key(mo, "location", tdi + 0.1 * k, (X + 0.85, 1.5, 2.2)); key(mo, "location", tdi + 0.5 + 0.1 * k, (X + 0.85, 1.5, 1.05))
lgD = texto3d("lNelson", "SEGUNDO ROB NELSON, DA ROCKSTAR", (X + 1.0, 1.2, 3.45), 0.15, BRANCO, 0.04); visivel(lgD, tsg - 0.1, tci - 0.1); pop(lgD, tsg - 0.1, 1.0)
cnD = cartao("cartaoD", (X + 2.2, 1.45, 1.4), AZUL, 1.6); visivel(cnD, tmi - 0.2); pop(cnD, tmi - 0.2, 1.6)
ldD = cadeado("cadeadoD", (X + 2.2, 1.25, 1.35), 1.0); visivel(ldD, tav - 0.2, tve - 0.1); pop(ldD, tav - 0.2, 1.0)
lnD = texto3d("lNaoDa", "SÓ MISSÃO NÃO PAGA", (X + 1.0, 1.2, 2.85), 0.2, VERMELHO, 0.05); visivel(lnD, tmi - 0.1, tci - 0.1); pop(lnD, tmi - 0.1, 1.0)
caD = carrinho("carroD", (X + 2.2, 1.3, 0.0), VERMELHO, 0.4); visivel(caD, tve - 0.2); pop(caD, tve - 0.2, 0.4)
lcD = texto3d("lJeitos", "VENDER CARRO · ASSALTAR", (X + 1.0, 1.2, 3.45), 0.18, LARANJA, 0.05); visivel(lcD, tci - 0.1); pop(lcD, tci - 0.1, 1.0)
for k in range(3):
    mo2 = moeda(_id("moedaD2"), (X + 2.2 + 0.3 * (k - 1), 1.2, 2.3), 1.0); visivel(mo2, tas); pop(mo2, tas + 0.08 * k, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); apontar(pxD, tdi, 1.0, "D", 30); espanto(pxD, tav - 0.2, 1.1); apontar(pxD, tve - 0.1, 1.0, "D", 20)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tmi - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — a lei de verdade: martelo de juiz batendo; carrinho + "É CRIME"; "MESMO SEM FERIDOS" (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.70, 0.55, 0.40, 1), (0.55, 0.40, 0.28, 1), (0.35, 0.25, 0.20, 1))
tle = T(4, "lei"); tve = T(4, "verdade"); tnao = T(4, "não"); tro = T(4, "Roubar"); tcr = T(4, "crime"); tme = T(4, "mesmo"); tma = T(4, "machucar")
llE = texto3d("lLei", "NA LEI DE VERDADE", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(llE, t0 - 0.3); pop(llE, tle - 0.15, 1.0)
mjE, pvE = martelo_juiz("marteloE", 0.22); mjE.location = (X + 0.95, 1.6, 0.07); visivel(mjE, t0 - 0.3); pop(mjE, tle - 0.2, 1.0)
for tb in (tnao - 0.15, tcr - 0.15):
    key(pvE, "rotation_euler", tb - 0.3, (math.radians(-35), 0, 0)); key(pvE, "rotation_euler", tb, (0, 0, 0))
caE = carrinho("carroE", (X + 2.2, 1.4, 0.0), AMARELO, 0.45); visivel(caE, tro - 0.2); pop(caE, tro - 0.2, 0.45)
lcE = texto3d("lCrime", "É CRIME", (X + 1.0, 1.2, 3.35), 0.42, VERMELHO, 0.1); visivel(lcE, tcr - 0.2); pop(lcE, tcr - 0.2, 1.0)
lnE = texto3d("lNaoE", "NÃO", (X + 1.0, 1.2, 3.35), 0.42, VERMELHO, 0.1); visivel(lnE, tnao - 0.2, tcr - 0.2); pop(lnE, tnao - 0.2, 1.0)
lmE = texto3d("lMesmo", "MESMO SEM FERIDOS", (X + 2.2, 1.2, 2.2), 0.13, BRANCO, 0.04); visivel(lmE, tme - 0.1); pop(lmE, tme - 0.1, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, t0, 1.0); espanto(pxE, tnao - 0.1, 1.0); apontar(pxE, tro - 0.1, 1.0, "D", 20); apontar(pxE, tma - 0.3, 1.0, "D", 50)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tro - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — a virada: troféu "0 VÍTIMAS"; relógio "45 H"; "SEGUNDO A POLYGON" (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tvi = T(5, "virada"); tjo = T(5, "jogador"); tga = T(5, "Gabriel"); tpo = T(5, "Polygon"); tze = T(5, "zerou"); tvd = T(5, "vida"); tqu = T(5, "quarenta"); tho = T(5, "horas")
lvF = texto3d("lVirada", "A VIRADA", (X + 1.0, 1.3, ZT), 0.3, VERDE, 0.08); visivel(lvF, t0 - 0.3); pop(lvF, tvi - 0.15, 1.0)
fgF = figura("pinoF", (X + 0.85, 1.6, 0.0), AZUL, 1.0); visivel(fgF, tjo - 0.2); pop(fgF, tjo - 0.2, 1.0)
lgF = texto3d("lPolygon", "SEGUNDO A POLYGON", (X + 1.0, 1.2, 3.45), 0.17, BRANCO, 0.04); visivel(lgF, tpo - 0.2, tvd - 0.2); pop(lgF, tpo - 0.2, 1.0)
tfF = trofeu("trofeuF", (X + 2.15, 1.5, 0.0), 1.3); visivel(tfF, tze - 0.2); pop(tfF, tze - 0.2, 1.3)
l0F = texto3d("l0Vit", "0 VÍTIMAS", (X + 1.0, 1.2, 3.45), 0.3, OURO, 0.08); visivel(l0F, tvd - 0.2); pop(l0F, tvd - 0.2, 1.0)
rlF, pvF = relogio("relogioF", (X + 0.85, 1.4, 2.2), 0.9); visivel(rlF, tqu - 0.25); pop(rlF, tqu - 0.25, 0.9)
key(pvF, "rotation_euler", tqu, (0, 0, 0)); key(pvF, "rotation_euler", t1, (0, math.radians(720), 0))
lhF = texto3d("l45h", "~45 H", (X + 2.15, 1.2, 2.45), 0.28, CIANO, 0.07); visivel(lhF, tqu - 0.2); pop(lhF, tqu - 0.2, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
espanto(pxF, tvi - 0.2, 1.0); apontar(pxF, tga - 0.2, 1.0, "D", 30); comemorar(pxF, tvd - 0.2, 1.2); apontar(pxF, tho - 0.3, 1.0, "D", 50)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tze - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA G (x = 240) — peça 4: o truque. Disquete + seta de voltar; claquete "CENA PRONTA: NÃO CONTA"; viatura genérica (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[6]; X = 240; CX = X + 0.9
sala("G", X, (0.70, 0.85, 0.55, 1), (0.55, 0.70, 0.40, 1), (0.28, 0.40, 0.30, 1))
tpc = T(6, "Peça"); ttr = T(6, "truque"); tsl = T(6, "salvava"); tvo = T(6, "voltava"); ter = T(6, "errado"); tce = T(6, "cenas"); tcn = T(6, "conta"); tms = T(6, "missão"); tpo = T(6, "polícia"); tre = T(6, "resolver")
tP4 = texto3d("tPeca4", "PEÇA 4: O TRUQUE", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
dqG = disquete("disqueteG", (X + 0.9, 1.4, 1.9), 1.0); visivel(dqG, tsl - 0.2, tce - 0.15); pop(dqG, tsl - 0.2, 1.0)
lsG = texto3d("lSalva", "SALVA TODA HORA", (X + 1.0, 1.2, 3.4), 0.24, AZUL, 0.06); visivel(lsG, tsl - 0.2, tvo - 0.1); pop(lsG, tsl - 0.2, 1.0)
svG = seta_volta("setaVolta", (X + 2.1, 1.4, 1.9), 1.0, VERDE); visivel(svG, tvo - 0.2, tce - 0.15); pop(svG, tvo - 0.2, 1.0)
key(svG, "rotation_euler", tvo, (0, 0, 0)); key(svG, "rotation_euler", tce - 0.15, (0, math.radians(-360), 0))
lvG = texto3d("lVolta", "DEU ERRADO? VOLTA", (X + 1.0, 1.2, 3.4), 0.22, VERDE, 0.06); visivel(lvG, tvo - 0.1, tce - 0.15); pop(lvG, tvo - 0.1, 1.0)
clG, cpG = claquete("claqueteG", (X + 1.2, 1.4, 1.8), 1.3); visivel(clG, tce - 0.15, tms - 0.1); pop(clG, tce - 0.15, 1.3)
key(cpG, "rotation_euler", tce, (0, math.radians(-30), 0)); key(cpG, "rotation_euler", tce + 0.25, (0, 0, 0))
lcG = texto3d("lCena", "CENA PRONTA: NÃO CONTA", (X + 1.0, 1.2, 3.4), 0.19, LARANJA, 0.05); visivel(lcG, tce - 0.15, tms - 0.1); pop(lcG, tce - 0.15, 1.0)
vtG = carrinho("viaturaG", (X + 1.4, 1.5, 0.0), BRANCO, 0.5, giroflex=True); visivel(vtG, tms - 0.15); pop(vtG, tpo - 0.2, 0.5)
lpG = texto3d("lPolicia", "A POLÍCIA RESOLVEU", (X + 1.0, 1.2, 3.4), 0.21, CIANO, 0.06); visivel(lpG, tpo - 0.2); pop(lpG, tpo - 0.2, 1.0)
ckG = check("ckG", (X + 1.4, 1.1, 2.0), 0.8); visivel(ckG, tre); pop(ckG, tre, 0.8)
pxG = pixel("pixelG", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxG["raiz"], 16); respirar(pxG, t0 - 0.3, t1 + 0.3)
pensar(pxG, tpc, 1.0); apontar(pxG, tsl - 0.1, 1.0, "D", 50); apontar(pxG, tce - 0.1, 1.0, "D", 30); comemorar(pxG, tre - 0.2, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tce - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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




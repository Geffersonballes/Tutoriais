"""Série 2 — 'Por que o mapa do GTA 6 parece maior do que é?' (lote semanal 06/12, vídeo 18; post 12/12 21:30; estilo C
cartoon, mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, personagem ou arte da Rockstar; SEM armas, tiro nem sangue; SEM crime):
2 mapas de desenho ("GTA 5" pequeno x "GTA 6" o dobro) + lupa + "?" + 4 cartões · prédios que brotam no centro ("2x") e em
volta ("11x") · rua larga que estreita e prédios novos dos lados · prédio "casa de boneca" que abre a fachada (salas), seta
ao telhado e beco · 6 regiões (prédio, ilha, pântano, casinha, fábrica, montanha) · mapa com névoa e "?" grande · CTA
CIDADE x MATO.
Base: cena_gta6_dinheiro.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_mapa.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(1218)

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



# ---------------------------------------------------------------- modelos novos desta cena (furtividade; genéricos, sem marca, SEM armas)
PELE_O = (0.98, 0.76, 0.62, 1)
def guarda(nome, loc, s=1.0, cor=(0.35, 0.45, 0.62, 1)):
    """Guarda de desenho genérico (pino + boné sem brasão). Olha para -X (esquerda) por padrão."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("gdC"), (0, 0, 0), 0.2, 0.4, cor, unico="gdC"); filho(v, c); c.location = (0, 0, 0.42)
    h = esfera(_id("gdH"), (0, 0, 0), 0.2, PELE_O, sub=3, unico="gdH"); filho(v, h); h.location = (0, 0, 0.98); liso(h)
    b = cilindro(_id("gdB"), (0, 0, 0), 0.2, 0.1, (0.15, 0.18, 0.30, 1), seg=16, unico="gdB"); filho(v, b); b.location = (0, 0, 1.13)
    a = caixa(_id("gdA"), (0, 0, 0), (0.22, 0.3, 0.04), (0.15, 0.18, 0.30, 1), unico="gdB"); filho(v, a); a.location = (-0.22, 0, 1.1)
    o = esfera(_id("gdO"), (0, 0, 0), 0.04, ESCURO, sub=1, unico="gdO"); filho(v, o); o.location = (-0.17, -0.1, 1.0)
    return v

def cone_visao(nome, piv_loc, comp=2.6, abre=0.75, cor=AMARELO):
    """Cone de visão achatado (triângulo de desenho) saindo do olho do guarda para -X. Devolve (pivô, cone)."""
    p = vazio(nome, piv_loc)
    c = cilindro(_id("cvC"), (0, 0, 0), 0.04, comp, cor, seg=20, r2=abre, unico="cv" + str(cor[:3])); filho(p, c)
    c.rotation_euler = (0, math.radians(-90), 0); c.location = (-comp / 2, 0, 0); c.scale = (1, 0.12, 1)
    BRILHO.append(mat(cor, "cv" + str(cor[:3])))
    return p, c

def orelha(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    e = esfera(_id("orE"), (0, 0, 0), 0.45, PELE_O, sub=3, unico="orE"); filho(v, e); e.scale = (0.7, 0.3, 1.0); liso(e)
    i = anel(_id("orI"), (0, 0, 0), 0.2, 0.07, (0.92, 0.55, 0.50, 1), seg=20, unico="orI"); filho(v, i); i.location = (0.02, -0.12, 0.08); i.rotation_euler = (math.radians(90), 0, 0); i.scale = (0.9, 1.0, 1.4)
    return v

def ondas(nome, loc, n=3, r0=0.3, passo=0.25, cor=VERMELHO):
    """Anéis concêntricos de som virados para a câmera. Devolve a lista de anéis."""
    obs = []
    for k in range(n):
        a = anel(_id(nome), loc, r0 + k * passo, 0.05, cor, seg=28, unico="on" + str(cor[:3])); a.rotation_euler = (math.radians(90), 0, 0); obs.append(a)
    BRILHO.append(mat(cor, "on" + str(cor[:3])))
    return obs

def pulsar(obs, t0, t1, periodo=0.5):
    for k, a in enumerate(obs):
        t = t0 + k * periodo / len(obs)
        while t < t1:
            a.scale = (0.6,) * 3; a.keyframe_insert("scale", frame=f(t))
            a.scale = (1.15,) * 3; a.keyframe_insert("scale", frame=f(min(t1, t + periodo * 0.9)))
            t += periodo

def garrafa(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = cilindro(_id("gfC"), (0, 0, 0), 0.14, 0.42, (0.25, 0.70, 0.45, 1), seg=14, unico="gfC"); filho(v, c); c.location = (0, 0, 0.21); liso(c)
    p = cilindro(_id("gfP"), (0, 0, 0), 0.05, 0.2, (0.25, 0.70, 0.45, 1), seg=10, r2=0.04, unico="gfC"); filho(v, p); p.location = (0, 0, 0.5)
    t = cilindro(_id("gfT"), (0, 0, 0), 0.055, 0.05, OURO, seg=10, unico="gfT"); filho(v, t); t.location = (0, 0, 0.62)
    return v

def nota(nome, loc, s=1.0, cor=CIANO):
    """Nota musical de desenho (assobio)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("ntB"), (0, 0, 0), 0.18, cor, sub=2, unico="nt" + str(cor[:3])); filho(v, b); b.scale = (1.3, 0.5, 0.9); b.rotation_euler = (0, math.radians(-20), 0); liso(b)
    h = caixa(_id("ntH"), (0, 0, 0), (0.05, 0.05, 0.6), cor, unico="nt" + str(cor[:3])); filho(v, h); h.location = (0.2, 0, 0.3)
    fl = caixa(_id("ntF"), (0, 0, 0), (0.22, 0.05, 0.08), cor, unico="nt" + str(cor[:3])); filho(v, fl); fl.location = (0.3, 0, 0.55); fl.rotation_euler = (0, math.radians(30), 0)
    BRILHO.append(mat(cor, "nt" + str(cor[:3])))
    return v

def trailer(nome, loc, s=1.0):
    """Trailer de camping de brinquedo (sem marca)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("trlC"), (0, 0, 0), (1.9, 0.9, 1.1), BRANCO, unico="trlC"); filho(v, c); c.location = (0, 0, 0.85); liso(c)
    f_ = caixa(_id("trlF"), (0, 0, 0), (1.92, 0.92, 0.16), (0.30, 0.75, 0.85, 1), unico="trlF"); filho(v, f_); f_.location = (0, 0, 0.7)
    j = caixa(_id("trlJ"), (0, 0, 0), (0.5, 0.04, 0.3), (0.78, 0.92, 1.0, 1), unico="carB"); filho(v, j); j.location = (0.4, -0.46, 1.05)
    rd = cilindro(_id("roda"), (0, 0, 0), 0.24, 1.0, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(v, rd); rd.location = (0, 0, 0.24)
    return v

def parede_tijolo(nome, loc, larg=1.3, alt=1.5):
    v = vazio(nome, loc)
    c = caixa(_id("ptC"), (0, 0, 0), (larg, 0.35, alt), (0.80, 0.42, 0.30, 1), unico="ptC"); filho(v, c); c.location = (0, 0, alt / 2)
    for j in range(4):
        l = caixa(_id("ptL"), (0, 0, 0), (larg + 0.01, 0.37, 0.04), (0.92, 0.85, 0.75, 1), unico="ptL"); filho(v, l); l.location = (0, 0, 0.3 + j * 0.33)
    return v

def lua(nome, loc, s=1.0):
    m = esfera(nome, loc, 0.4 * s, (1.0, 0.95, 0.70, 1), sub=3, unico="lua"); liso(m); BRILHO.append(mat((1.0, 0.95, 0.70, 1), "lua")); return m

def botao(nome, loc, s=1.0):
    """Botão redondo grande de controle genérico. Devolve (raiz, tampa)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = cilindro(_id("btB"), (0, 0, 0), 0.5, 0.2, ESCURO, seg=28, unico="btB"); filho(v, b)
    t = cilindro(_id("btT"), (0, 0, 0), 0.38, 0.2, VERMELHO, seg=28, unico="btT"); filho(v, t); t.location = (0, 0, 0.18); liso(t)
    BRILHO.append(mat(VERMELHO, "btT"))
    return v, t

def agachar(P, t, dur=0.35, fator=0.68):
    r = P["raiz"]; s = r.scale.x
    r.scale = (s, s, s); r.keyframe_insert("scale", frame=f(t))
    r.scale = (s * 1.05, s * 1.05, s * fator); r.keyframe_insert("scale", frame=f(t + dur))

def levantar(P, t, dur=0.35):
    r = P["raiz"]; s = r.scale.x
    r.keyframe_insert("scale", frame=f(t))
    r.scale = (PX, PX, PX); r.keyframe_insert("scale", frame=f(t + dur))

def girar_para(ob, t, graus, dur=0.3):
    ob.keyframe_insert("rotation_euler", frame=f(t))
    ob.rotation_euler = (0, 0, math.radians(graus)); ob.keyframe_insert("rotation_euler", frame=f(t + dur))

def mira(piv, t, graus):
    key(piv, "rotation_euler", t, (0, math.radians(graus), 0))


# ---------------------------------------------------------------- modelos novos desta cena (animais; genéricos, sem marca, SEM armas)
VERDE_J = (0.30, 0.52, 0.26, 1); VERDE_JC = (0.62, 0.78, 0.42, 1); AGUA = (0.22, 0.55, 0.78, 1)
def jacare(nome, loc, s=1.0):
    """Jacaré de desenho, de perfil, boca para -X. Devolve (raiz, mandíbula de baixo)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("jcC"), (0, 0, 0), 0.28, 1.3, VERDE_J, unico="jcC"); filho(v, c); c.location = (0, 0, 0.32); c.rotation_euler = (0, math.radians(90), 0); c.scale = (0.8, 1.0, 1.0)
    for k in range(4):
        e = caixa(_id("jcE"), (0, 0, 0), (0.14, 0.14, 0.1), (0.22, 0.40, 0.20, 1), unico="jcE"); filho(v, e); e.location = (-0.45 + k * 0.32, 0, 0.56); e.rotation_euler = (0, math.radians(45), 0)
    rb = cilindro(_id("jcR"), (0, 0, 0), 0.22, 1.1, VERDE_J, seg=12, r2=0.02, unico="jcC"); filho(v, rb); rb.location = (1.15, 0, 0.28); rb.rotation_euler = (0, math.radians(90), 0)
    sup = caixa(_id("jcS"), (0, 0, 0), (0.85, 0.42, 0.16), VERDE_J, unico="jcC"); filho(v, sup); sup.location = (-0.98, 0, 0.42); liso(sup)
    for dy in (-0.14, 0.14):
        o = esfera(_id("jcO"), (0, 0, 0), 0.1, (0.98, 0.92, 0.35, 1), sub=2, unico="jcO"); filho(v, o); o.location = (-0.72, dy, 0.56); liso(o)
        p = esfera(_id("jcP"), (0, 0, 0), 0.045, ESCURO, sub=1, unico="jcP"); filho(v, p); p.location = (-0.79, dy - 0.05, 0.58)
    BRILHO.append(mat((0.98, 0.92, 0.35, 1), "jcO"))
    for k in range(4):
        d = caixa(_id("jcD"), (0, 0, 0), (0.06, 0.4, 0.07), BRANCO, unico="jcD"); filho(v, d); d.location = (-1.32 + k * 0.18, 0, 0.32)
    jw = vazio(_id("jcJ")); filho(v, jw); jw.location = (-0.58, 0, 0.3)
    inf = caixa(_id("jcI"), (0, 0, 0), (0.8, 0.38, 0.12), VERDE_JC, unico="jcI"); filho(jw, inf); inf.location = (-0.4, 0, -0.04); liso(inf)
    for dx in (-0.45, 0.45):
        for dy in (-0.26, 0.26):
            p = cilindro(_id("jcPe"), (0, 0, 0), 0.08, 0.3, VERDE_J, seg=8, unico="jcC"); filho(v, p); p.location = (dx, dy, 0.12)
    return v, jw

def boca(jw, t, abre=-28, dur=0.25):
    key(jw, "rotation_euler", t, (0, 0, 0)); key(jw, "rotation_euler", t + dur, (0, math.radians(abre), 0))

def fecha(jw, t, dur=0.25):
    jw.keyframe_insert("rotation_euler", frame=f(t)); key(jw, "rotation_euler", t + dur, (0, 0, 0))

def agua(nome, loc, larg=3.6, prof=2.4):
    a = caixa(nome, loc, (larg, prof, 0.06), AGUA)
    for k in range(5):
        o = caixa(_id(nome + "on"), (loc[0] - larg / 2 + 0.4 + k * larg / 5, loc[1] - prof / 2 + 0.3 + (k % 2) * 0.5, loc[2] + 0.04), (0.35, 0.05, 0.02), (0.75, 0.90, 1.0, 1), unico="onda")
    return a

def mangue(nome, loc, s=1.0):
    """Árvore de mangue de desenho: raízes em arco + copa."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    t = cilindro(_id("mgT"), (0, 0, 0), 0.1, 1.2, (0.45, 0.30, 0.18, 1), seg=8, unico="mgT"); filho(v, t); t.location = (0, 0, 0.9)
    for ang in (0, 120, 240):
        r = cilindro(_id("mgR"), (0, 0, 0), 0.05, 0.7, (0.45, 0.30, 0.18, 1), seg=6, unico="mgT"); filho(v, r)
        r.location = (0.22 * math.cos(math.radians(ang)), 0.22 * math.sin(math.radians(ang)), 0.3); r.rotation_euler = (0, math.radians(25), math.radians(ang))
    for dx, dz, rr in ((-0.3, 1.55, 0.42), (0.25, 1.65, 0.46), (0.0, 1.95, 0.4)):
        c = esfera(_id("mgC"), (0, 0, 0), rr, (0.22, 0.58, 0.30, 1), sub=2, unico="mgC"); filho(v, c); c.location = (dx, 0, dz); liso(c)
    return v

def ave(nome, loc, s=1.0, cor=(1.0, 0.55, 0.70, 1)):
    """Ave pernalta de desenho (tipo garça/flamingo genérico), olhando para -X."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("avB"), (0, 0, 0), 0.3, cor, sub=3, unico="avB" + str(cor[:3])); filho(v, b); b.location = (0, 0, 1.0); b.scale = (1.3, 0.8, 0.85); liso(b)
    n = cilindro(_id("avN"), (0, 0, 0), 0.05, 0.55, cor, seg=8, unico="avB" + str(cor[:3])); filho(v, n); n.location = (-0.28, 0, 1.38); n.rotation_euler = (0, math.radians(-15), 0)
    h = esfera(_id("avH"), (0, 0, 0), 0.12, cor, sub=2, unico="avB" + str(cor[:3])); filho(v, h); h.location = (-0.35, 0, 1.68); liso(h)
    bi = cilindro(_id("avBi"), (0, 0, 0), 0.04, 0.22, ESCURO, seg=6, r2=0.0, unico="avBi"); filho(v, bi); bi.location = (-0.52, 0, 1.64); bi.rotation_euler = (0, math.radians(-100), 0)
    o = esfera(_id("avO"), (0, 0, 0), 0.03, ESCURO, sub=1, unico="avBi"); filho(v, o); o.location = (-0.4, -0.1, 1.72)
    for dy in (-0.08, 0.08):
        p = cilindro(_id("avP"), (0, 0, 0), 0.022, 0.8, (0.95, 0.45, 0.30, 1), seg=6, unico="avP"); filho(v, p); p.location = (0.02, dy, 0.4)
    return v

def binoculo(nome, loc, s=1.0):
    """Binóculo genérico, lentes para a câmera (-Y)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx in (-0.22, 0.22):
        c = cilindro(_id("bnC"), (0, 0, 0), 0.17, 0.5, ESCURO, seg=20, unico="bnC"); filho(v, c); c.location = (dx, 0, 0); c.rotation_euler = (math.radians(90), 0, 0)
        l = cilindro(_id("bnL"), (0, 0, 0), 0.13, 0.03, CIANO, seg=20, unico="bnL"); filho(v, l); l.location = (dx, -0.26, 0); l.rotation_euler = (math.radians(90), 0, 0)
        a = anel(_id("bnA"), (0, 0, 0), 0.17, 0.03, LARANJA, seg=20, unico="bnA"); filho(v, a); a.location = (dx, -0.25, 0); a.rotation_euler = (math.radians(90), 0, 0)
    p = caixa(_id("bnP"), (0, 0, 0), (0.28, 0.22, 0.12), CINZA, unico="bnP"); filho(v, p)
    BRILHO.append(mat(CIANO, "bnL"))
    return v

def coracao(nome, loc, s=1.0, cor=ROSA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx in (-0.13, 0.13):
        e = esfera(_id("ccE"), (0, 0, 0), 0.19, cor, sub=2, unico="cc" + str(cor[:3])); filho(v, e); e.location = (dx, 0, 0.08); e.scale = (1, 0.5, 1); liso(e)
    d = caixa(_id("ccD"), (0, 0, 0), (0.34, 0.18, 0.34), cor, unico="cc" + str(cor[:3])); filho(v, d); d.location = (0, 0, -0.1); d.rotation_euler = (0, math.radians(45), 0)
    BRILHO.append(mat(cor, "cc" + str(cor[:3])))
    return v

def piscina(nome, loc):
    v = vazio(nome, loc)
    b = caixa(_id("psB"), (0, 0, 0), (1.7, 1.0, 0.28), BRANCO, unico="psB"); filho(v, b); b.location = (0, 0, 0.14)
    a = caixa(_id("psA"), (0, 0, 0), (1.5, 0.82, 0.3), (0.35, 0.80, 0.95, 1), unico="psA"); filho(v, a); a.location = (0, 0, 0.16)
    BRILHO.append(mat((0.35, 0.80, 0.95, 1), "psA"))
    return v

def balanco(ob, t0, t1, amp=6, periodo=0.8):
    t = t0; k = 0
    while t < t1:
        key(ob, "rotation_euler", t, (0, math.radians(amp if k % 2 else -amp), 0)); t += periodo / 2; k += 1


# ---------------------------------------------------------------- modelos novos desta cena (água; genéricos, sem marca, SEM armas)
TURQ = (0.25, 0.88, 0.85, 1); AZUL_F = (0.06, 0.16, 0.45, 1); AREIA = (0.95, 0.84, 0.58, 1); DINHEIRO = (0.45, 0.78, 0.38, 1)
def lerp(a, b, u): return tuple(a[i] + (b[i] - a[i]) * u for i in range(3)) + (1,)

def mar(nome, loc, larg=3.6, prof=2.4, cor=AGUA):
    """Água de desenho com ondinhas brancas (as ondinhas sobem e descem)."""
    a = caixa(nome, loc, (larg, prof, 0.06), cor)
    ons = []
    for k in range(6):
        o = caixa(_id(nome + "on"), (loc[0] - larg / 2 + 0.35 + k * larg / 6, loc[1] - prof / 2 + 0.3 + (k % 3) * 0.55, loc[2] + 0.05),
                  (0.32, 0.05, 0.03), (0.80, 0.94, 1.0, 1), unico="ondaB")
        ons.append(o)
    return a, ons

def ondular(obs, t0, t1, amp=0.05, periodo=0.9):
    for k, o in enumerate(obs):
        z0 = o.location.z; t = t0 + (k % 3) * 0.15; j = 0
        while t < t1:
            key(o, "location", t, (o.location.x, o.location.y, z0 + (amp if j % 2 else 0))); t += periodo / 2; j += 1

def saco(nome, loc, s=1.0):
    """Saco de dinheiro de desenho com '$'."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("scB"), (0, 0, 0), 0.5, DINHEIRO, sub=3, unico="scB"); filho(v, b); b.location = (0, 0, 0.5); b.scale = (1, 0.85, 0.95); liso(b)
    n = cilindro(_id("scN"), (0, 0, 0), 0.16, 0.18, (0.35, 0.62, 0.30, 1), seg=12, unico="scN"); filho(v, n); n.location = (0, 0, 1.02)
    f_ = esfera(_id("scF"), (0, 0, 0), 0.14, DINHEIRO, sub=2, unico="scB"); filho(v, f_); f_.location = (0, 0, 1.2); f_.scale = (1.3, 0.8, 0.7); liso(f_)
    t = texto3d(_id("scT"), "$", (0, 0, 0), 0.55, (0.98, 0.95, 0.55, 1), 0.06); filho(v, t); t.location = (0, -0.45, 0.5); t.rotation_euler = (math.radians(90), 0, 0)
    return v

def carimbo(nome, texto, loc, s=1.0, cor=VERMELHO, inclina=-12):
    """Carimbo: moldura vermelha + texto, levemente inclinado."""
    v = vazio(nome, loc); v.scale = (s, s, s); v.rotation_euler = (0, math.radians(inclina), 0)
    larg = 0.32 * len(texto) + 0.3
    for dz in (-0.3, 0.3):
        b = caixa(_id("cbB"), (0, 0, 0), (larg, 0.06, 0.07), cor, unico="cbB" + str(cor[:3])); filho(v, b); b.location = (0, 0, dz)
    for dx in (-larg / 2, larg / 2):
        b = caixa(_id("cbL"), (0, 0, 0), (0.07, 0.06, 0.67), cor, unico="cbB" + str(cor[:3])); filho(v, b); b.location = (dx, 0, 0)
    t = texto3d(_id("cbT"), texto, (0, 0, 0), 0.42, cor, 0.06); filho(v, t); t.location = (0, 0, 0); t.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(cor, "cbB" + str(cor[:3])))
    return v

def barco(nome, loc, s=1.0, cor=BRANCO):
    """Lancha de desenho genérica (casco + cabine), proa para +X."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("bcC"), (0, 0, 0), (2.0, 0.8, 0.45), cor, unico="bcC" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.22); liso(c)
    p = cilindro(_id("bcP"), (0, 0, 0), 0.4, 0.45, cor, seg=3, unico="bcC" + str(cor[:3])); filho(v, p); p.location = (1.0, 0, 0.22); p.scale = (1.4, 1.0, 1.0)
    f_ = caixa(_id("bcF"), (0, 0, 0), (2.05, 0.82, 0.1), AZUL, unico="bcF"); filho(v, f_); f_.location = (0, 0, 0.08)
    cb = caixa(_id("bcB"), (0, 0, 0), (0.7, 0.6, 0.4), (0.78, 0.92, 1.0, 1), unico="bcB"); filho(v, cb); cb.location = (-0.2, 0, 0.62)
    return v

def jetski(nome, loc, s=1.0, cor=AMARELO):
    """Jet ski de desenho genérico, frente para +X."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("jsC"), (0, 0, 0), 0.28, 0.9, cor, unico="jsC" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.25); c.rotation_euler = (0, math.radians(90), 0); c.scale = (0.7, 1.0, 1.0)
    a = caixa(_id("jsA"), (0, 0, 0), (0.6, 0.3, 0.12), ESCURO, unico="jsA"); filho(v, a); a.location = (-0.15, 0, 0.5)
    g = cilindro(_id("jsG"), (0, 0, 0), 0.04, 0.6, ESCURO, seg=6, unico="jsA"); filho(v, g); g.location = (0.35, 0, 0.72); g.rotation_euler = (math.radians(90), 0, 0)
    h = cilindro(_id("jsH"), (0, 0, 0), 0.04, 0.3, ESCURO, seg=6, unico="jsA"); filho(v, h); h.location = (0.3, 0, 0.58)
    return v

def caiaque(nome, loc, s=1.0, cor=LARANJA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("cqC"), (0, 0, 0), 0.2, 1.4, cor, unico="cqC"); filho(v, c); c.location = (0, 0, 0.2); c.rotation_euler = (0, math.radians(90), 0); c.scale = (0.5, 1.0, 1.0)
    rm = cilindro(_id("cqR"), (0, 0, 0), 0.03, 1.6, ESCURO, seg=6, unico="cqR"); filho(v, rm); rm.location = (0, 0, 0.55); rm.rotation_euler = (math.radians(90), math.radians(30), 0)
    return v

def mascara(nome, loc, s=1.0):
    """Máscara de mergulho + snorkel de desenho."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    m = caixa(_id("mkM"), (0, 0, 0), (0.7, 0.15, 0.36), ESCURO, unico="mkM"); filho(v, m); liso(m)
    for dx in (-0.16, 0.16):
        l = caixa(_id("mkL"), (0, 0, 0), (0.28, 0.05, 0.24), CIANO, unico="mkL"); filho(v, l); l.location = (dx, -0.08, 0)
    sn = cilindro(_id("mkS"), (0, 0, 0), 0.05, 0.8, AMARELO, seg=8, unico="mkS"); filho(v, sn); sn.location = (0.42, 0, 0.3)
    BRILHO.append(mat(CIANO, "mkL"))
    return v

def cilindro_mergulho(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = capsula(_id("cmC"), (0, 0, 0), 0.2, 0.7, AMARELO, unico="cmC"); filho(v, c); c.location = (0, 0, 0.55)
    t = cilindro(_id("cmT"), (0, 0, 0), 0.06, 0.15, ESCURO, seg=8, unico="cmT"); filho(v, t); t.location = (0, 0, 1.1)
    return v

def boia(nome, loc, s=1.0, cor=VERMELHO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("boA"), (0, 0, 0), 0.3, 0.1, cor, seg=20, unico="boA" + str(cor[:3])); filho(v, a)
    return v

def bola_praia(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k, c in enumerate((VERMELHO, BRANCO, AZUL, AMARELO)):
        e = esfera(_id("bpE"), (0, 0, 0), 0.28, c, sub=2, unico="bp" + str(k)); filho(v, e); e.scale = (1.0 - 0.02 * k,) * 3
        e.rotation_euler = (0, 0, math.radians(45 * k)); liso(e)
    return v

def coral(nome, loc, s=1.0, cor=ROSA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k, (dx, h, ang) in enumerate(((0, 0.9, 0), (-0.22, 0.6, 25), (0.24, 0.7, -25))):
        r = cilindro(_id("crR"), (0, 0, 0), 0.08, h, cor, seg=8, unico="cr" + str(cor[:3])); filho(v, r); r.location = (dx, 0, h / 2); r.rotation_euler = (0, math.radians(ang), 0)
        e = esfera(_id("crE"), (0, 0, 0), 0.12, cor, sub=2, unico="cr" + str(cor[:3])); filho(v, e); e.location = (dx + math.sin(math.radians(ang)) * h / 2, 0, h); liso(e)
    return v

def peixe(nome, loc, s=1.0, cor=LARANJA):
    """Peixe de desenho, nariz para +X."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("pxB"), (0, 0, 0), 0.22, cor, sub=2, unico="pe" + str(cor[:3])); filho(v, b); b.scale = (1.5, 0.6, 1.0); liso(b)
    c = cilindro(_id("pxC"), (0, 0, 0), 0.18, 0.05, cor, seg=3, unico="pe" + str(cor[:3])); filho(v, c); c.location = (-0.38, 0, 0); c.rotation_euler = (math.radians(90), 0, 0)
    o = esfera(_id("pxO"), (0, 0, 0), 0.04, ESCURO, sub=1, unico="pxO"); filho(v, o); o.location = (0.2, -0.12, 0.06)
    return v

def prancha(nome, loc, s=1.0, cor=CIANO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    p = capsula(_id("prP"), (0, 0, 0), 0.3, 1.4, cor, unico="prP"); filho(v, p); p.location = (0, 0, 1.0); p.scale = (1.0, 0.18, 1.0); liso(p)
    l = caixa(_id("prL"), (0, 0, 0), (0.06, 0.08, 1.6), BRANCO, unico="prL"); filho(v, l); l.location = (0, -0.06, 1.0)
    return v

def regua(nome, loc, alt=2.2):
    """Régua de nível de água (marcas a cada 0,3 m)."""
    v = vazio(nome, loc)
    c = caixa(_id("rgC"), (0, 0, 0), (0.35, 0.08, alt), BRANCO, unico="rgC"); filho(v, c); c.location = (0, 0, alt / 2)
    for k in range(int(alt / 0.3)):
        m = caixa(_id("rgM"), (0, 0, 0), (0.18 if k % 2 else 0.3, 0.06, 0.05), VERMELHO, unico="rgM"); filho(v, m); m.location = (-0.05, -0.05, 0.2 + k * 0.3)
    return v

def raio_luz(nome, p0, p1, cor=AMARELO, r=0.05):
    """Feixe reto de p0 a p1 (cilindro fino brilhante)."""
    p0 = Vector(p0); p1 = Vector(p1); d = p1 - p0
    c = cilindro(nome, tuple((p0 + p1) / 2), r, d.length, cor, seg=8, unico="raio" + str(cor[:3]))
    c.rotation_mode = "QUATERNION"; c.rotation_quaternion = d.to_track_quat("Z", "Y")
    BRILHO.append(mat(cor, "raio" + str(cor[:3])))
    return c

def vai_e_volta(ob, t0, t1, d=(0.3, 0, 0), periodo=1.2):
    p0 = tuple(ob.location); t = t0; j = 0
    while t < t1:
        key(ob, "location", t, tuple(p0[i] + (d[i] if j % 2 else 0) for i in range(3))); t += periodo / 2; j += 1

# ---------------------------------------------------------------- modelos novos desta cena (dinheiro; genéricos, sem marca, SEM armas)
MARROM = (0.55, 0.33, 0.18, 1); NOTA = (0.45, 0.80, 0.42, 1)
def carteira(nome, loc, s=1.0):
    """Carteira de desenho com uma nota saindo."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("ctC"), (0, 0, 0), (0.9, 0.16, 0.62), MARROM, unico="ctC"); filho(v, c); liso(c)
    a = caixa(_id("ctA"), (0, 0, 0), (0.92, 0.05, 0.24), (0.42, 0.24, 0.12, 1), unico="ctA"); filho(v, a); a.location = (0, -0.1, 0.08)
    n = caixa(_id("ctN"), (0, 0, 0), (0.7, 0.04, 0.3), NOTA, unico="ctN"); filho(v, n); n.location = (0.05, 0.02, 0.38)
    return v

def caixa_eletronico(nome, loc, s=1.0):
    """Caixa eletrônico genérico: corpo, tela azul, teclado e boca de cédula."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("atC"), (0, 0, 0), (1.0, 0.6, 1.9), CINZA_B, unico="atC"); filho(v, c); c.location = (0, 0, 0.95); liso(c)
    t = caixa(_id("atT"), (0, 0, 0), (0.7, 0.05, 0.45), (0.25, 0.65, 1.0, 1), unico="atT"); filho(v, t); t.location = (0, -0.31, 1.45)
    for i in range(3):
        for j in range(3):
            k = caixa(_id("atK"), (0, 0, 0), (0.12, 0.05, 0.09), BRANCO, unico="atK"); filho(v, k); k.location = (-0.16 + i * 0.16, -0.31, 1.05 - j * 0.13)
    b = caixa(_id("atB"), (0, 0, 0), (0.5, 0.05, 0.06), ESCURO, unico="atB"); filho(v, b); b.location = (0, -0.31, 0.6)
    BRILHO.append(mat((0.25, 0.65, 1.0, 1), "atT"))
    return v

def bandeira(nome, loc, s=1.0):
    """Bandeira quadriculada de chegada num mastro."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    m = cilindro(_id("bdM"), (0, 0, 0), 0.04, 2.2, CINZA_E, seg=8, unico="bdM"); filho(v, m); m.location = (0, 0, 1.1)
    for i in range(4):
        for j in range(3):
            q = caixa(_id("bdQ"), (0, 0, 0), (0.2, 0.04, 0.2), ESCURO if (i + j) % 2 else BRANCO, unico="bdQ" + str((i + j) % 2))
            filho(v, q); q.location = (0.12 + i * 0.2, 0, 2.0 - j * 0.2)
    return v

def faixa_chegada(nome, loc, larg=3.0):
    v = vazio(nome, loc)
    for i in range(int(larg / 0.25)):
        for j in range(2):
            q = caixa(_id("fcQ"), (0, 0, 0), (0.25, 0.25, 0.02), ESCURO if (i + j) % 2 else BRANCO, unico="bdQ" + str((i + j) % 2))
            filho(v, q); q.location = (0, -larg / 2 + i * 0.25, j * 0.0 + 0.01); q.location.x = j * 0.25
    return v

def vara(nome, loc, s=1.0):
    """Vara de pescar de desenho com linha e boia."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    h = cilindro(_id("vrH"), (0, 0, 0), 0.035, 2.4, MARROM, seg=8, unico="vrH"); filho(v, h); h.location = (0.55, 0, 1.0); h.rotation_euler = (0, math.radians(35), 0)
    l = cilindro(_id("vrL"), (0, 0, 0), 0.01, 1.4, BRANCO, seg=4, unico="vrL"); filho(v, l); l.location = (1.25, 0, 1.3)
    b = esfera(_id("vrB"), (0, 0, 0), 0.09, VERMELHO, sub=2, unico="vrB"); filho(v, b); b.location = (1.25, 0, 0.6)
    return v

def casinha(nome, loc, cor=AMARELO, s=1.0, teto=VERMELHO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("csC"), (0, 0, 0), (1.0, 0.9, 0.8), cor, unico="csC" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.4); liso(c)
    t = cilindro(_id("csT"), (0, 0, 0), 0.72, 1.0, teto, seg=3, unico="csT" + str(teto[:3])); filho(v, t); t.location = (0, 0, 1.0); t.rotation_euler = (math.radians(90), math.radians(-90), 0); t.scale = (1.0, 0.75, 1.0)
    p = caixa(_id("csP"), (0, 0, 0), (0.26, 0.05, 0.42), MARROM, unico="csP"); filho(v, p); p.location = (0, -0.46, 0.21)
    for dx in (-0.3, 0.3):
        j = caixa(_id("csJ"), (0, 0, 0), (0.2, 0.05, 0.2), (0.78, 0.92, 1.0, 1), unico="csJ"); filho(v, j); j.location = (dx, -0.46, 0.5)
    return v

def garagem(nome, loc, cor=CINZA_B, s=1.0):
    """Garagem de desenho: bloco + portão listrado."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("gaC"), (0, 0, 0), (1.0, 0.9, 0.8), cor, unico="gaC" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.4); liso(c)
    t = caixa(_id("gaT"), (0, 0, 0), (1.1, 1.0, 0.1), CINZA_E, unico="gaT"); filho(v, t); t.location = (0, 0, 0.85)
    for k in range(4):
        r = caixa(_id("gaR"), (0, 0, 0), (0.7, 0.05, 0.1), (0.92, 0.92, 0.95, 1) if k % 2 else (0.75, 0.77, 0.82, 1), unico="gaR" + str(k % 2))
        filho(v, r); r.location = (0, -0.46, 0.12 + k * 0.12)
    return v

def arara(nome, loc, s=1.0):
    """Arara de roupas com 3 camisetas coloridas."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx in (-0.8, 0.8):
        p = cilindro(_id("arP"), (0, 0, 0), 0.04, 1.6, PRATA, seg=8, unico="arP"); filho(v, p); p.location = (dx, 0, 0.8)
    b = cilindro(_id("arB"), (0, 0, 0), 0.04, 1.7, PRATA, seg=8, unico="arP"); filho(v, b); b.location = (0, 0, 1.6); b.rotation_euler = (0, math.radians(90), 0)
    for k, c in enumerate((ROSA, CIANO, LARANJA)):
        cam_ = caixa(_id("arC"), (0, 0, 0), (0.42, 0.06, 0.55), c, unico="arC" + str(k)); filho(v, cam_); cam_.location = (-0.5 + k * 0.5, -0.02, 1.25); liso(cam_)
        m = caixa(_id("arM"), (0, 0, 0), (0.62, 0.06, 0.16), c, unico="arC" + str(k)); filho(v, m); m.location = (-0.5 + k * 0.5, -0.02, 1.45)
    return v

def painel_bolsa(nome, loc, s=1.0):
    """Painel escuro de 'bolsa' com 4 barras (devolve raiz e barras para animar)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    pl = caixa(_id("pbP"), (0, 0, 0), (1.6, 0.1, 1.2), TELA, unico="pbP"); filho(v, pl); pl.location = (0, 0, 0.6)
    bs = []
    for k, h in enumerate((0.4, 0.6, 0.8, 0.95)):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.translate(bm, vec=Vector((0, 0, 0.5)), verts=bm.verts)
        bmesh.ops.scale(bm, vec=Vector((0.22, 0.06, h)), verts=bm.verts)
        me = bpy.data.meshes.new(_id("pbB")); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(_id("pbB"), me); bpy.context.collection.objects.link(ob)
        ob.data.materials.append(mat(VERDE, "pbB")); filho(v, ob); ob.location = (-0.5 + k * 0.33, -0.08, 0.1)
        bs.append(ob)
    BRILHO.append(mat(VERDE, "pbB"))
    return v, bs

def girar_moeda(ob, t0, t1, periodo=0.8):
    t = t0; k = 0
    while t < t1:
        key(ob, "rotation_euler", t, (math.radians(90), 0, math.radians(180 * k)), interp="LINEAR"); t += periodo / 2; k += 1

def queda(ob, t, z0, z1, dur=0.35):
    x, y, _ = ob.location
    key(ob, "location", t, (x, y, z0)); key(ob, "location", t + dur, (x, y, z1))

PED = (0.96, 0.92, 0.85, 1)

# ---------------------------------------------------------------- modelos novos desta cena (mapa; genéricos, sem marca, SEM armas)
GRAMA = (0.42, 0.75, 0.38, 1); MAR_M = (0.30, 0.62, 0.92, 1); ASFALTO = (0.22, 0.23, 0.27, 1)
def mapa_placa(nome, loc, larg=1.4, alt=1.0, s=1.0):
    """Mapa de desenho em pé: moldura, mar azul, terra verde e 3 manchas de cidade."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("mpB"), (0, 0, 0), (larg + 0.12, 0.08, alt + 0.12), ESCURO, unico="mpB"); filho(v, b)
    m = caixa(_id("mpM"), (0, 0, 0), (larg, 0.1, alt), MAR_M, unico="mpM"); filho(v, m); m.location = (0, -0.02, 0)
    t = caixa(_id("mpT"), (0, 0, 0), (larg * 0.62, 0.11, alt * 0.8), GRAMA, unico="mpT"); filho(v, t); t.location = (-larg * 0.08, -0.03, 0); liso(t)
    for dx, dz, c in ((-0.18, 0.15, CINZA_B), (0.05, -0.2, ROSA), (-0.25, -0.22, AMARELO)):
        k = caixa(_id("mpK"), (0, 0, 0), (larg * 0.14, 0.12, alt * 0.14), c, unico="mpK" + str(c[:3])); filho(v, k); k.location = (dx * larg, -0.04, dz * alt)
    return v

def fabrica(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("fbC"), (0, 0, 0), (1.1, 0.8, 0.7), (0.70, 0.55, 0.45, 1), unico="fbC"); filho(v, c); c.location = (0, 0, 0.35); liso(c)
    for dx in (-0.3, 0.1):
        ch = cilindro(_id("fbCh"), (0, 0, 0), 0.1, 0.9, CINZA_E, seg=12, unico="fbCh"); filho(v, ch); ch.location = (dx, 0.1, 1.1)
        fm = esfera(_id("fbF"), (0, 0, 0), 0.16, (0.92, 0.92, 0.95, 1), sub=2, unico="fbF"); filho(v, fm); fm.location = (dx + 0.05, 0.1, 1.7); liso(fm)
    return v

def montanha(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    m = cilindro(_id("mtM"), (0, 0, 0), 0.7, 1.3, (0.35, 0.60, 0.35, 1), seg=6, r2=0.0, unico="mtM"); filho(v, m); m.location = (0, 0, 0.65)
    n = cilindro(_id("mtN"), (0, 0, 0), 0.24, 0.42, BRANCO, seg=6, r2=0.0, unico="mtN"); filho(v, n); n.location = (0, 0, 1.12)
    return v

def ilha(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = cilindro(_id("ilA"), (0, 0, 0), 0.55, 0.12, AGUA, seg=24, unico="ilA"); filho(v, a); a.location = (0, 0, 0.06)
    r = esfera(_id("ilR"), (0, 0, 0), 0.38, AREIA, sub=2, unico="ilR"); filho(v, r); r.scale = (1, 1, 0.35); r.location = (0, 0, 0.12); liso(r)
    t = cilindro(_id("ilT"), (0, 0, 0), 0.04, 0.7, MARROM, seg=6, unico="ilT"); filho(v, t); t.location = (0.05, 0, 0.5)
    for ang in (0, 90, 180, 270):
        f_ = caixa(_id("ilF"), (0, 0, 0), (0.42, 0.12, 0.05), (0.22, 0.62, 0.30, 1), unico="ilF"); filho(v, f_)
        f_.location = (0.05 + 0.18 * math.cos(math.radians(ang)), 0.18 * math.sin(math.radians(ang)), 0.86); f_.rotation_euler = (0, math.radians(-20), math.radians(ang))
    return v

def sofa(nome, loc, cor=ROXO, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("sfB"), (0, 0, 0), (0.8, 0.35, 0.22), cor, unico="sf" + str(cor[:3])); filho(v, b); b.location = (0, 0, 0.11); liso(b)
    e = caixa(_id("sfE"), (0, 0, 0), (0.8, 0.12, 0.3), cor, unico="sf" + str(cor[:3])); filho(v, e); e.location = (0, 0.14, 0.3); liso(e)
    return v

PED = (0.96, 0.92, 0.85, 1)

# =====================================================================
# ZONA A (x = 0) — gancho: mapa "GTA 5" pequeno x mapa "GTA 6" com o dobro ("SÓ 2x"); lupa e "?"; 4 cartões;
# "?" (nem a Rockstar conhece tudo). CTA (bloco 6): "CRESCEU PARA DENTRO" + CIDADE x MATO
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.70, 0.85, 0.95, 1), (0.58, 0.74, 0.88, 1), (0.25, 0.35, 0.55, 1))
tdo = T(0, "dois"); tma = T(0, "maior"); tqu = T(0, "quatro"); tro = T(0, "Rockstar")
m5 = mapa_placa("mapa5", (X + 0.45, 1.5, 1.15), 1.0, 0.7); visivel(m5, 0.0, t1 + 0.3); pop(m5, 0.05, 1.0)
m6 = mapa_placa("mapa6", (X + 2.15, 1.5, 1.35), 1.4, 1.0); visivel(m6, 0.0, t1 + 0.3); pop(m6, 0.15, 1.0)
l5 = texto3d("lGTA5", "GTA 5", (X + 0.45, 1.2, 0.55), 0.22, BRANCO, 0.06); visivel(l5, 0.0, t1 + 0.3); pop(l5, 0.1, 1.0)
l6 = texto3d("lGTA6", "GTA 6", (X + 2.15, 1.2, 0.6), 0.26, AMARELO, 0.06); visivel(l6, 0.0, t1 + 0.3); pop(l6, 0.2, 1.0)
l2x = texto3d("lSo2x", "SÓ 2x", (X + 1.4, 1.2, 3.3), 0.42, AMARELO, 0.12); visivel(l2x, 0.0, tma - 0.1); pop(l2x, 0.08, 1.0)
luA = lupa("lupaA", (X + 2.0, 1.0, 1.45), 1.3); visivel(luA, tma - 0.35, tqu - 0.2); pop(luA, tma - 0.35, 1.3); vai_e_volta(luA, tma - 0.1, tqu - 0.2, (0.4, 0, 0.15), 1.0)
iqA = interroga("iqA", (X + 1.4, 1.2, 3.2), 0.4, AMARELO); visivel(iqA, tma - 0.1, tqu - 0.2); pop(iqA, tma - 0.1, 1.0)
l4A = texto3d("l4Truques", "4 TRUQUES", (X + 1.4, 1.2, 3.3), 0.36, VERDE, 0.1); visivel(l4A, tqu - 0.25, tro - 0.2); pop(l4A, tqu - 0.25, 1.0)
for k in range(4):
    caA = cartao(_id("cartaoA"), (X + 0.45 + k * 0.65, 1.2, 2.5), CORES_P[k], 1.1); visivel(caA, tqu - 0.2 + 0.08 * k, t1 + 0.3); pop(caA, tqu - 0.2 + 0.08 * k, 1.1)
iqB = interroga("iqRock", (X + 1.4, 1.2, 3.2), 0.45, VERMELHO); visivel(iqB, tro - 0.2, t1 + 0.3); pop(iqB, tro - 0.2, 1.0)
# CTA (bloco 6)
t6 = S[6][0]; tcr = T(6, "cresceu"); tde = T(6, "dentro"); tvc = T(6, "você"); tci = T(6, "cidade"); tmt = T(6, "mato")
lpd = texto3d("lParaDentro", "CRESCEU PARA DENTRO", (X + 1.4, 1.2, 3.3), 0.22, VERDE, 0.08); visivel(lpd, t6 - 0.3, tvc - 0.1); pop(lpd, tde - 0.2, 1.0)
pdC = predio("predioCTA", (X + 1.4, 1.6, 0.0), (1.3, 0.8, 2.4), ROSA); visivel(pdC, t6 - 0.3, tvc - 0.1); pop(pdC, t6, 1.0)
for k in range(3):
    sC = sofa(_id("sofaCTA"), (X + 1.1 + k * 0.3, 1.0, 0.4 + k * 0.7), [ROXO, CIANO, LARANJA][k], 0.5); visivel(sC, tde - 0.2, tvc - 0.1); pop(sC, tde - 0.2 + 0.08 * k, 0.5)
peC1 = caixa("pedC1", (X + 0.45, 1.5, 0.3), (1.5, 1.0, 0.6), PED); liso(peC1); visivel(peC1, tvc - 0.1)
peC2 = caixa("pedC2", (X + 2.35, 1.5, 0.3), (1.5, 1.0, 0.6), PED); liso(peC2); visivel(peC2, tvc - 0.1)
for k in range(3):
    pk = predio(_id("predioCid"), (X + 0.05 + k * 0.4, 1.6, 0.6), (0.35, 0.35, 0.8 + 0.35 * k), [AZUL, ROSA, LARANJA][k]); visivel(pk, tvc - 0.1); pop(pk, tci - 0.2 + 0.06 * k, 1.0)
mgC = mangue("mangueC", (X + 2.15, 1.6, 0.6), 0.7); visivel(mgC, tvc - 0.1); pop(mgC, tmt - 0.2, 0.7)
abC = arbusto("arbustoC", (X + 2.7, 1.5, 0.6), 0.7); visivel(abC, tvc - 0.1); pop(abC, tmt - 0.1, 0.7)
lcC = texto3d("lCidade", "CIDADE", (X + 0.45, 1.2, 2.6), 0.26, AMARELO, 0.08); visivel(lcC, tvc - 0.1); pop(lcC, tci - 0.25, 1.0)
lmC = texto3d("lMato", "MATO", (X + 2.35, 1.2, 2.6), 0.28, VERDE, 0.08); visivel(lmC, tvc - 0.1); pop(lmC, tmt - 0.25, 1.0)
iqC = interroga("iqCTA", (X + 1.4, 1.3, 3.35), 0.35, AMARELO); visivel(iqC, tvc - 0.1); pop(iqC, tvc, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t6 - 0.3, FIM)
acenar(px, 0.05, 1.0); apontar(px, tdo - 0.2, 0.9, "D", 40); espanto(px, tma - 0.2, 1.0); apontar(px, tqu - 0.2, 0.9, "D", 60); pensar(px, tro - 0.1, 1.0)
apontar(px, tcr - 0.2, 0.9, "D", 50); comemorar(px, tde - 0.1, 1.0); apontar(px, tci - 0.2, 1.0, "D", 30); apontar(px, tmt - 0.2, 1.0, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tma, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t6, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t6 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — truque 1: a cidade. Chão de mapa; prédios brotam no centro ("2x") e depois em volta ("11x") (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, GRAMA, (0.36, 0.66, 0.32, 1), (0.28, 0.32, 0.55, 1))
tvi = T(1, "Vice"); tdb = T(1, "dobro"); tfo = T(1, "fora"); ton = T(1, "onze")
lB = texto3d("lCidade", "A CIDADE", (X + 1.4, 1.2, 3.35), 0.32, AMARELO, 0.08); visivel(lB, t0 - 0.3, tdb - 0.15); pop(lB, t0 + 0.1, 1.0)
plB = caixa("pracaB", (X + 1.4, 1.9, 0.02), (2.0, 1.4, 0.04), CINZA_B); visivel(plB, t0 - 0.3)
random.seed(1812)
for k in range(6):
    dx = (k % 3) * 0.6 - 0.6 + X + 1.4; dy = 1.6 + (k // 3) * 0.6; h = random.uniform(1.4, 2.6)
    p = predio(_id("predioB"), (dx, dy, 0.0), (0.45, 0.4, h), [ROSA, AZUL, LARANJA, CIANO, ROXO, AMARELO][k])
    visivel(p, tvi - 0.25 + 0.06 * k); pop(p, tvi - 0.25 + 0.06 * k, 1.0)
l2B = texto3d("l2xB", "2x", (X + 1.4, 1.2, 3.35), 0.5, AMARELO, 0.12); visivel(l2B, tdb - 0.15, tfo - 0.2); pop(l2B, tdb - 0.15, 1.0)
for k in range(10):
    lado = -1 if k % 2 == 0 else 1
    dx = X + 1.4 + lado * (1.35 + (k // 2) * 0.28); dy = 1.3 + (k % 3) * 0.5
    c = casinha(_id("casaB"), (dx, dy, 0.0), [AMARELO, BRANCO, CIANO, ROSA][k % 4], 0.45, [VERMELHO, AZUL][k % 2])
    visivel(c, tfo + 0.1 + 0.07 * k); pop(c, tfo + 0.1 + 0.07 * k, 0.45)
l11 = texto3d("l11xB", "11x", (X + 1.4, 1.2, 3.35), 0.5, VERDE, 0.12); visivel(l11, ton - 0.15, t1 + 0.3); pop(l11, ton - 0.15, 1.0)
lfB = texto3d("lForaB", "FORA DA CIDADE", (X + 1.4, 1.2, 2.85), 0.2, BRANCO, 0.05); visivel(lfB, tfo - 0.1, t1 + 0.3); pop(lfB, tfo - 0.1, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, t0 + 0.2, 1.0); apontar(pxB, tvi - 0.2, 0.9, "D", 50); espanto(pxB, tdb - 0.1, 0.9); apontar(pxB, tfo - 0.2, 0.9, "D", 20); comemorar(pxB, ton - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tfo, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — truque 2: as ruas. Rua larga que estreita; prédios novos surgem dos lados; carrinho na rua (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.80, 0.80, 0.78, 1), (0.70, 0.70, 0.68, 1), (0.30, 0.42, 0.55, 1))
tru = T(2, "ruas"); tes = T(2, "estreitas"); tRu = T(2, "Rua"); tpr = T(2, "prédio")
lC = texto3d("lRuas", "AS RUAS", (X + 1.4, 1.2, 3.35), 0.34, AMARELO, 0.1); visivel(lC, t0 - 0.3, tes - 0.2); pop(lC, t0 + 0.1, 1.0)
rua = caixa("ruaC", (X + 1.4, 2.0, 0.02), (2.2, 3.4, 0.04), ASFALTO); visivel(rua, t0 - 0.3)
key(rua, "scale", tes - 0.2, (1, 1, 1)); key(rua, "scale", tes + 0.5, (0.45, 1, 1))
fx_ = []
for k in range(5):
    fx = caixa(_id("faixaC"), (X + 1.4, 0.7 + k * 0.7, 0.05), (0.08, 0.35, 0.02), BRANCO, unico="faixa"); fx_.append(fx); visivel(fx, t0 - 0.3)
crC = carrinho("carroC", (X + 1.4, 1.3, 0.05), AZUL, 0.42); girarZ(crC, 90); visivel(crC, t0 - 0.3); pop(crC, tru - 0.1, 0.42)
for k, lado in enumerate((-1, 1)):
    pv = predio(_id("predioVelho"), (X + 1.4 + lado * 1.75, 2.0, 0.0), (0.6, 0.6, 2.0), [ROSA, AZUL][k]); visivel(pv, t0 - 0.3)
    key(pv, "location", tes - 0.2, (X + 1.4 + lado * 1.75, 2.0, 0.0)); key(pv, "location", tes + 0.5, (X + 1.4 + lado * 0.95, 2.0, 0.0))
for k, (ox, oy, h) in enumerate(((-0.95, 3.0, 2.6), (0.95, 3.0, 2.8), (1.6, 2.3, 1.8), (-1.6, 2.7, 2.2), (2.2, 1.6, 1.4), (0.95, 1.1, 1.0))):
    pn = predio(_id("predioNovo"), (X + 1.4 + ox, oy, 0.0), (0.5, 0.4, h), [LARANJA, CIANO, ROXO, VERDE, AMARELO, ROSA][k])
    visivel(pn, tpr - 0.2 + 0.07 * k); pop(pn, tpr - 0.2 + 0.07 * k, 1.0)
lnC = texto3d("lEstreitas", "MAIS ESTREITAS", (X + 1.4, 1.2, 3.35), 0.26, VERMELHO, 0.08); visivel(lnC, tes - 0.2, tpr - 0.2); pop(lnC, tes - 0.2, 1.0)
lpC = texto3d("lMaisPredio", "+ PRÉDIOS", (X + 1.4, 1.2, 3.35), 0.32, VERDE, 0.1); visivel(lpC, tpr - 0.2, t1 + 0.3); pop(lpC, tpr - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
apontar(pxC, tru - 0.2, 0.9, "D", 30); espanto(pxC, tes - 0.1, 1.0); apontar(pxC, tRu - 0.2, 0.9, "D", 20); comemorar(pxC, tpr - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.4); plano(tes, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — truque 3: para dentro e para cima. Prédio "casa de boneca": a fachada cai e mostra salas;
# seta ao telhado; beco estreito (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.95, 0.88, 0.70, 1), (0.85, 0.76, 0.58, 1), (0.45, 0.30, 0.50, 1))
tden = T(3, "dentro"); tci = T(3, "cima"); tcen = T(3, "centenas"); tte = T(3, "telhados"); tbe = T(3, "becos"); tla = T(3, "lado")
lD = texto3d("lDentro", "DENTRO E ACIMA", (X + 1.4, 1.2, 3.35), 0.28, AMARELO, 0.08); visivel(lD, t0 - 0.3, tcen - 0.2); pop(lD, t0 + 0.1, 1.0)
BX = X + 1.5
fundo = caixa("predioDFundo", (BX, 1.9, 1.3), (1.6, 0.1, 2.6), (0.95, 0.85, 0.70, 1)); visivel(fundo, t0 - 0.3)
for z in (0.0, 0.85, 1.7, 2.55):
    lj = caixa(_id("lajeD"), (BX, 1.5, z + 0.02), (1.6, 0.8, 0.08), CINZA_B, unico="lajeD"); visivel(lj, t0 - 0.3)
for dx in (-0.8, 0.8):
    pl = caixa(_id("paredeD"), (BX + dx, 1.5, 1.3), (0.08, 0.8, 2.6), (0.85, 0.55, 0.60, 1), unico="paredeD"); visivel(pl, t0 - 0.3)
cores_sala = [(ROXO, 0.1), (CIANO, 0.95), (LARANJA, 1.8)]
for k, (c, z) in enumerate(cores_sala):
    sf = sofa(_id("sofaD"), (BX - 0.3, 1.6, z), c, 0.7); visivel(sf, t0 - 0.3)
    mesa = caixa(_id("mesaD"), (BX + 0.4, 1.5, z + 0.15), (0.35, 0.35, 0.3), MARROM, unico="mesaD"); visivel(mesa, t0 - 0.3)
    qd = caixa(_id("quadroD"), (BX + 0.3, 1.83, z + 0.55), (0.35, 0.03, 0.25), [AMARELO, ROSA, VERDE][k], unico="quadroD" + str(k)); visivel(qd, t0 - 0.3)
fach = vazio("fachadaD", (BX, 1.08, 0.0))
fc = caixa("fachadaDc", (0, 0, 0), (1.7, 0.08, 2.65), ROSA); filho(fach, fc); fc.location = (0, 0, 1.32); liso(fc)
for i in range(3):
    for j in range(3):
        w = caixa(_id("fachJ"), (0, 0, 0), (0.3, 0.04, 0.35), (0.95, 0.90, 0.55, 1), unico="prJ"); filho(fach, w); w.location = (-0.5 + i * 0.5, -0.05, 0.45 + j * 0.85)
visivel(fach, t0 - 0.3)
key(fach, "rotation_euler", tcen - 0.25, (0, 0, 0)); key(fach, "rotation_euler", tcen + 0.35, (math.radians(88), 0, 0))
key(fach, "location", tcen + 0.35, (BX, 1.08, 0.0)); key(fach, "location", tcen + 0.6, (BX, 1.08, -0.2))
lcen = texto3d("lCentenas", "CENTENAS DE INTERIORES", (X + 1.4, 1.2, 3.35), 0.18, VERDE, 0.06); visivel(lcen, tcen - 0.2, tte - 0.2); pop(lcen, tcen - 0.2, 1.0)
sD = seta3d("setaTelhado", 1.0, AMARELO); sD.location = (BX + 1.15, 1.2, 1.2); BRILHO.append(sD.data.materials[0]); visivel(sD, tte - 0.2, tbe - 0.1); pop(sD, tte - 0.2, 0.55)
key(sD, "location", tte, (BX + 1.15, 1.2, 1.2)); key(sD, "location", tte + 0.6, (BX + 1.15, 1.2, 2.2))
ltD = texto3d("lTelhados", "TELHADOS", (X + 1.4, 1.2, 3.35), 0.28, AMARELO, 0.08); visivel(ltD, tte - 0.2, tbe - 0.15); pop(ltD, tte - 0.2, 1.0)
for dx in (-0.25, 0.25):
    bw = parede_tijolo(_id("becoD"), (BX + 1.3 + dx, 1.3, 0.0), 0.3, 1.8); visivel(bw, tbe - 0.2, tla - 0.1); pop(bw, tbe - 0.2, 1.0)
lbD = texto3d("lBecos", "BECOS", (X + 1.4, 1.2, 3.35), 0.3, LARANJA, 0.08); visivel(lbD, tbe - 0.15, tla - 0.15); pop(lbD, tbe - 0.15, 1.0)
lla = texto3d("lLadoDentro", "O LADO DE DENTRO", (X + 1.4, 1.2, 3.35), 0.22, VERDE, 0.06); visivel(lla, tla - 0.15, t1 + 0.3); pop(lla, tla - 0.15, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
apontar(pxD, tci - 0.2, 0.9, "D", 70); espanto(pxD, tcen - 0.1, 1.0); apontar(pxD, tte - 0.2, 0.9, "D", 80); apontar(pxD, tbe - 0.2, 0.9, "D", 10); comemorar(pxD, tla - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.4); plano(tcen, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — truque 4: a variedade. 6 regiões em 2 fileiras que surgem uma a uma: prédio (cidade), ilha (Keys),
# pântano (Grassrivers), casinha (Port Gellhorn), fábrica (Ambrosia), montanha (Monte Kalaga) (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.90, 0.70, 1), (0.90, 0.80, 0.58, 1), (0.30, 0.45, 0.40, 1))
tse = T(4, "seis"); tcid = T(4, "cidade"); tke = T(4, "Keys"); tpa = T(4, "pântano"); tcz = T(4, "cidadezinhas"); tfa = T(4, "fábricas"); tpq = T(4, "parque")
lE = texto3d("lVariedade", "VARIEDADE", (X + 1.4, 1.2, 3.35), 0.32, AMARELO, 0.1); visivel(lE, t0 - 0.3, tse - 0.2); pop(lE, t0 + 0.1, 1.0)
l6E = texto3d("l6Regioes", "6 REGIÕES", (X + 1.4, 1.2, 3.35), 0.34, VERDE, 0.1); visivel(l6E, tse - 0.2, t1 + 0.3); pop(l6E, tse - 0.2, 1.0)
pos = [(X + 0.5, 2.2), (X + 1.4, 2.2), (X + 2.3, 2.2), (X + 0.5, 1.2), (X + 1.4, 1.2), (X + 2.3, 1.2)]
for k, (px_, py_) in enumerate(pos):
    b = cilindro(_id("baseE"), (px_, py_, 0.05), 0.42, 0.1, [CINZA_B, AREIA, (0.40, 0.58, 0.40, 1), AREIA, (0.62, 0.62, 0.66, 1), GRAMA][k], seg=24, unico="baseE" + str(k))
    visivel(b, tse - 0.2 + 0.05 * k)
tempos = [tcid, tke, tpa, tcz, tfa, tpq]
objs = []
o = predio("regCidade", (pos[0][0], pos[0][1], 0.1), (0.4, 0.35, 1.5), AZUL); objs.append((o, 1.0))
o = ilha("regKeys", (pos[1][0], pos[1][1], 0.1), 0.9); objs.append((o, 0.9))
o = vazio("regPantano", (pos[2][0], pos[2][1], 0.1)); ag = caixa(_id("pnA"), (0, 0, 0), (0.7, 0.5, 0.04), AGUA, unico="pnA"); filho(o, ag); ag.location = (0, 0, 0.03)
mg = mangue(_id("pnM"), (0, 0, 0), 0.5); filho(o, mg); objs.append((o, 1.0))
o = casinha("regPort", (pos[3][0], pos[3][1], 0.1), CIANO, 0.7, VERMELHO); objs.append((o, 0.7))
o = fabrica("regAmbrosia", (pos[4][0], pos[4][1], 0.1), 0.7); objs.append((o, 0.7))
o = montanha("regKalaga", (pos[5][0], pos[5][1], 0.1), 0.65); objs.append((o, 0.65))
for k, (ob, esc) in enumerate(objs):
    visivel(ob, tempos[k] - 0.2); pop(ob, tempos[k] - 0.2, esc)
    mk = esfera(_id("pinoE"), (pos[k][0] + 0.3, pos[k][1] - 0.3, 1.6), 0.09, CORES_P[k % 5], sub=2, unico="pinoE" + str(k % 5)); BRILHO.append(mk.data.materials[0])
    visivel(mk, tempos[k] - 0.1); pop(mk, tempos[k] - 0.1, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, t0 + 0.1, 0.9); comemorar(pxE, tse - 0.1, 0.9); apontar(pxE, tke - 0.2, 0.9, "D", 50); apontar(pxE, tcz - 0.2, 0.9, "D", 20); espanto(pxE, tpq - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tse, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — a virada: segundo Rob Nelson, talvez ninguém no time conheça tudo. Mapa grande que some na névoa;
# lupa; "?" grande (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.70, 0.75, 0.90, 1), (0.58, 0.63, 0.80, 1), (0.30, 0.25, 0.45, 1))
tvr = T(5, "virada"); tgr = T(5, "grande"); tni = T(5, "ninguém"); ttu = T(5, "tudo")
lF = texto3d("lVirada", "A VIRADA", (X + 1.4, 1.2, 3.35), 0.36, VERMELHO, 0.1); visivel(lF, t0 - 0.3, tni - 0.2); pop(lF, t0 + 0.1, 1.0)
mF = mapa_placa("mapaF", (X + 1.6, 1.6, 1.4), 2.2, 1.6); visivel(mF, t0 - 0.3); pop(mF, t0 + 0.2, 1.0)
for k in range(7):
    nv = esfera(_id("nevoaF"), (X + 0.7 + (k % 4) * 0.6, 1.35, 0.9 + (k // 4) * 0.8), 0.42, (0.95, 0.96, 0.98, 1), sub=2, unico="nevoaF"); liso(nv)
    visivel(nv, tgr - 0.2 + 0.08 * k); pop(nv, tgr - 0.2 + 0.08 * k, 1.0)
luF = lupa("lupaF", (X + 1.2, 1.0, 1.5), 1.1); visivel(luF, t0 + 0.2, tni - 0.1); pop(luF, t0 + 0.2, 1.1); vai_e_volta(luF, t0 + 0.4, tni - 0.1, (0.8, 0, 0.2), 1.2)
iqF = interroga("iqF", (X + 1.6, 1.1, 1.6), 0.8, VERMELHO); visivel(iqF, tni - 0.15); pop(iqF, tni - 0.15, 1.0)
lnF = texto3d("lNinguem", "NINGUÉM CONHECE TUDO?", (X + 1.4, 1.2, 3.35), 0.2, BRANCO, 0.06); visivel(lnF, tni - 0.2); pop(lnF, tni - 0.2, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
espanto(pxF, tvr - 0.2, 1.0); apontar(pxF, tgr - 0.2, 0.9, "D", 40); pensar(pxF, tni - 0.1, 1.4)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tgr, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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




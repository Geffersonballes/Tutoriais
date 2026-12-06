"""Série 2 — 'Qual é o carro mais rápido do GTA 6, e por quê?' (lote 06/12, grade nº 1; post 07/12 13:00; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, marca, personagem ou arte da Rockstar; SEM armas, tiro ou sangue):
superesportivo de brinquedo na pista + velocímetro "?" com X (o jogo não mostra km/h) + barra NOTA 0 A 10 · barra que
enche até 8,7 (Thrax de série) · reboque no estacionamento do autódromo, carro piscando (nem sempre está lá) · duas
barras 8,7 x 8,9 (Emerus especiais) · capô abre, engrenagens entram, barra a 9,2, troféu (preparação) · garagem da
mansão, celular escaneia 10 marcas de spray, portão sobe · documento $70 MIL + resumo 8,7 x 9,2 · CTA THRAX x OUTRO.
Base: cena_gta6_despistar_policia.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_carro_rapido.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(212)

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


# ---------------------------------------------------------------- modelos novos desta cena (genéricos, sem marca, sem logotipo, sem armas)
def superesportivo(nome, loc, cor, s=1.0):
    """Superesportivo genérico de brinquedo (baixo, com aerofólio; sem marca nem texto). Frente = +X local.
    Devolve (raiz, capô) — o capô gira para abrir."""
    r = vazio(nome, loc); r.scale = (s,) * 3
    c = caixa(_id("seC"), (0, 0, 0), (2.6, 1.15, 0.42), cor, unico="seC" + str(cor[:3])); filho(r, c); c.location = (0, 0, 0.45); liso(c)
    cb = caixa(_id("seB"), (0, 0, 0), (1.0, 0.95, 0.34), (0.55, 0.80, 1.0, 1), unico="seB"); filho(r, cb); cb.location = (-0.25, 0, 0.82); liso(cb)
    for x in (-0.85, 0.85):
        rd = cilindro(_id("roda"), (0, 0, 0), 0.27, 1.22, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(r, rd); rd.location = (x, 0, 0.27)
    ae = caixa(_id("seA"), (0, 0, 0), (0.35, 1.15, 0.06), ESCURO, unico="seA"); filho(r, ae); ae.location = (-1.2, 0, 0.98)
    for dy in (-0.4, 0.4):
        p = caixa(_id("seP"), (0, 0, 0), (0.06, 0.06, 0.3), ESCURO, unico="seA"); filho(r, p); p.location = (-1.2, dy, 0.8)
    fr = caixa(_id("farol"), (0, 0, 0), (0.06, 0.8, 0.1), (1.0, 0.95, 0.6, 1), unico="farol"); filho(r, fr); fr.location = (1.31, 0, 0.52)
    piv = vazio(_id("seCapoPiv")); filho(r, piv); piv.location = (0.35, 0, 0.67)
    capo = caixa(_id("seCapo"), (0, 0, 0), (0.95, 1.1, 0.05), tuple(min(1, k * 0.9) for k in cor[:3]) + (1,), unico="seCapo" + str(cor[:3])); filho(piv, capo); capo.location = (0.48, 0, 0)
    return r, piv

def engrenagem(nome, loc, s=1.0, cor=PRATA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("enD"), (0, 0, 0), 0.32, 0.12, cor, seg=20, unico="enD" + str(cor[0])); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0)
    for k in range(8):
        a = k * math.pi / 4
        t = caixa(_id("enT"), (0, 0, 0), (0.12, 0.12, 0.14), cor, unico="enD" + str(cor[0])); filho(v, t); t.location = (0.38 * math.cos(a), 0, 0.38 * math.sin(a)); t.rotation_euler = (0, -a, 0)
    m = cilindro(_id("enM"), (0, 0, 0), 0.1, 0.14, ESCURO, seg=12, unico="enM"); filho(v, m); m.rotation_euler = (math.radians(90), 0, 0)
    return v

def trofeu(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("trB"), (0, 0, 0), (0.5, 0.35, 0.18), ESCURO, unico="trB"); filho(v, b); b.location = (0, 0, 0.09)
    h = cilindro(_id("trH"), (0, 0, 0), 0.06, 0.3, OURO, seg=10, unico="trO"); filho(v, h); h.location = (0, 0, 0.33)
    c = cilindro(_id("trC"), (0, 0, 0), 0.32, 0.45, OURO, seg=20, r2=0.18, unico="trO"); filho(v, c); c.location = (0, 0, 0.7); c.rotation_euler = (math.radians(180), 0, 0)
    for dx in (-0.36, 0.36):
        a = anel(_id("trA"), (0, 0, 0), 0.12, 0.03, OURO, seg=16, unico="trO"); filho(v, a); a.location = (dx, 0, 0.75); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(OURO, "trO"))
    return v

def reboque(nome, loc, s=1.0):
    """Caminhão-reboque genérico (cabine + plataforma), sem marca."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    cab = caixa(_id("rbC"), (0, 0, 0), (0.9, 1.1, 1.0), (0.95, 0.45, 0.20, 1), unico="rbC"); filho(v, cab); cab.location = (1.75, 0, 0.75); liso(cab)
    vid = caixa(_id("rbV"), (0, 0, 0), (0.05, 0.9, 0.35), (0.55, 0.80, 1.0, 1), unico="seB"); filho(v, vid); vid.location = (2.21, 0, 0.95)
    pl = caixa(_id("rbP"), (0, 0, 0), (2.9, 1.2, 0.14), CINZA_B, unico="rbP"); filho(v, pl); pl.location = (-0.3, 0, 0.5)
    for x in (-1.2, 0.0, 1.75):
        rd = cilindro(_id("roda"), (0, 0, 0), 0.25, 1.24, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(v, rd); rd.location = (x, 0, 0.25)
    return v

def placa_nota(nome, x, z, texto, cor):
    return texto3d(nome, texto, (x, 1.15, z), 0.24, cor, 0.07)

def spray(nome, loc, cor, s=1.0):
    """Marca de spray genérica (manchas coloridas na parede), sem letras."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx, dz, r in ((0, 0, 0.16), (0.14, 0.08, 0.09), (-0.12, -0.06, 0.08)):
        d = cilindro(_id("spD"), (0, 0, 0), r, 0.02, cor, seg=14, unico="sp" + str(cor[:3])); filho(v, d); d.location = (dx, 0, dz); d.rotation_euler = (math.radians(90), 0, 0)
    return v

# =====================================================================
# ZONA A (x = 0) — gancho: superesportivo na pista; velocímetro "?" + X; "SEM KM/H"; barra NOTA 0 A 10; "4 PEÇAS". CTA: THRAX x OUTRO
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tqu = T(0, "Qual"); tve = T(0, "velocímetro"); tre = T(0, "responde"); tki = T(0, "quilômetros"); tno = T(0, "nota"); tde = T(0, "dez"); tqt = T(0, "quatro"); tcp = T(0, "campeão")
pista = caixa("pistaA", (X + 1.0, 1.6, 0.03), (4.6, 1.5, 0.06), (0.22, 0.23, 0.27, 1)); visivel(pista, 0.0, t1 + 0.3)
for fx in faixas_pista(X + 1.0, 1.35, 0.07, 0.0, t1 + 0.3, vel=7.0): visivel(fx, 0.0, t1 + 0.3)
spA, _cA = superesportivo("superA", (X + 1.3, 1.75, 0.06), AMARELO, 0.5); visivel(spA, 0.0, t1 + 0.3); pular(spA, 0.0, t1, 0.03, 0.18)
iqA = interroga("iqA", (X + 1.0, 1.3, 3.35), 0.4, AMARELO); visivel(iqA, 0.0, tve - 0.1); pop(iqA, 0.15, 1.0)
rlA, pvA = relogio("veloA", (X + 1.0, 1.4, 2.2), 1.0); visivel(rlA, 0.0, tno - 0.2); pop(rlA, 0.1, 1.0)
key(pvA, "rotation_euler", 0.1, (0, math.radians(-100), 0)); key(pvA, "rotation_euler", 1.4, (0, math.radians(110), 0))
key(pvA, "rotation_euler", 1.8, (0, math.radians(60), 0)); key(pvA, "rotation_euler", 2.2, (0, math.radians(120), 0))
lvA = texto3d("lKmh", "KM/H?", (X + 1.0, 1.3, 3.35), 0.36, LARANJA, 0.08); visivel(lvA, tve - 0.1, tno - 0.2); pop(lvA, tve - 0.1, 1.0)
xA = xis("xA", (X + 1.0, 1.15, 2.2), 1.2); visivel(xA, tre - 0.1, tno - 0.2); pop(xA, tre - 0.1, 1.2)
mdA, bnA, _ = barra("notaA", X + 1.0, 1.45, 1.1, 2.0, 0.55, VERDE); visivel(mdA, tno - 0.2, t1 + 0.3); visivel(bnA, tno - 0.2, t1 + 0.3); pop(mdA, tno - 0.2, 1.0)
encher(bnA, tno, tde + 0.3, 0.02, 1.0)
l0A = texto3d("l0", "0", (X + 1.6, 1.2, 1.2), 0.2, BRANCO, 0.04); visivel(l0A, tno - 0.1, t1 + 0.3)
l10A = texto3d("l10", "10", (X + 1.65, 1.2, 3.0), 0.2, BRANCO, 0.04); visivel(l10A, tde - 0.2, t1 + 0.3); pop(l10A, tde - 0.2, 1.0)
lnA = texto3d("lNota", "NOTA DE 0 A 10", (X + 1.0, 1.3, 3.55), 0.24, VERDE, 0.07); visivel(lnA, tno - 0.15, tqt - 0.1); pop(lnA, tno - 0.15, 1.0)
l4A = texto3d("l4pecas", "4 PEÇAS", (X + 1.0, 1.3, 3.55), 0.4, AMARELO, 0.12); visivel(l4A, tqt - 0.1, t1 + 0.3); pop(l4A, tqt - 0.1, 1.0)
key(spA, "location", tno - 0.3, (X + 1.3, 1.75, 0.06)); key(spA, "location", tno, (X + 2.45, 1.75, 0.06))
# CTA (bloco 7)
t7 = S[7][0]; tvo = T(7, "você"); tth = T(7, "Thrax"); tou = T(7, "outro"); tfa = T(7, "favorito"); tcm1 = T(7, "Comenta"); tcm2 = T(7, "comenta", 1)
peC1 = caixa("pedC1", (X + 0.35, 1.5, 0.45), (1.5, 1.0, 0.9), (0.96, 0.92, 0.85, 1)); liso(peC1); visivel(peC1, t7 - 0.3)
peC2 = caixa("pedC2", (X + 2.05, 1.5, 0.45), (1.5, 1.0, 0.9), (0.96, 0.92, 0.85, 1)); liso(peC2); visivel(peC2, t7 - 0.3)
spC, _ = superesportivo("superCTA", (X + 0.35, 1.5, 0.92), AMARELO, 0.45); visivel(spC, tth - 0.2); pop(spC, tth - 0.2, 0.45)
lcC = texto3d("lThraxC", "THRAX", (X + 0.35, 1.2, 2.9), 0.34, AMARELO, 0.1); visivel(lcC, tth - 0.3); pop(lcC, tth - 0.3, 1.0)
caO = carrinho("carroOutro", (X + 2.05, 1.5, 0.92), ROXO, 0.45); visivel(caO, tou - 0.2); pop(caO, tou - 0.2, 0.45)
loC = texto3d("lOutro", "OUTRO?", (X + 2.05, 1.2, 2.9), 0.34, ROXO, 0.1); visivel(loC, tou - 0.3); pop(loC, tou - 0.3, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
acenar(px, 0.0, 1.0); pensar(px, tve - 0.1, 1.0); espanto(px, tre - 0.1, 1.0); apontar(px, tno - 0.1, 1.1, "D", 40); comemorar(px, tqt - 0.1, 1.0)
apontar(px, tth - 0.2, 1.0, "D", 40); apontar(px, tou - 0.2, 1.0, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tre, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.3)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: o carro de série. Superesportivo amarelo + barra que enche até 8,7; "INSPIRADO EM CARRO REAL" (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.30, 0.45, 0.60, 1))
tpc = T(1, "Peça"); tse = T(1, "série"); tma = T(1, "mais"); tth = T(1, "Thrax"); tno = T(1, "nota"); toi = T(1, "oito"); tsete = T(1, "sete"); tin = T(1, "inspirado"); tbu = T(1, "Bugatti")
tP1 = texto3d("tPeca1", "PEÇA 1: DE SÉRIE", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
spB, _ = superesportivo("superB", (X + 0.85, 1.6, 0.0), AMARELO, 0.55); visivel(spB, t0 - 0.3); pop(spB, tse - 0.2, 0.55)
key(spB, "rotation_euler", tse, (0, 0, 0)); key(spB, "rotation_euler", t1, (0, 0, math.radians(40)))
ltB = texto3d("lThrax", "THRAX", (X + 0.85, 1.2, 2.2), 0.4, AMARELO, 0.12); visivel(ltB, tth - 0.2); pop(ltB, tth - 0.2, 1.0)
mdB, bnB, _ = barra("notaB", X + 2.4, 1.45, 0.3, 2.0, 0.5, VERDE); visivel(mdB, tno - 0.3); visivel(bnB, tno - 0.3); pop(mdB, tno - 0.3, 1.0)
encher(bnB, tno, tsete + 0.3, 0.02, 0.87)
l87 = texto3d("l87B", "8,7", (X + 2.4, 1.15, 2.65), 0.34, VERDE, 0.1); visivel(l87, toi - 0.1); pop(l87, toi - 0.1, 1.0)
liB = texto3d("lInsp", "INSPIRADO EM CARRO REAL", (X + 1.0, 1.2, 3.4), 0.2, BRANCO, 0.05); visivel(liB, tin - 0.15); pop(liB, tin - 0.15, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, tse - 0.2, 1.0, "D", 40); comemorar(pxB, tth - 0.1, 1.0); apontar(pxB, toi - 0.2, 1.1, "D", 60); pensar(pxB, tin, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tno, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: onde achar. Reboque com o carro no estacionamento do autódromo; carro pisca (nem sempre está lá) (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tac = T(2, "achar"); tap = T(2, "aparece"); trb = T(2, "reboque"); tes = T(2, "estacionamento"); tau = T(2, "autódromo"); tns = T(2, "nem"); tla = T(2, "lá")
tP2 = texto3d("tPeca2", "PEÇA 2: ONDE ACHAR", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
for k in range(4):
    vg = caixa(_id("vagaC"), (X + 0.1 + k * 0.8, 1.0, 0.01), (0.08, 0.9, 0.02), BRANCO, unico="faixa"); visivel(vg, t0 - 0.3)
rbC = reboque("reboqueC", (X + 1.1, 1.75, 0.0), 0.62); visivel(rbC, trb - 0.25); pop(rbC, trb - 0.25, 0.62)
spCz, _ = superesportivo("superC", (X + 0.95, 1.75, 0.41), AMARELO, 0.38); visivel(spCz, trb - 0.1, tns); pop(spCz, trb - 0.1, 0.38)
piscar(spCz, tns, t1 + 0.3, 0.5)
lbC = texto3d("lBoone", "AUTÓDROMO", (X + 1.0, 1.2, 3.4), 0.26, CIANO, 0.07); visivel(lbC, tau - 0.15, tns - 0.1); pop(lbC, tau - 0.15, 1.0)
for k in range(3):
    bd = caixa(_id("bandC"), (X + 0.3 + k * 0.9, 2.3, 2.6), (0.6, 0.05, 0.35), [VERMELHO, BRANCO, AZUL][k], unico=f"band{k}"); visivel(bd, tau - 0.15); pop(bd, tau - 0.15 + 0.08 * k, 1.0)
lnC = texto3d("lNem", "NEM SEMPRE ESTÁ LÁ", (X + 1.0, 1.2, 3.4), 0.24, VERMELHO, 0.07); visivel(lnC, tns - 0.1); pop(lnC, tns - 0.1, 1.0)
iqC = interroga("iqC", (X + 2.55, 1.2, 2.1), 0.35, BRANCO); visivel(iqC, tns); pop(iqC, tns, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tpc, 1.0); apontar(pxC, trb - 0.2, 1.1, "D", 40); apontar(pxC, tau - 0.1, 1.0, "D", 60); espanto(pxC, tns - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(trb - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o rival. Duas barras: THRAX 8,7 x EMERUS 8,9; o rival passa (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.20, 0.22, 0.40, 1))
tpc = T(3, "Peça"); tri = T(3, "rival"); tve = T(3, "Versões"); tem = T(3, "Emerus"); tch = T(3, "chegam"); tno = T(3, "nove"); tpa = T(3, "passam"); tco = T(3, "comum")
tP3 = texto3d("tPeca3", "PEÇA 3: O RIVAL", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
md1, b1, _ = barra("notaD1", X + 0.75, 1.45, 0.3, 2.0, 0.5, AMARELO); visivel(md1, t0 - 0.3); visivel(b1, t0 - 0.3); pop(md1, tpc, 1.0)
encher(b1, tpc, tpc + 0.8, 0.02, 0.87)
l1 = texto3d("l87D", "8,7", (X + 0.75, 1.15, 2.65), 0.3, AMARELO, 0.08); visivel(l1, tpc + 0.5); pop(l1, tpc + 0.5, 1.0)
lt1 = texto3d("lThraxD", "THRAX", (X + 0.75, 1.15, 0.12), 0.16, ESCURO, 0.04); visivel(lt1, tpc)
md2, b2, _ = barra("notaD2", X + 1.95, 1.45, 0.3, 2.0, 0.5, CIANO); visivel(md2, tve - 0.2); visivel(b2, tve - 0.2); pop(md2, tve - 0.2, 1.0)
encher(b2, tch, tno + 0.3, 0.02, 0.89)
l2 = texto3d("l89D", "8,9", (X + 1.95, 1.15, 2.7), 0.3, CIANO, 0.08); visivel(l2, tno - 0.2); pop(l2, tno - 0.2, 1.0)
lt2 = texto3d("lEmerusD", "EMERUS", (X + 1.95, 1.15, 0.12), 0.15, ESCURO, 0.04); visivel(lt2, tem - 0.2)
lvD = texto3d("lVersoes", "VERSÕES ESPECIAIS", (X + 1.0, 1.2, 3.4), 0.22, CIANO, 0.06); visivel(lvD, tve - 0.15, tpa - 0.1); pop(lvD, tve - 0.15, 1.0)
lpD = texto3d("lPassa", "PASSA O THRAX COMUM", (X + 1.0, 1.2, 3.4), 0.21, VERMELHO, 0.06); visivel(lpD, tpa - 0.1); pop(lpD, tpa - 0.1, 1.0)
seD = seta3d("setaD", 1.0, VERDE); seD.location = (X + 2.55, 1.3, 2.2); seD.scale = (0.3, 0.3, 0.3); BRILHO.append(seD.data.materials[0]); visivel(seD, tpa - 0.1); pop(seD, tpa - 0.1, 0.3)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); apontar(pxD, tem - 0.1, 1.0, "D", 40); espanto(pxD, tpa - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tve - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: o campeão. Thrax preparado: capô abre, peças entram, barra sobe a 9,2, troféu (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tpc = T(4, "Peça"); tcp = T(4, "campeão"); tth = T(4, "Thrax"); tan = T(4, "Andrew"); tno = T(4, "nove"); tdo = T(4, "dois"); tpq = T(4, "porquê"); tca = T(4, "capô"); tpe = T(4, "peças"); tpr = T(4, "preparação"); tve = T(4, "velocidade"); tac = T(4, "aceleração")
tP4 = texto3d("tPeca4", "PEÇA 4: O CAMPEÃO", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
spE, cpE = superesportivo("superE", (X + 0.8, 1.6, 0.0), (0.15, 0.15, 0.18, 1), 0.6); visivel(spE, t0 - 0.3); pop(spE, tth - 0.2, 0.6)
for k, cor_ in enumerate((AMARELO, VERMELHO)):
    fx_ = caixa(_id("faixaE"), (0, 0, 0), (2.62, 0.14, 0.02), cor_, unico=f"faixaE{k}"); filho(spE, fx_); fx_.location = (0, -0.15 + 0.3 * k, 0.665)
trE = trofeu("trofeuE", (X + 0.8, 1.4, 1.35), 0.9); visivel(trE, tcp - 0.2, tpq - 0.1); pop(trE, tcp - 0.2, 0.9)
mdE, bnE, _ = barra("notaE", X + 2.45, 1.45, 0.3, 2.0, 0.5, VERDE); visivel(mdE, tno - 0.4); visivel(bnE, tno - 0.4); pop(mdE, tno - 0.4, 1.0)
encher(bnE, tno - 0.2, tdo + 0.3, 0.02, 0.92)
l92 = texto3d("l92E", "9,2", (X + 2.45, 1.15, 2.75), 0.4, VERDE, 0.12); visivel(l92, tno - 0.1); pop(l92, tno - 0.1, 1.2)
lnE = texto3d("lNode", "THRAX DO ANDREW NODE", (X + 1.0, 1.2, 3.4), 0.2, BRANCO, 0.05); visivel(lnE, tan - 0.2, tpq - 0.1); pop(lnE, tan - 0.2, 1.0)
key(cpE, "rotation_euler", tca - 0.2, (0, 0, 0)); key(cpE, "rotation_euler", tca + 0.3, (0, math.radians(-70), 0))
for k in range(3):
    eg = engrenagem(_id("engE"), (X + 1.2 + 0.25 * k, 1.35, 2.4), 0.45, [PRATA, OURO, CIANO][k]); visivel(eg, tpe - 0.1 + 0.15 * k); pop(eg, tpe - 0.1 + 0.15 * k, 0.45)
    mover(eg, tpe + 0.15 * k, tpe + 0.6 + 0.15 * k, (X + 1.0 + 0.2 * k, 1.5, 0.75), (X + 1.2 + 0.25 * k, 1.35, 2.4))
    key(eg, "rotation_euler", tpe, (0, 0, 0)); key(eg, "rotation_euler", t1, (0, math.radians(720), 0))
lpE = texto3d("lPrep", "PREPARAÇÃO", (X + 1.0, 1.2, 3.4), 0.3, LARANJA, 0.08); visivel(lpE, tpr - 0.2); pop(lpE, tpr - 0.2, 1.0)
lvE = texto3d("lVelAc", "+ VELOCIDADE  + ACELERAÇÃO", (X + 1.0, 1.2, 2.95), 0.16, VERDE, 0.04); visivel(lvE, tve - 0.2); pop(lvE, tve - 0.2, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
comemorar(pxE, tcp - 0.1, 1.0); apontar(pxE, tno - 0.2, 1.1, "D", 60); pensar(pxE, tpq - 0.1, 1.0); apontar(pxE, tca, 1.0, "D", 30); comemorar(pxE, tac - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tno - 0.4, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — o segredo: garagem da mansão; celular escaneia 10 marcas de spray; o portão sobe (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tmt = T(5, "Mas"); tsg = T(5, "segredo"); tga = T(5, "garagem"); tma = T(5, "mansão"); tst = T(5, "Starfish"); tpa = T(5, "Para"); tab = T(5, "abrir"); tes = T(5, "escaneia"); tdz = T(5, "dez"); tpi = T(5, "pichações"); tvb = T(5, "Vice")
lsF = texto3d("lSegredo", "O SEGREDO", (X + 1.0, 1.3, ZT), 0.28, VERMELHO, 0.08); visivel(lsF, t0 - 0.3); pop(lsF, tsg - 0.15, 1.0)
gaF = vazio("garagemF", (X + 0.8, 1.7, 0.0))
for loc_, dim_, c_ in (((0, 0, 1.55), (2.0, 1.3, 0.16), (0.96, 0.92, 0.85, 1)), ((-0.98, 0, 0.75), (0.12, 1.3, 1.5), (0.96, 0.92, 0.85, 1)), ((0.98, 0, 0.75), (0.12, 1.3, 1.5), (0.96, 0.92, 0.85, 1))):
    g = caixa(_id("gfP"), (0, 0, 0), dim_, c_, unico="gfP"); filho(gaF, g); g.location = loc_
spF, _ = superesportivo("superF", (X + 0.8, 1.9, 0.0), (0.15, 0.15, 0.18, 1), 0.5)
portF = caixa("portaoF", (X + 0.8, 1.05, 0.73), (1.84, 0.06, 1.44), (0.80, 0.82, 0.86, 1)); liso(portF)
for o in (gaF, spF, portF): visivel(o, tga - 0.2); pop(o, tga - 0.2, 1.0 if o is not spF else 0.5)
lmF = texto3d("lMansao", "MANSÃO", (X + 0.8, 1.0, 1.85), 0.2, AMARELO, 0.05); visivel(lmF, tma - 0.2); pop(lmF, tma - 0.2, 1.0)
random.seed(55)
CORES_S = [ROSA, CIANO, VERDE, LARANJA, ROXO]
sprays = []
for k in range(10):
    sx = X + 1.95 + (k % 3) * 0.32 + (0.16 if (k // 3) % 2 else 0); sz = 0.45 + (k // 3) * 0.55
    sp_ = spray(_id("sprF"), (sx, 1.6, sz), CORES_S[k % 5], 0.75); sprays.append(sp_)
    visivel(sp_, tpa - 0.3 + 0.03 * k); pop(sp_, tpa - 0.3 + 0.03 * k, 0.75)
for k, sp_ in enumerate(sprays):
    ck_ = check(_id("ckF"), (sp_.location.x + 0.12, 1.5, sp_.location.z + 0.18), 0.16); visivel(ck_, tes + 0.12 * k); pop(ck_, tes + 0.12 * k, 0.16)
ceF = celular("celF", (X + 2.3, 1.2, 2.55), 0.9); visivel(ceF, tes - 0.2); pop(ceF, tes - 0.2, 0.9)
mover(ceF, tes, tvb, (X + 2.4, 1.2, 1.4), (X + 2.3, 1.2, 2.55))
l10F = texto3d("l10F", "10 PICHAÇÕES", (X + 1.0, 1.2, 3.4), 0.26, CIANO, 0.07); visivel(l10F, tdz - 0.15); pop(l10F, tdz - 0.15, 1.0)
key(portF, "location", tvb, (X + 0.8, 1.05, 0.73)); key(portF, "location", tvb + 0.6, (X + 0.8, 1.05, 1.95))
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
espanto(pxF, tsg - 0.2, 1.0); apontar(pxF, tga - 0.1, 1.0, "D", 30); pensar(pxF, tpa - 0.1, 1.0); apontar(pxF, tes, 1.0, "D", 50); comemorar(pxF, tvb + 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tga - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA G (x = 240) — registro 70 mil; resumo DE SÉRIE 8,7 x PREPARADO 9,2; troféu na preparação (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[6]; X = 240; CX = X + 0.9
sala("G", X, (0.70, 0.85, 0.55, 1), (0.55, 0.70, 0.40, 1), (0.28, 0.40, 0.30, 1))
tre = T(6, "registro"); tse = T(6, "setenta"); tdo = T(6, "dólares"); trs = T(6, "Resumo"); tsr = T(6, "série"); tpp = T(6, "Preparado"); tqg = T(6, "Quem"); tga = T(6, "ganha"); tpr = T(6, "preparação")
ldG = texto3d("lDoc", "REGISTRO", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(ldG, t0 - 0.3, trs - 0.1); pop(ldG, tre - 0.15, 1.0)
doc = caixa("docG", (X + 1.2, 1.4, 1.7), (1.3, 0.05, 1.6), BRANCO); liso(doc)
for k in range(4):
    ln_ = caixa(_id("docL"), (X + 1.2, 1.36, 2.2 - k * 0.3), (0.9, 0.02, 0.06), CINZA, unico="docL"); filho(doc, ln_); ln_.location = (0, -0.04, 0.5 - k * 0.3)
visivel(doc, t0 - 0.3, trs - 0.1); pop(doc, tre - 0.2, 1.0)
l70 = texto3d("l70G", "$70 MIL", (X + 1.2, 1.2, 1.35), 0.32, VERDE, 0.1); visivel(l70, tse - 0.15, trs - 0.1); pop(l70, tse - 0.15, 1.1)
md1, b1, _ = barra("notaG1", X + 0.7, 1.45, 0.3, 2.0, 0.5, AMARELO); visivel(md1, trs - 0.1); visivel(b1, trs - 0.1); pop(md1, trs - 0.1, 1.0)
encher(b1, tsr - 0.1, tsr + 0.7, 0.02, 0.87)
l1 = texto3d("l87G", "8,7", (X + 0.7, 1.15, 2.65), 0.3, AMARELO, 0.08); visivel(l1, tsr); pop(l1, tsr, 1.0)
lt1 = texto3d("lSerieG", "DE SÉRIE", (X + 0.7, 1.15, 0.12), 0.13, ESCURO, 0.03); visivel(lt1, tsr - 0.1)
md2, b2, _ = barra("notaG2", X + 1.9, 1.45, 0.3, 2.0, 0.5, VERDE); visivel(md2, tpp - 0.2); visivel(b2, tpp - 0.2); pop(md2, tpp - 0.2, 1.0)
encher(b2, tpp, tpp + 0.8, 0.02, 0.92)
l2 = texto3d("l92G", "9,2", (X + 1.9, 1.15, 2.75), 0.34, VERDE, 0.1); visivel(l2, tpp + 0.4); pop(l2, tpp + 0.4, 1.0)
lt2 = texto3d("lPrepG", "PREPARADO", (X + 1.9, 1.15, 0.12), 0.13, ESCURO, 0.03); visivel(lt2, tpp - 0.2)
trG = trofeu("trofeuG", (X + 2.65, 1.4, 0.0), 0.9); visivel(trG, tga - 0.1); pop(trG, tga - 0.1, 0.9)
lgG = texto3d("lGanha", "GANHA A PREPARAÇÃO", (X + 1.0, 1.2, 3.4), 0.22, LARANJA, 0.06); visivel(lgG, tqg - 0.1); pop(lgG, tqg - 0.1, 1.0)
lrG = texto3d("lResumo", "RESUMO", (X + 1.0, 1.3, ZT), 0.28, AMARELO, 0.08); visivel(lrG, trs - 0.1); pop(lrG, trs - 0.1, 1.0)
pxG = pixel("pixelG", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxG["raiz"], 16); respirar(pxG, t0 - 0.3, t1 + 0.3)
apontar(pxG, tre - 0.1, 1.0, "D", 40); espanto(pxG, tse - 0.1, 1.0); apontar(pxG, tsr - 0.1, 1.0, "D", 20); apontar(pxG, tpp - 0.1, 1.0, "D", 50); comemorar(pxG, tga - 0.1, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(trs, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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



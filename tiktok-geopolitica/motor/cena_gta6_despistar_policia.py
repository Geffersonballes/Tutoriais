"""Série 2 — 'Como despistar a polícia no GTA 6?' (lote semanal 06/12, vídeo 1; post 07/12 21:30; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, brasão, uniforme real, personagem ou arte da Rockstar; SEM armas, tiro ou sangue):
pista reta com carrinho + viatura genérica, velocímetro no máximo + X ("pisar fundo não adianta"), "5 PEÇAS" ·
olho gigante com cone de visão, carrinho some atrás do prédio/túnel · mapa em pé com a área de busca vermelha e o
carrinho saindo dela · garagem coberta, mato, beco; carro troca de cor só lá dentro; olho + X "NA FRENTE: NÃO" ·
dois pinos (casal) que se separam por setas · cão de desenho farejando pegadas; parado = X, andando = check ·
modo Foco: parede com silhuetas brilhando atrás; termômetro da busca de vermelho a azul · CTA CARRO x A PÉ.
Base: cena_gta6_cheats.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_despistar_policia.py -- <pasta> [preview t1,t2 | range a,b]"""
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

# =====================================================================
# ZONA A (x = 0) — gancho: pista reta, carrinho + viatura genérica; velocímetro no máximo + X; "5 PEÇAS". CTA: CARRO x A PÉ
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tco = T(0, "Como"); tpo = T(0, "polícia"); tps = T(0, "Pisar"); tfu = T(0, "fundo"); tad = T(0, "adianta"); tci = T(0, "cinco"); tor = T(0, "ordem")
pista = caixa("pistaA", (X + 1.0, 1.6, 0.03), (4.6, 1.5, 0.06), (0.22, 0.23, 0.27, 1)); visivel(pista, 0.0, t1 + 0.3)
for fx in faixas_pista(X + 1.0, 1.35, 0.07, 0.0, t1 + 0.3): visivel(fx, 0.0, t1 + 0.3)
caA = carrinho("carroA", (X + 1.9, 1.7, 0.06), AMARELO, 0.5); visivel(caA, 0.0, t1 + 0.3); pular(caA, 0.0, t1, 0.04, 0.22)
vtA = carrinho("viaturaA", (X + 0.25, 1.7, 0.06), BRANCO, 0.5, giroflex=True); visivel(vtA, 0.0, t1 + 0.3); pular(vtA, 0.05, t1, 0.04, 0.26)
mover(vtA, 0.0, tad, (X + 0.55, 1.7, 0.06), (X + 0.25, 1.7, 0.06))
iqA = interroga("iqA", (X + 1.0, 1.3, 3.35), 0.4, AMARELO); visivel(iqA, 0.0, tps - 0.1); pop(iqA, 0.15, 1.0)
lpA = texto3d("lPisar", "PISAR FUNDO?", (X + 1.0, 1.3, 3.35), 0.3, LARANJA, 0.08); visivel(lpA, tps - 0.1, tci - 0.1); pop(lpA, tps - 0.1, 1.0)
rlA, pvA = relogio("veloA", (X + 1.0, 1.4, 2.2), 1.0); visivel(rlA, tps - 0.2, t1 + 0.3); pop(rlA, tps - 0.2, 1.0)
key(pvA, "rotation_euler", tps, (0, math.radians(-100), 0)); key(pvA, "rotation_euler", tfu + 0.4, (0, math.radians(110), 0))
xA = xis("xA", (X + 1.0, 1.15, 2.2), 1.2); visivel(xA, tad - 0.1, tci - 0.1); pop(xA, tad - 0.1, 1.2)
l5A = texto3d("l5pecas", "5 PEÇAS", (X + 1.0, 1.3, 3.35), 0.42, AMARELO, 0.12); visivel(l5A, tci - 0.1, t1 + 0.3); pop(l5A, tci - 0.1, 1.0)
loA = texto3d("lOrdem", "A ORDEM IMPORTA", (X + 1.0, 1.2, 2.2), 0.2, BRANCO, 0.05); visivel(loA, tor - 0.15, t1 + 0.3); pop(loA, tor - 0.15, 1.0)
key(rlA, "location", tor - 0.2, (X + 1.0, 1.4, 2.2)); key(rlA, "location", tor - 0.05, (X + 1.0, 1.4, -2.0))
# CTA (bloco 7)
t7 = S[7][0]; tfg = T(7, "Foge"); tca = T(7, "carro"); tes = T(7, "esconde"); tpe = T(7, "pé"); tcm1 = T(7, "Comenta"); tcm2 = T(7, "comenta", 1)
peC1 = caixa("pedC1", (X + 0.35, 1.5, 0.45), (1.4, 1.0, 0.9), (0.96, 0.92, 0.85, 1)); liso(peC1); visivel(peC1, t7 - 0.3)
peC2 = caixa("pedC2", (X + 2.05, 1.5, 0.45), (1.4, 1.0, 0.9), (0.96, 0.92, 0.85, 1)); liso(peC2); visivel(peC2, t7 - 0.3)
caC = carrinho("carroCTA", (X + 0.35, 1.5, 0.92), AMARELO, 0.5); visivel(caC, tfg - 0.2); pop(caC, tfg - 0.2, 0.5)
lcC = texto3d("lCarro", "CARRO", (X + 0.35, 1.2, 2.9), 0.34, AMARELO, 0.1); visivel(lcC, tca - 0.3); pop(lcC, tca - 0.3, 1.0)
teC = tenis("tenisCTA", (X + 2.05, 1.5, 1.15), 0.9, LARANJA); visivel(teC, tes - 0.2); pop(teC, tes - 0.2, 0.9)
lpC = texto3d("lAPe", "A PÉ", (X + 2.05, 1.2, 2.9), 0.36, LARANJA, 0.1); visivel(lpC, tpe - 0.3); pop(lpC, tpe - 0.3, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
acenar(px, 0.05, 1.0); pensar(px, tco + 0.6, 1.0); espanto(px, tad - 0.1, 1.0); apontar(px, tci - 0.1, 1.1, "D", 50)
apontar(px, tca - 0.2, 1.0, "D", 40); apontar(px, tpe - 0.2, 1.0, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tps, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: sair da vista. Olho com cone de visão; "NADA FUNCIONA"; carrinho some atrás do prédio (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.30, 0.45, 0.60, 1))
tpc = T(1, "Peça"); tvi = T(1, "vista"); tpl = T(1, "policial"); ten = T(1, "enxerga"); tna = T(1, "nada"); tvr = T(1, "Vira"); tes = T(1, "esquina"); ttu = T(1, "túnel"); tpa = T(1, "passa"); tpr = T(1, "prédio")
tP1 = texto3d("tPeca1", "PEÇA 1: SAIR DA VISTA", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
olB = olho("olhoB", (X + 0.25, 1.4, 3.0), 0.9); visivel(olB, tpl - 0.25); pop(olB, tpl - 0.25, 0.9)
_th = math.atan2(1.85, -2.45)
coB = cilindro("coneB", (X + 1.15, 1.5, 1.85), 0.04, 2.4, (1.0, 0.92, 0.45, 1), seg=20, r2=0.6, unico="coneB"); coB.rotation_euler = (0, _th, 0)
BRILHO.append(mat((1.0, 0.92, 0.45, 1), "coneB")); visivel(coB, ten - 0.1, tpa + 0.6); pop(coB, ten - 0.1, 1.0)
caB = carrinho("carroB", (X + 2.1, 1.5, 0.0), AMARELO, 0.45); visivel(caB, t0 - 0.3); pop(caB, tvi - 0.2, 0.45)
lnB = texto3d("lNada", "NADA FUNCIONA", (X + 1.0, 1.2, 3.45), 0.24, VERMELHO, 0.06); visivel(lnB, tna - 0.15, tvr - 0.1); pop(lnB, tna - 0.15, 1.0)
prB = predio("predioB", (X + 1.55, 1.05, 0.0), (0.95, 0.6, 2.0), ROSA); visivel(prB, tes - 0.2); pop(prB, tes - 0.2, 1.0)
tuB = vazio("tunelB", (X + 2.55, 1.2, 0.0))
for dx in (-0.42, 0.42):
    pi_ = caixa(_id("tuP"), (0, 0, 0), (0.16, 0.7, 0.75), CINZA_B, unico="tuP"); filho(tuB, pi_); pi_.location = (dx, 0, 0.375)
tt_ = caixa(_id("tuT"), (0, 0, 0), (1.0, 0.7, 0.2), CINZA_E, unico="tuT"); filho(tuB, tt_); tt_.location = (0, 0, 0.85)
visivel(tuB, ttu - 0.2); pop(tuB, ttu - 0.2, 1.0)
mover(caB, tpa - 0.1, tpr + 0.1, (X + 1.55, 1.9, 0.0), (X + 2.1, 1.5, 0.0))
iqB = interroga("iqB", (X + 1.0, 1.2, 3.4), 0.35, BRANCO); visivel(iqB, tpr + 0.2); pop(iqB, tpr + 0.2, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, tpl - 0.2, 1.0, "D", 70); espanto(pxB, tna - 0.15, 1.0); apontar(pxB, tvr, 1.2, "D", 30); comemorar(pxB, tpr + 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tvr, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: a área de busca. Mapa em pé, círculo vermelho pulsando; o ponto amarelo sai do círculo (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tar = T(2, "área"); tlu = T(2, "lugar"); tpr = T(2, "procurando"); tap = T(2, "aparece"); tma = T(2, "marcado"); tmi = T(2, "missão"); tsa = T(2, "sair"); tan = T(2, "antes")
tP2 = texto3d("tPeca2", "PEÇA 2: A ÁREA DE BUSCA", (X + 1.0, 1.3, ZT), 0.2, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
mpC = vazio("mapaC", (X + 1.2, 1.6, 1.75))
ag = caixa(_id("mpA"), (0, 0, 0), (2.7, 0.1, 2.2), (0.25, 0.62, 0.90, 1), unico="mpA"); filho(mpC, ag); liso(ag)
il = esfera(_id("mpI"), (0, 0, 0), 1.0, (0.40, 0.78, 0.42, 1), sub=3, unico="mpI"); filho(mpC, il); il.location = (0, -0.06, 0); il.scale = (1.0, 0.05, 0.78); liso(il)
random.seed(77)
for k in range(12):
    q = caixa(_id("mpQ"), (0, 0, 0), (0.16, 0.06, 0.16), [BRANCO, ROSA, AMARELO, CIANO][k % 4], unico=f"mq{k % 4}"); filho(mpC, q)
    q.location = (-0.75 + random.random() * 1.5, -0.11, -0.5 + random.random() * 1.0)
for loc_, dim_ in (((0, -0.1, 0.05), (1.8, 0.02, 0.06)), ((0.25, -0.1, 0), (0.06, 0.02, 1.4))):
    e = caixa(_id("mpE"), (0, 0, 0), dim_, CINZA_E, unico="mpE"); filho(mpC, e); e.location = loc_
visivel(mpC, t0 - 0.3); pop(mpC, tar - 0.2, 1.0)
zfC = cilindro("zonaFill", (X + 0.95, 1.47, 1.85), 0.55, 0.02, (0.98, 0.55, 0.55, 1), seg=32, unico="zonaFill"); zfC.rotation_euler = (math.radians(90), 0, 0)
znC = anel("zonaAnel", (X + 0.95, 1.45, 1.85), 0.55, 0.05, VERMELHO, seg=40, unico="zonaV"); znC.rotation_euler = (math.radians(90), 0, 0); BRILHO.append(mat(VERMELHO, "zonaV"))
for o in (zfC, znC):
    visivel(o, tma - 0.2); pop(o, tma - 0.2, 1.0)
    t = tma + 0.4
    while t < t1:
        key(o, "scale", t, (1.0, 1.0, 1.0)); key(o, "scale", t + 0.4, (1.08, 1.08, 1.08)); t += 0.8
ptC = esfera("pontoC", (X + 0.95, 1.4, 1.85), 0.13, AMARELO, sub=3, unico="pontoC"); liso(ptC); BRILHO.append(mat(AMARELO, "pontoC"))
visivel(ptC, tlu - 0.2); pop(ptC, tlu - 0.2, 1.0)
mover(ptC, tsa - 0.1, tsa + 0.8, (X + 2.05, 1.4, 2.5), (X + 0.95, 1.4, 1.85))
seC = seta_h("setaC", (X + 1.55, 1.3, 2.2), True, AMARELO); seC.scale = (0.25, 0.25, 0.25); visivel(seC, tsa - 0.1, t1 + 0.3)
lsC = texto3d("lSaia", "SAIA DA ÁREA", (X + 1.0, 1.2, 3.35), 0.28, VERMELHO, 0.07); visivel(lsC, tmi - 0.15, tan - 0.1); pop(lsC, tmi - 0.15, 1.0)
l1C = texto3d("l1o", "ISSO PRIMEIRO", (X + 1.0, 1.2, 3.35), 0.28, VERDE, 0.07); visivel(l1C, tan - 0.1); pop(l1C, tan - 0.1, 1.0)
ckC = check("ckC", (X + 2.3, 1.2, 2.95), 0.7); visivel(ckC, tan); pop(ckC, tan, 0.7)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tpc, 1.0); apontar(pxC, tma - 0.2, 1.1, "D", 50); apontar(pxC, tsa - 0.1, 1.0, "D", 60); comemorar(pxC, tan, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tma - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o esconderijo. Garagem coberta, mato, beco; carro troca de cor lá dentro; olho + X (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.20, 0.22, 0.40, 1))
tpc = T(3, "Peça"); tes = T(3, "esconderijo"); tga = T(3, "Garagem"); tmt = T(3, "mato"); tbe = T(3, "beco"); tal = T(3, "ali"); tvl = T(3, "vale"); ttr = T(3, "trocar"); tca = T(3, "carro"); tfr = T(3, "frente"); tad = T(3, "adianta")
tP3 = texto3d("tPeca3", "PEÇA 3: O ESCONDERIJO", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
gaD = vazio("garagemD", (X + 0.85, 1.6, 0.0))
for loc_, dim_, c_ in (((0, 0, 1.45), (1.9, 1.3, 0.14), CINZA_B), ((0, 0.6, 0.72), (1.9, 0.1, 1.44), CINZA_E),
                       ((-0.92, 0, 0.72), (0.1, 1.3, 1.44), CINZA_E), ((0.92, 0, 0.72), (0.1, 1.3, 1.44), CINZA_E)):
    g = caixa(_id("gaP"), (0, 0, 0), dim_, c_, unico="gaP" + str(c_[0])); filho(gaD, g); g.location = loc_
lu = esfera(_id("gaL"), (0, 0, 0), 0.08, (1.0, 0.95, 0.6, 1), sub=2, unico="gaL"); filho(gaD, lu); lu.location = (0, 0, 1.32); BRILHO.append(mat((1.0, 0.95, 0.6, 1), "gaL"))
visivel(gaD, tga - 0.2); pop(gaD, tga - 0.2, 1.0)
lgD = texto3d("lGar", "GARAGEM", (X + 0.85, 1.0, 1.75), 0.16, BRANCO, 0.04); visivel(lgD, tga - 0.1, tfr - 0.1); pop(lgD, tga - 0.1, 1.0)
abD = arbusto("matoD", (X + 2.3, 1.3, 0.0), 1.0); visivel(abD, tmt - 0.2); pop(abD, tmt - 0.2, 1.0)
for dx in (-0.25, 0.25):
    bw = caixa(_id("becoD"), (X + 2.35 + dx, 2.3, 1.3), (0.25, 0.8, 2.6), (0.18, 0.18, 0.24, 1), unico="becoD"); visivel(bw, tbe - 0.2); pop(bw, tbe - 0.2, 1.0)
caD1 = carrinho("carroD1", (X + 0.85, 1.55, 0.0), AMARELO, 0.42); visivel(caD1, t0 - 0.3, ttr + 0.35)
caD2 = carrinho("carroD2", (X + 0.85, 1.55, 0.0), AZUL, 0.42); visivel(caD2, ttr + 0.35); pop(caD2, ttr + 0.35, 0.42)
ltD = texto3d("lTroca", "TROCA AQUI", (X + 1.0, 1.2, 3.35), 0.28, VERDE, 0.07); visivel(ltD, tvl - 0.15, tfr - 0.1); pop(ltD, tvl - 0.15, 1.0)
ckD = check("ckD", (X + 0.85, 1.0, 2.15), 0.7); visivel(ckD, tca, tfr - 0.1); pop(ckD, tca, 0.7)
olD = olho("olhoD", (X + 2.2, 1.2, 2.5), 0.8); visivel(olD, tfr - 0.2); pop(olD, tfr - 0.2, 0.8)
xD = xis("xD", (X + 0.85, 1.0, 2.15), 1.0); visivel(xD, tad - 0.1); pop(xD, tad - 0.1, 1.0)
lfD = texto3d("lFrente", "NA FRENTE DELES: NÃO", (X + 1.0, 1.2, 3.35), 0.22, VERMELHO, 0.06); visivel(lfD, tfr - 0.1); pop(lfD, tfr - 0.1, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); apontar(pxD, tga - 0.1, 1.0, "D", 30); apontar(pxD, tmt - 0.1, 1.0, "D", 20); comemorar(pxD, ttr + 0.3, 1.0); espanto(pxD, tfr - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tga - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: separar o casal. Dois pinos juntos sob a lupa; cada um sai por uma seta (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tpc = T(4, "Peça"); tsp = T(4, "separar"); tcs = T(4, "casal"); tpr = T(4, "procura"); tju = T(4, "juntos"); tcd = T(4, "Cada"); tcm = T(4, "caminho"); tdi = T(4, "difícil"); tac = T(4, "achar")
tP4 = texto3d("tPeca4", "PEÇA 4: SEPARAR O CASAL", (X + 1.0, 1.3, ZT), 0.2, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
fJ = figura("pinoJ", (X + 0.95, 1.5, 0.0), LARANJA, 0.95); visivel(fJ, t0 - 0.3); pop(fJ, tcs - 0.2, 0.95)
fL = figura("pinoL", (X + 1.45, 1.5, 0.0), ROXO, 0.95); visivel(fL, t0 - 0.3); pop(fL, tcs - 0.1, 0.95)
lpE = lupa("lupaE", (X + 1.2, 1.3, 2.25), 0.9); visivel(lpE, tpr - 0.2); pop(lpE, tpr - 0.2, 0.9)
key(lpE, "location", tpr, (X + 1.2, 1.3, 2.25)); key(lpE, "location", tju, (X + 1.35, 1.3, 2.25)); key(lpE, "location", tcd, (X + 1.1, 1.3, 2.25))
ljE = texto3d("lJuntos", "OS DOIS JUNTOS", (X + 1.0, 1.2, 3.35), 0.26, VERMELHO, 0.07); visivel(ljE, tju - 0.2, tcd - 0.05); pop(ljE, tju - 0.2, 1.0)
mover(fJ, tcd, tcm + 0.3, (X + 0.25, 1.5, 0.0), (X + 0.95, 1.5, 0.0)); mover(fL, tcd, tcm + 0.3, (X + 2.35, 1.5, 0.0), (X + 1.45, 1.5, 0.0))
sjE = seta_h("setaJ", (X + 0.45, 1.3, 1.5), False, LARANJA); visivel(sjE, tcd); pop(sjE, tcd, 0.3)
slE = seta_h("setaL", (X + 2.0, 1.3, 1.5), True, ROXO); visivel(slE, tcd); pop(slE, tcd, 0.3)
lsE = texto3d("lSep", "CAMINHOS DIFERENTES", (X + 1.0, 1.2, 3.35), 0.22, VERDE, 0.06); visivel(lsE, tcm - 0.2); pop(lsE, tcm - 0.2, 1.0)
iqE = interroga("iqE", (X + 1.2, 1.2, 1.45), 0.35, BRANCO); visivel(iqE, tdi - 0.1); pop(iqE, tdi - 0.1, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tcs - 0.2, 1.0, "D", 30); pensar(pxE, tpr, 1.1); apontar(pxE, tcd, 1.0, "D", 20); comemorar(pxE, tdi - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tpr - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — mas cuidado: cães. Cão de desenho fareja as pegadas; parado no mato = X; andando = check (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tmc = T(5, "Mas"); tcu = T(5, "cuidado"); tca = T(5, "cães"); tsg = T(5, "segundo"); tfi = T(5, "ficar"); tpa = T(5, "parado"); ten = T(5, "engana"); tfa = T(5, "faro"); tje = T(5, "jeito"); tco = T(5, "continuar"); tan = T(5, "andando")
lcF = texto3d("lCuidado", "CUIDADO: CÃES", (X + 1.0, 1.3, ZT), 0.26, VERMELHO, 0.08); visivel(lcF, t0 - 0.3); pop(lcF, tcu - 0.15, 1.0)
cF, cbF = cao("caoF", (X + 2.35, 1.45, 0.0), 1.0); visivel(cF, tca - 0.3); pop(cF, tca - 0.3, 1.0)
t = tca + 0.2
while t < t1:
    key(cbF, "rotation_euler", t, (0, math.radians(18), 0)); key(cbF, "rotation_euler", t + 0.25, (0, math.radians(30), 0)); t += 0.5
for k in range(5):
    pg = pegada(_id("pegF"), (X + 2.0 - k * 0.4, 1.3 - 0.06 * (k % 2), 0.02)); visivel(pg, tca + 0.1 * k); pop(pg, tca + 0.1 * k, 1.0)
mover(cF, tfa - 0.4, tfa + 0.6, (X + 1.95, 1.45, 0.0), (X + 2.35, 1.45, 0.0))
lgF = texto3d("lGuias", "SEGUNDO GUIAS", (X + 1.0, 1.2, 3.45), 0.17, BRANCO, 0.04); visivel(lgF, tsg - 0.1); pop(lgF, tsg - 0.1, 1.0)
abF = arbusto("matoF", (X + 0.95, 1.3, 0.0), 0.95); visivel(abF, tfi - 0.2, tje - 0.1); pop(abF, tfi - 0.2, 0.95)
xF = xis("xF", (X + 0.95, 1.0, 1.95), 0.9); visivel(xF, ten - 0.1, tje - 0.1); pop(xF, ten - 0.1, 0.9)
lpF = texto3d("lParado", "PARADO: NÃO ENGANA", (X + 1.0, 1.2, 2.95), 0.22, VERMELHO, 0.06); visivel(lpF, tpa - 0.1, tje - 0.1); pop(lpF, tpa - 0.1, 1.0)
teF = tenis("tenisF", (X + 1.1, 1.3, 0.25), 0.7, LARANJA); visivel(teF, tje - 0.1); pop(teF, tje - 0.1, 0.7)
mover(teF, tje, t1 + 0.3, (X + 0.3, 1.3, 0.25), (X + 1.1, 1.3, 0.25)); pular(teF, tje, t1, 0.15, 0.3)
laF = texto3d("lAndando", "CONTINUE ANDANDO", (X + 1.0, 1.2, 2.95), 0.24, VERDE, 0.06); visivel(laF, tco - 0.2); pop(laF, tco - 0.2, 1.0)
ckF = check("ckF", (X + 1.0, 1.1, 2.1), 0.8); visivel(ckF, tan); pop(ckF, tan, 0.8)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
espanto(pxF, tca - 0.2, 1.1); pensar(pxF, tsg, 1.0); apontar(pxF, ten - 0.1, 1.0, "D", 30); comemorar(pxF, tan - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tca - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA G (x = 240) — peça 5: o modo Foco. Parede + silhuetas brilhando "através" dela; termômetro da busca esfriando (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[6]; X = 240; CX = X + 0.9
sala("G", X, (0.70, 0.85, 0.55, 1), (0.55, 0.70, 0.40, 1), (0.28, 0.40, 0.30, 1))
tpc = T(6, "Peça"); tfo = T(6, "Foco"); tmo = T(6, "mostra"); tpl = T(6, "policiais"); tat = T(6, "atrás"); tpa = T(6, "parede"); tai = T(6, "Aí"); tlo = T(6, "longe"); tcf = T(6, "confusão"); tep = T(6, "esperando"); tbu = T(6, "busca"); tef = T(6, "esfriar"); tso = T(6, "sozinha")
tP5 = texto3d("tPeca5", "PEÇA 5: MODO FOCO", (X + 1.0, 1.3, ZT), 0.25, AMARELO, 0.08); visivel(tP5, t0 - 0.3); pop(tP5, tpc - 0.15, 1.0)
paG = caixa("paredeG", (X + 1.3, 1.6, 0.85), (2.4, 0.3, 1.7), (0.86, 0.55, 0.42, 1)); liso(paG); visivel(paG, t0 - 0.3, tai); pop(paG, tfo - 0.2, 1.0)
for i in range(4):
    for j in range(3):
        tj = caixa(_id("tijG"), (X + 0.45 + i * 0.58 + (0.29 if j % 2 else 0), 1.44, 0.3 + j * 0.55), (0.5, 0.04, 0.04), (0.70, 0.42, 0.32, 1), unico="tijG")
        visivel(tj, t0 - 0.3, tai); pop(tj, tfo - 0.2, 1.0)
olG = olho("olhoG", (X + 1.3, 1.3, 2.75), 0.8); visivel(olG, tfo - 0.1, tai); pop(olG, tfo - 0.1, 0.8)
for k, xx in enumerate((0.7, 1.9)):
    fg = figura(_id("fantG"), (X + xx, 1.35, 0.25), CIANO, 0.85, brilho=True); visivel(fg, tpl - 0.2 + 0.1 * k, tai); pop(fg, tpl - 0.2 + 0.1 * k, 0.85)
lfG = texto3d("lAtras", "ATRÁS DA PAREDE", (X + 1.0, 1.2, 3.45), 0.22, CIANO, 0.06); visivel(lfG, tat - 0.15, tai); pop(lfG, tat - 0.15, 1.0)
# depois: longe da área, esperando a busca esfriar
rlG, pvG = relogio("relogioG", (X + 0.55, 1.4, 1.9), 0.9); visivel(rlG, tai); pop(rlG, tai, 0.9)
key(pvG, "rotation_euler", tep - 0.2, (0, 0, 0)); key(pvG, "rotation_euler", t1, (0, math.radians(540), 0))
mdG, bvG, _ = barra("termoV", X + 1.95, 1.45, 0.6, 2.0, 0.45, VERMELHO); visivel(mdG, tai); visivel(bvG, tai, tef + 0.6); pop(mdG, tai, 1.0)
encher(bvG, tbu, tef + 0.5, 1.0, 0.3)
mdA, baG, _ = barra("termoA", X + 1.95, 1.43, 0.6, 2.0, 0.45, AZUL); bpy.data.objects.remove(mdA); baG.scale = (1, 1, 0.3); visivel(baG, tef + 0.6)
lbG = texto3d("lBusca", "BUSCA", (X + 1.95, 1.2, 2.95), 0.18, BRANCO, 0.04); visivel(lbG, tai); pop(lbG, tai, 1.0)
leG = texto3d("lEsfria", "ESFRIANDO...", (X + 1.0, 1.2, 3.45), 0.26, AZUL, 0.06); visivel(leG, tef - 0.15); pop(leG, tef - 0.15, 1.0)
llG = texto3d("lLonge", "LONGE DA ÁREA", (X + 1.0, 1.2, 3.45), 0.24, BRANCO, 0.06); visivel(llG, tlo - 0.1, tef - 0.15); pop(llG, tlo - 0.1, 1.0)
pxG = pixel("pixelG", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxG["raiz"], 16); respirar(pxG, t0 - 0.3, t1 + 0.3)
apontar(pxG, tfo - 0.1, 1.0, "D", 60); espanto(pxG, tpl - 0.2, 1.1); pensar(pxG, tep - 0.1, 1.2); comemorar(pxG, tso - 0.2, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tai, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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



"""Série 2 — 'Quanto tempo leva para zerar o GTA 6 100%?' (lote semanal 06/12, vídeo 8; post 09/12 15:30; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, brasão, personagem ou arte da Rockstar; SEM armas, tiro, sangue ou droga):
relógio girando + barra "100%" · "80 H? ERROU" + 4 cartões · carrinho na pista + relógio "~80 H", colunas GTA 5 / RDR2 ·
quadro com 3 blocos (história, exploração, descobertas) "35 ITENS" + grade de cartões "100 TAREFAS" · lupa "NÃO PEDE TUDO",
bichinhos de desenho "100 DE 255", rampa com carrinho saltando "300 DE 397" · 3 colunas de horas (GTA 5 +80, RDR2 +170,
GTA 6 ~200 com "?") "ESTIMATIVA" · CTA: barra da história x barra do 100% "PASSA DO DOBRO", VOU x NUNCA.
Base: cena_gta6_keys_reais.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_zerar_100.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(912)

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


# ---------------------------------------------------------------- modelos novos desta cena (genéricos, sem marca, sem armas)
def tartaruga(nome, loc, s=1.0, cor=(0.25, 0.70, 0.40, 1)):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("ttC"), (0, 0, 0), 0.4, cor, sub=3, unico="ttC"); filho(v, c); c.scale = (1.2, 1.0, 0.5); c.location = (0, 0, 0.22); liso(c)
    h = esfera(_id("ttH"), (0, 0, 0), 0.14, (0.55, 0.80, 0.45, 1), sub=2, unico="ttH"); filho(v, h); h.location = (-0.55, 0, 0.22); liso(h)
    for dx in (-0.3, 0.3):
        for dy in (-0.28, 0.28):
            p = esfera(_id("ttP"), (0, 0, 0), 0.09, (0.55, 0.80, 0.45, 1), sub=1, unico="ttH"); filho(v, p); p.location = (dx, dy, 0.08)
    return v

def passaro(nome, loc, s=1.0, cor=ROSA):
    """Pássaro de desenho genérico (flamingo-rosa sem marca: corpo, pescoço, bico, pernas)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("psC"), (0, 0, 0), 0.25, cor, sub=3, unico="ps" + str(cor[:3])); filho(v, c); c.scale = (1.3, 0.8, 0.9); c.location = (0, 0, 0.9); liso(c)
    pe = cilindro(_id("psN"), (0, 0, 0), 0.05, 0.45, cor, seg=8, unico="ps" + str(cor[:3])); filho(v, pe); pe.location = (-0.22, 0, 1.18); pe.rotation_euler = (0, math.radians(-15), 0)
    h = esfera(_id("psH"), (0, 0, 0), 0.1, cor, sub=2, unico="ps" + str(cor[:3])); filho(v, h); h.location = (-0.28, 0, 1.42)
    b = cilindro(_id("psB"), (0, 0, 0), 0.04, 0.16, ESCURO, seg=6, r2=0.0, unico="psB"); filho(v, b); b.location = (-0.4, 0, 1.4); b.rotation_euler = (0, math.radians(-100), 0)
    for dy in (-0.06, 0.06):
        l = cilindro(_id("psL"), (0, 0, 0), 0.02, 0.7, LARANJA, seg=6, unico="psL"); filho(v, l); l.location = (0, dy, 0.35)
    return v

def rampa(nome, loc, s=1.0, cor=LARANJA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    r = caixa(_id("rpR"), (0, 0, 0), (1.4, 0.9, 0.08), cor, unico="rp" + str(cor[:3])); filho(v, r); r.location = (0, 0, 0.3); r.rotation_euler = (0, math.radians(-25), 0)
    p = caixa(_id("rpP"), (0, 0, 0), (0.1, 0.8, 0.6), CINZA_E, unico="rpP"); filho(v, p); p.location = (0.6, 0, 0.3)
    return v

def coluna(nome, x, y, h, cor, rotulo, texto_val, t_pop, t_enche, z0=0.25, w=0.55, s_rot=0.17):
    """Coluna de horas: moldura + enchimento + rótulo embaixo + valor em cima."""
    m, ob, mm = barra(nome, x, y, z0, h, w, cor)
    visivel(m, t_pop - 0.05); pop(m, t_pop, 1.0); visivel(ob, t_pop - 0.05); encher(ob, t_enche, t_enche + 0.8)
    r = texto3d(_id("colR"), rotulo, (x, y - 0.2, z0 - 0.17), s_rot, BRANCO, 0.04); visivel(r, t_pop - 0.05); pop(r, t_pop, 1.0)
    vtx = texto3d(_id("colV"), texto_val, (x, y - 0.2, z0 + h + 0.25), 0.2, cor, 0.05); visivel(vtx, t_enche + 0.6); pop(vtx, t_enche + 0.6, 1.0)
    return m, ob, vtx

def quadro_lista(nome, loc, s=1.0):
    """Quadro branco com 3 blocos coloridos (os 3 grupos do 100%)."""
    v = placa(nome, loc, 2.6, 1.5, BRANCO, ESCURO)
    return v

# =====================================================================
# ZONA A (x = 0) — gancho: relógio girando + barra "100%" enchendo; "QUANTAS HORAS?" → "80 H?" + X "ERROU" →
#                 "4 PEÇAS" + 4 cartões (o 4º gira). CTA (bloco 5): barra HISTÓRIA x barra 100% "PASSA DO DOBRO", VOU x NUNCA
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.70, 0.86, 1.0, 1), (0.58, 0.76, 0.95, 1), (0.30, 0.35, 0.65, 1))
tze = T(0, "zerar"); tce = T(0, "cento"); tse = T(0, "Se"); toi = T(0, "oitenta"); ter = T(0, "errou"); tsa = T(0, "São"); tul = T(0, "última"); ten = T(0, "engana")
rlA, ptA = relogio("relogioA", (X + 0.75, 1.4, 2.0), 1.3); visivel(rlA, 0.0, t1 + 0.3); pop(rlA, 0.05, 1.3)
key(ptA, "rotation_euler", 0.0, (0, 0, 0), interp="LINEAR"); key(ptA, "rotation_euler", t1, (0, math.radians(360 * 6), 0), interp="LINEAR")
mbA, bbA, _m = barra("barraA", X + 2.25, 1.5, 0.3, 2.2, 0.6, VERDE); visivel(mbA, 0.0, t1 + 0.3); visivel(bbA, 0.0, t1 + 0.3); pop(mbA, 0.1, 1.0)
encher(bbA, 0.1, tce + 0.3, 0.02, 1.0)
l100 = texto3d("l100A", "100%", (X + 2.25, 1.3, 2.85), 0.3, VERDE, 0.08); visivel(l100, 0.0, tse - 0.1); pop(l100, tce - 0.2, 1.0)
iqA = interroga("iqA", (X + 1.0, 1.3, 3.35), 0.4, AMARELO); visivel(iqA, 0.0, tze); pop(iqA, 0.15, 1.0)
lqA = texto3d("lQuantas", "QUANTAS HORAS?", (X + 1.0, 1.3, 3.35), 0.3, AMARELO, 0.08); visivel(lqA, tze, toi - 0.1); pop(lqA, tze, 1.0)
l80 = texto3d("l80A", "80 H?", (X + 1.0, 1.3, 3.35), 0.42, BRANCO, 0.1); visivel(l80, toi - 0.1, tsa - 0.1); pop(l80, toi - 0.1, 1.0)
xA = xis("xA", (X + 1.75, 1.2, 3.35), 0.7); visivel(xA, ter - 0.1, tsa - 0.1); pop(xA, ter - 0.1, 0.7)
leA = texto3d("lErrou", "ERROU", (X + 2.25, 1.25, 2.85), 0.26, VERMELHO, 0.07); visivel(leA, ter - 0.1, tsa - 0.1); pop(leA, ter - 0.1, 1.0)
l4A = texto3d("l4Pecas", "4 PEÇAS", (X + 1.0, 1.3, 3.35), 0.4, AMARELO, 0.1); visivel(l4A, tsa - 0.1, t1 + 0.3); pop(l4A, tsa - 0.1, 1.0)
for k in range(4):
    ca = cartao(_id("cartA"), (X + 0.6 + k * 0.62, 1.15, 2.6), [AZUL, VERDE, LARANJA, VERMELHO][k], 0.85); visivel(ca, tsa + 0.12 * k, t1 + 0.3)
    pop(ca, tsa + 0.12 * k, 0.85 if k < 3 else 1.0)
    if k == 3: key(ca, "rotation_euler", tul, (0, 0, 0)); key(ca, "rotation_euler", ten + 0.3, (0, math.radians(360), 0))
# CTA (bloco 5)
t5 = S[5][0]; tdo = T(5, "dobro"); thi = T(5, "história"); tvc = T(5, "você"); tvo = T(5, "vou"); tnu = T(5, "nunca")
m1C, b1C, _m = barra("barraHist", X + 0.75, 1.6, 0.3, 0.9, 0.6, AZUL); visivel(m1C, t5 - 0.3); visivel(b1C, t5 - 0.3); pop(m1C, t5, 1.0); encher(b1C, t5 + 0.2, t5 + 0.9)
m2C, b2C, _m = barra("barra100", X + 1.75, 1.6, 0.3, 2.25, 0.6, VERDE); visivel(m2C, t5 - 0.3); visivel(b2C, t5 - 0.3); pop(m2C, t5 + 0.2, 1.0); encher(b2C, tdo - 0.6, tdo + 0.4)
lhC = texto3d("lHistC", "HISTÓRIA", (X + 0.75, 1.3, 0.12), 0.15, BRANCO, 0.04); visivel(lhC, t5 - 0.3); pop(lhC, t5, 1.0)
lcC = texto3d("l100C", "100%", (X + 1.75, 1.3, 0.12), 0.17, BRANCO, 0.04); visivel(lcC, t5 - 0.3); pop(lcC, t5 + 0.2, 1.0)
ldC = texto3d("lDobro", "PASSA DO DOBRO", (X + 1.0, 1.3, 3.35), 0.28, AMARELO, 0.08); visivel(ldC, tdo - 0.2, tvc - 0.1); pop(ldC, tdo - 0.2, 1.0)
lsC = texto3d("lVou", "VOU", (X + 0.35, 1.2, 3.0), 0.34, VERDE, 0.1); visivel(lsC, tvc - 0.1); pop(lsC, tvo - 0.3, 1.0)
lnC = texto3d("lNunca", "NUNCA", (X + 2.15, 1.2, 3.0), 0.3, LARANJA, 0.1); visivel(lnC, tvc - 0.1); pop(lnC, tnu - 0.3, 1.0)
trC = trofeu("trofeuCTA", (X + 2.55, 1.5, 0.3), 0.8); visivel(trC, tvc - 0.1); pop(trC, tvo - 0.2, 0.8)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t5 - 0.3, FIM)
acenar(px, 0.05, 1.0); pensar(px, tze + 0.2, 1.0); espanto(px, ter - 0.2, 1.0); apontar(px, tsa, 1.1, "D", 40); apontar(px, tul - 0.1, 0.9, "D", 60)
apontar(px, tdo - 0.4, 1.0, "D", 50); comemorar(px, tvo - 0.2, 0.9); apontar(px, tnu - 0.2, 0.8, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(ter, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t5, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t5 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: a história. Carrinho na pista + relógio "~80 H" "SEGUNDO ROB NELSON"; "+ EXTRAS";
#                 colunas da história (HowLongToBeat): GTA 5 ~32 H, RDR2 ~50 H (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.98, 0.86, 0.58, 1), (0.90, 0.76, 0.48, 1), (0.95, 0.55, 0.35, 1))
tpc = T(1, "Peça"); tsg = T(1, "Segundo"); tpa = T(1, "partida"); toi = T(1, "oitenta"); tex = T(1, "extras"); tno = T(1, "No"); tci = T(1, "cinco"); tre = T(1, "Red"); tcq = T(1, "cinquenta")
tP1 = texto3d("tPeca1", "PEÇA 1: A HISTÓRIA", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
piB = caixa("pistaB", (X + 1.3, 2.0, 0.03), (3.6, 1.0, 0.05), CINZA_E); visivel(piB, t0 - 0.3, tno - 0.1)
for o in faixas_pista(X + 1.3, 2.0, 0.07, t0 - 0.3, tno, 4, 3.4, 3.0): visivel(o, t0 - 0.3, tno - 0.1)
caB = carrinho("carroB", (X + 1.2, 2.0, 0.06), AMARELO, 0.4); visivel(caB, t0 - 0.3, tno - 0.1); pop(caB, tpc, 0.4); pular(caB, tpc + 0.4, tno - 0.2, 0.04, 0.3)
rlB, ptB = relogio("relogioB", (X + 2.2, 1.6, 2.15), 1.0); visivel(rlB, tsg - 0.2, tno - 0.1); pop(rlB, tsg - 0.2, 1.0)
key(ptB, "rotation_euler", tsg, (0, 0, 0), interp="LINEAR"); key(ptB, "rotation_euler", tno, (0, math.radians(360 * 5), 0), interp="LINEAR")
lnB = texto3d("lNelson", "SEGUNDO ROB NELSON", (X + 1.0, 1.3, 3.45), 0.2, BRANCO, 0.05); visivel(lnB, tsg - 0.1, toi - 0.1); pop(lnB, tsg - 0.1, 1.0)
l80B = texto3d("l80B", "~80 HORAS", (X + 1.0, 1.3, 3.4), 0.34, AMARELO, 0.09); visivel(l80B, toi - 0.1, tex - 0.1); pop(l80B, toi - 0.1, 1.0)
lxB = texto3d("lExtras", "+ ALGUNS EXTRAS", (X + 1.0, 1.3, 3.4), 0.26, LARANJA, 0.07); visivel(lxB, tex - 0.1, tno - 0.1); pop(lxB, tex - 0.1, 1.0)
lhB = texto3d("lHLTB", "HISTÓRIA (HLTB)", (X + 1.0, 1.3, 3.45), 0.24, CIANO, 0.06); visivel(lhB, tno - 0.1); pop(lhB, tno - 0.1, 1.0)
coluna("colGTA5", X + 1.0, 1.7, 1.0, AZUL, "GTA 5", "~32 H", tno, tci)
coluna("colRDR2", X + 2.1, 1.7, 1.55, VERMELHO, "RDR2", "~50 H", tno + 0.15, tre)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tpc, 1.0); apontar(pxB, tsg, 1.0, "D", 50); espanto(pxB, toi - 0.1, 1.0); apontar(pxB, tci - 0.2, 1.0, "D", 30); apontar(pxB, tcq - 0.3, 1.0, "D", 50)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tno - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: a lista. Quadro com 3 blocos (HISTÓRIA, EXPLORAÇÃO, DESCOBERTAS) "35 ITENS";
#                 grade de 10 cartões "100 TAREFAS" com checks (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.80, 0.95, 0.80, 1), (0.68, 0.86, 0.68, 1), (0.20, 0.55, 0.45, 1))
tpc = T(2, "Peça"); tli = T(2, "lista"); tti = T(2, "itens"); tgr = T(2, "grupos"); thi = T(2, "história"); tep = T(2, "exploração"); tde = T(2, "descobertas"); tso = T(2, "Só"); tta = T(2, "tarefas"); tsao = T(2, "são")
tP2 = texto3d("tPeca2", "PEÇA 2: A LISTA", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
qC = quadro_lista("quadroC", (X + 1.35, 1.7, 1.75)); visivel(qC, t0 - 0.3, tso - 0.1); pop(qC, tli - 0.2, 1.0)
l35 = texto3d("l35", "35 ITENS", (X + 1.0, 1.3, 3.4), 0.36, AMARELO, 0.09); visivel(l35, tti - 0.3, tso - 0.1); pop(l35, tti - 0.3, 1.0)
for k, (tt, cor, nm) in enumerate([(thi, AZUL, "HISTÓRIA"), (tep, VERDE, "EXPLORAÇÃO"), (tde, ROXO, "DESCOBERTAS")]):
    bl = caixa(_id("blocoC"), (X + 0.55 + k * 0.82, 1.6, 1.85), (0.74, 0.1, 0.9), cor, unico="blC" + str(k)); visivel(bl, tgr - 0.2, tso - 0.1); pop(bl, tt - 0.25, 1.0)
    tx = texto3d(_id("blT"), nm, (X + 0.55 + k * 0.82, 1.52, 1.4), 0.09, ESCURO, 0.03); visivel(tx, tgr - 0.2, tso - 0.1); pop(tx, tt - 0.2, 1.0)
    ck = check(_id("blCk"), (X + 0.55 + k * 0.82, 1.5, 1.95), 0.45); pop(ck, tt + 0.1, 0.45); visivel(ck, tt, tso - 0.1)
for k in range(10):
    i, j = k % 5, k // 5
    ca = cartao(_id("tarC"), (X + 0.45 + i * 0.5, 1.4, 2.35 - j * 0.6), [AZUL, VERDE, LARANJA, ROXO, ROSA][i], 0.75); visivel(ca, tso + 0.05 * k); pop(ca, tso + 0.05 * k, 0.75)
    if k % 3 == 0:
        c2 = check(_id("tarCk"), (X + 0.45 + i * 0.5, 1.3, 2.35 - j * 0.6), 0.32); visivel(c2, tsao - 0.1 + 0.05 * k); pop(c2, tsao - 0.1 + 0.05 * k, 0.32)
lt = texto3d("l100T", "100 TAREFAS", (X + 1.0, 1.3, 3.4), 0.3, VERDE, 0.08); visivel(lt, tso - 0.1); pop(lt, tta - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tpc, 1.0); apontar(pxC, tti - 0.2, 1.0, "D", 50); apontar(pxC, thi - 0.1, 0.8, "D", 20); apontar(pxC, tde - 0.2, 0.8, "D", 40); espanto(pxC, tsao - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tgr - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o truque. Lupa "NÃO PEDE TUDO"; bichinhos de desenho "100 DE 255 ANIMAIS";
#                 rampa com carrinho saltando "300 DE 397 MANOBRAS" (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.98, 0.86, 0.58, 1), (0.90, 0.76, 0.48, 1), (0.30, 0.55, 0.75, 1))
tpc = T(3, "Peça"); ttr = T(3, "truque"); tna = T(3, "não"); ttu = T(3, "tudo"); tsa = T(3, "São"); tan = T(3, "animais"); t300 = T(3, "trezentas"); tma = T(3, "manobras")
tP3 = texto3d("tPeca3", "PEÇA 3: O TRUQUE", (X + 1.0, 1.3, ZT), 0.25, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
gramaD = caixa("gramaD", (X + 1.35, 2.0, 0.03), (3.4, 1.4, 0.05), (0.45, 0.80, 0.40, 1)); visivel(gramaD, t0 - 0.3, t300 - 0.1)
luD = lupa("lupaD", (X + 1.4, 1.3, 2.2), 1.0); visivel(luD, ttr - 0.2, tsa - 0.1); pop(luD, ttr - 0.2, 1.1)
key(luD, "location", ttr, (X + 1.0, 1.3, 2.2)); key(luD, "location", tsa - 0.2, (X + 2.0, 1.3, 2.1))
ltD = texto3d("lTudo", "NÃO PEDE TUDO", (X + 1.0, 1.3, 3.4), 0.28, VERMELHO, 0.07); visivel(ltD, tna - 0.2, tsa - 0.1); pop(ltD, tna - 0.2, 1.0)
BICHOS = []
for k in range(6):
    xx = X + 0.4 + (k % 3) * 0.95; yy = 2.3 - (k // 3) * 0.55
    if k % 3 == 0: b = cao(_id("bichoD"), (xx, yy, 0.05), 0.55, [(0.62, 0.42, 0.22, 1), (0.85, 0.60, 0.30, 1)][k // 3])[0]
    elif k % 3 == 1: b = tartaruga(_id("bichoD"), (xx, yy, 0.05), 0.6)
    else: b = passaro(_id("bichoD"), (xx, yy, 0.05), 0.55, [ROSA, BRANCO][k // 3])
    visivel(b, t0 - 0.3, t300 - 0.1); pop(b, tpc + 0.1 * k, b.scale[0])
    if k in (0, 2, 4):
        c = check(_id("bichoCk"), (xx, yy - 0.35, 1.25), 0.4); visivel(c, tan - 0.3, t300 - 0.1); pop(c, tan - 0.3 + 0.1 * k, 0.4)
la = texto3d("lAnimais", "100 DE 255 ANIMAIS", (X + 1.0, 1.3, 3.4), 0.24, VERDE, 0.06); visivel(la, tsa - 0.1, t300 - 0.1); pop(la, tsa - 0.1, 1.0)
raD = rampa("rampaD", (X + 1.0, 2.0, 0.05), 1.0); visivel(raD, t300 - 0.2); pop(raD, t300 - 0.2, 1.0)
piD = caixa("pistaD", (X + 1.35, 2.0, 0.03), (3.4, 1.4, 0.05), CINZA_E); visivel(piD, t300 - 0.2)
caD = carrinho("carroD", (X - 0.2, 2.0, 0.06), VERMELHO, 0.3); visivel(caD, t300 - 0.2); pop(caD, t300 - 0.2, 0.3)
key(caD, "location", t300 + 0.2, (X + 0.3, 2.0, 0.06)); key(caD, "location", t300 + 0.8, (X + 1.5, 2.0, 0.65)); key(caD, "location", t300 + 1.2, (X + 2.0, 2.0, 1.25))
key(caD, "location", t300 + 1.8, (X + 2.7, 2.0, 0.06))
key(caD, "rotation_euler", t300 + 0.8, (0, 0, 0)); key(caD, "rotation_euler", t300 + 1.8, (0, math.radians(-360), 0))
lm = texto3d("lManobras", "300 DE 397 MANOBRAS", (X + 1.0, 1.3, 3.4), 0.22, LARANJA, 0.06); visivel(lm, t300 - 0.1); pop(lm, t300 - 0.1, 1.0)
ckD = check("ckManobra", (X + 2.5, 1.5, 2.1), 0.6); visivel(ckD, tma - 0.1); pop(ckD, tma - 0.1, 0.6)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); apontar(pxD, tna - 0.2, 1.0, "D", 40); apontar(pxD, tan - 0.3, 1.0, "D", 20); espanto(pxD, t300 + 0.6, 1.0); comemorar(pxD, tma, 0.9)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tsa - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: o relógio. 3 colunas de horas do 100%: GTA 5 "+80 H", RDR2 "+170 H",
#                 GTA 6 "~200 H?" (com "?"), "ESTIMATIVA" (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.70, 0.86, 1.0, 1), (0.58, 0.76, 0.95, 1), (0.45, 0.30, 0.60, 1))
tpc = T(4, "Peça"); trl = T(4, "relógio"); tno = T(4, "No"); tci = T(4, "cinco"); tre = T(4, "Red"); tpa = T(4, "Para"); tes = T(4, "estimativas"); tdz = T(4, "duzentas"); tma = T(4, "Mas"); tem = T(4, "estimativa")
tP4 = texto3d("tPeca4", "PEÇA 4: O RELÓGIO", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
rlE, ptE = relogio("relogioE", (X + 1.3, 1.6, 2.2), 1.2); visivel(rlE, t0 - 0.3, tno - 0.1); pop(rlE, trl - 0.2, 1.2)
key(ptE, "rotation_euler", t0, (0, 0, 0), interp="LINEAR"); key(ptE, "rotation_euler", tno, (0, math.radians(360 * 3), 0), interp="LINEAR")
lhE = texto3d("lHLTB100", "100% (HLTB)", (X + 1.0, 1.3, 3.45), 0.26, CIANO, 0.07); visivel(lhE, tno - 0.1, tpa - 0.1); pop(lhE, tno - 0.1, 1.0)
coluna("col100GTA5", X + 0.55, 1.7, 0.75, AZUL, "GTA 5", "+80 H", tno, tci)
coluna("col100RDR2", X + 1.45, 1.7, 1.55, VERMELHO, "RDR2", "+170 H", tno + 0.15, tre)
m6, b6, v6 = coluna("col100GTA6", X + 2.35, 1.7, 1.85, VERDE, "GTA 6", "~200 H", tpa - 0.1, tdz - 0.5)
l6E = texto3d("lGTA6E", "GTA 6: ~200 H?", (X + 1.0, 1.3, 3.45), 0.26, AMARELO, 0.07); visivel(l6E, tpa - 0.1, tma - 0.1); pop(l6E, tpa - 0.1, 1.0)
iqE = interroga("iqE", (X + 2.75, 1.3, 2.6), 0.3, LARANJA); visivel(iqE, tma - 0.1); pop(iqE, tma - 0.1, 1.0)
leE = texto3d("lEstimativa", "AINDA É ESTIMATIVA", (X + 1.0, 1.3, 3.45), 0.22, LARANJA, 0.06); visivel(leE, tma - 0.1); pop(leE, tma - 0.1, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, tpc, 1.0); apontar(pxE, tci - 0.2, 0.9, "D", 30); apontar(pxE, tre - 0.2, 0.9, "D", 50); espanto(pxE, tdz - 0.2, 1.0); pensar(pxE, tma, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tno - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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




"""Série 2 — 'Qual é o jogador mais esperto do GTA 6?' (lote semanal 06/12, vídeo 21; post 13/12 21:30; estilo C
cartoon, mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Táticas LEGÍTIMAS de economia de tempo em objetos GENÉRICOS (sem logo, personagem ou arte da Rockstar; SEM armas, tiro
nem sangue; SEM crime): mapa com raio riscado ("zero viagem rápida") + faixa de chegada + 5 cartões · controle genérico
com a seta de baixo, relógio que desacelera, pinos de loja/missão e rota do GPS · 2 bonecos (azul/rosa) e setas de
troca + casinha (esconderijo) · ônibus e trem de brinquedo + paisagem · piloto automático (botão, carrinho, faixas que
aceleram) · relógio, cama, sol→lua · placas KOTAKU / THUMB WARS + "VÁ COM CALMA" (tartaruga, rede) · CTA CORRE x CALMA.
Base: cena_gta6_mapa.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_tatica.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(1321)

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


# ---------------------------------------------------------------- modelos novos desta cena (tática; genéricos, sem marca, SEM armas)
def controle(nome, loc, s=1.0, cor=(0.22, 0.24, 0.30, 1)):
    """Controle de videogame genérico (sem marca). Devolve (raiz, seta_baixo do direcional)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("ctC"), (0, 0, 0), (1.6, 0.3, 0.7), cor, unico="ctC"); filho(v, c); liso(c)
    for dx in (-0.62, 0.62):
        g = esfera(_id("ctG"), (0, 0, 0), 0.34, cor, sub=3, unico="ctC"); filho(v, g); g.location = (dx, 0, -0.3); g.scale = (1, 0.8, 1.2); liso(g)
    for dx, dz in ((0, 0.15), (0, -0.15), (-0.15, 0), (0.15, 0)):
        d = caixa(_id("ctD"), (0, 0, 0), (0.14, 0.08, 0.14), (0.85, 0.86, 0.90, 1), unico="ctD"); filho(v, d); d.location = (-0.45 + dx, -0.17, 0.05 + dz)
    baixo = caixa(_id("ctDb"), (0, 0, 0), (0.15, 0.1, 0.15), AMARELO, unico="ctDb"); filho(v, baixo); baixo.location = (-0.45, -0.19, -0.1)
    BRILHO.append(mat(AMARELO, "ctDb"))
    for k, (dx, dz) in enumerate(((0, 0.15), (0, -0.15), (-0.15, 0), (0.15, 0))):
        b = cilindro(_id("ctB"), (0, 0, 0), 0.07, 0.08, [VERDE, VERMELHO, AZUL, ROSA][k], seg=14, unico="ctB" + str(k)); filho(v, b)
        b.location = (0.45 + dx, -0.17, 0.05 + dz); b.rotation_euler = (math.radians(90), 0, 0)
    return v, baixo

def pino_gps(nome, loc, cor=VERMELHO, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("pgB"), (0, 0, 0), 0.22, cor, sub=3, unico="pgB" + str(cor[:3])); filho(v, b); b.location = (0, 0, 0.55); liso(b)
    c = cilindro(_id("pgC"), (0, 0, 0), 0.16, 0.4, cor, seg=12, r2=0.0, unico="pgB" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.3); c.rotation_euler = (math.radians(180), 0, 0)
    w = esfera(_id("pgW"), (0, 0, 0), 0.08, BRANCO, sub=2, unico="pgW"); filho(v, w); w.location = (0, -0.18, 0.58)
    BRILHO.append(mat(cor, "pgB" + str(cor[:3])))
    return v

def onibus(nome, loc, s=1.0, cor=AMARELO):
    """Ônibus genérico de brinquedo. Frente = +X local."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("onC"), (0, 0, 0), (3.0, 1.0, 1.1), cor, unico="onC" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.8); liso(c)
    for k in range(5):
        j = caixa(_id("onJ"), (0, 0, 0), (0.42, 1.02, 0.38), (0.78, 0.92, 1.0, 1), unico="carB"); filho(v, j); j.location = (-1.05 + k * 0.52, 0, 1.05)
    for x in (-0.95, 0.95):
        rd = cilindro(_id("roda"), (0, 0, 0), 0.28, 1.1, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(v, rd); rd.location = (x, 0, 0.28)
    fr = caixa(_id("farol"), (0, 0, 0), (0.06, 0.8, 0.14), (1.0, 0.95, 0.6, 1), unico="farol"); filho(v, fr); fr.location = (1.51, 0, 0.55)
    return v

def trem(nome, loc, s=1.0, n=3):
    """Trem de brinquedo: n vagões (frente = +X local)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(n):
        cor = [VERMELHO, AZUL, VERDE, LARANJA][k % 4]
        c = caixa(_id("tmC"), (0, 0, 0), (1.5, 0.9, 0.9), cor, unico="tmC" + str(k % 4)); filho(v, c); c.location = (-k * 1.65, 0, 0.65); liso(c)
        j = caixa(_id("tmJ"), (0, 0, 0), (1.1, 0.92, 0.3), (0.78, 0.92, 1.0, 1), unico="carB"); filho(v, j); j.location = (-k * 1.65, 0, 0.85)
        for x in (-0.45, 0.45):
            rd = cilindro(_id("roda"), (0, 0, 0), 0.2, 0.95, ESCURO, seg=12, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(v, rd); rd.location = (-k * 1.65 + x, 0, 0.2)
    ch = cilindro(_id("tmCh"), (0, 0, 0), 0.12, 0.4, ESCURO, seg=10, unico="tmCh"); filho(v, ch); ch.location = (0.4, 0, 1.25)
    return v

def trilho(nome, loc, comp=6.0):
    v = vazio(nome, loc)
    for dy in (-0.3, 0.3):
        r = caixa(_id("trR"), (0, 0, 0), (comp, 0.06, 0.06), CINZA, unico="trR"); filho(v, r); r.location = (0, dy, 0.05)
    for k in range(int(comp / 0.5)):
        d = caixa(_id("trD"), (0, 0, 0), (0.12, 0.85, 0.04), MARROM, unico="trD"); filho(v, d); d.location = (-comp / 2 + 0.25 + k * 0.5, 0, 0.02)
    return v

def cama(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("cmB"), (0, 0, 0), (1.6, 0.9, 0.3), MARROM, unico="cmB"); filho(v, b); b.location = (0, 0, 0.15)
    c = caixa(_id("cmC"), (0, 0, 0), (1.5, 0.85, 0.18), BRANCO, unico="cmC"); filho(v, c); c.location = (0, 0, 0.38); liso(c)
    t = caixa(_id("cmT"), (0, 0, 0), (0.35, 0.6, 0.14), (0.95, 0.95, 1.0, 1), unico="cmT"); filho(v, t); t.location = (-0.55, 0, 0.53); liso(t)
    co = caixa(_id("cmCo"), (0, 0, 0), (0.95, 0.88, 0.08), AZUL, unico="cmCo"); filho(v, co); co.location = (0.25, 0, 0.5)
    cab = caixa(_id("cmCb"), (0, 0, 0), (0.1, 0.9, 0.8), MARROM, unico="cmB"); filho(v, cab); cab.location = (-0.8, 0, 0.4)
    return v

def sol(nome, loc, s=1.0):
    m = esfera(nome, loc, 0.4 * s, (1.0, 0.75, 0.15, 1), sub=3, unico="solM"); liso(m); BRILHO.append(mat((1.0, 0.75, 0.15, 1), "solM")); return m

def raio(nome, loc, s=1.0, cor=AMARELO):
    """Raio de desenho (símbolo de 'viagem rápida')."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k, (dx, dz, ang) in enumerate(((0.1, 0.35, -25), (-0.05, 0.0, 40), (0.1, -0.35, -25))):
        p = caixa(_id("rjP"), (0, 0, 0), (0.18, 0.12, 0.5), cor, unico="rj" + str(cor[:3])); filho(v, p); p.location = (dx, 0, dz); p.rotation_euler = (0, math.radians(ang), 0)
    BRILHO.append(mat(cor, "rj" + str(cor[:3])))
    return v

def rota(nome, p0, p1, n=8, cor=AMARELO, t0=0.0, passo=0.06):
    """Linha pontilhada do GPS de p0 a p1, aparecendo ponto a ponto a partir de t0."""
    obs = []
    for k in range(n):
        u = (k + 0.5) / n
        d = esfera(_id(nome), tuple(p0[i] + (p1[i] - p0[i]) * u for i in range(3)), 0.07, cor, sub=2, unico="rota" + str(cor[:3]))
        BRILHO.append(d.data.materials[0]); visivel(d, t0 + passo * k); pop(d, t0 + passo * k, 1.0); obs.append(d)
    return obs

def rede(nome, loc, s=1.0):
    """Rede de descanso entre dois postes (calma)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx in (-1.0, 1.0):
        p = cilindro(_id("rdP"), (0, 0, 0), 0.06, 1.4, MARROM, seg=8, unico="rdP"); filho(v, p); p.location = (dx, 0, 0.7)
    r = esfera(_id("rdR"), (0, 0, 0), 0.5, (0.95, 0.55, 0.30, 1), sub=3, unico="rdR"); filho(v, r); r.scale = (1.9, 0.6, 0.35); r.location = (0, 0, 0.75); liso(r)
    return v

def tartaruga(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("tgC"), (0, 0, 0), 0.4, (0.25, 0.55, 0.30, 1), sub=3, unico="tgC"); filho(v, c); c.scale = (1.2, 1.0, 0.6); c.location = (0, 0, 0.28); liso(c)
    h = esfera(_id("tgH"), (0, 0, 0), 0.15, (0.55, 0.80, 0.45, 1), sub=2, unico="tgH"); filho(v, h); h.location = (0.52, 0, 0.3); liso(h)
    for dx in (-0.3, 0.3):
        for dy in (-0.25, 0.25):
            p = esfera(_id("tgP"), (0, 0, 0), 0.09, (0.55, 0.80, 0.45, 1), sub=2, unico="tgH"); filho(v, p); p.location = (dx, dy, 0.08)
    return v

def girar_ponteiro(pv, t0, t1, voltas=2.0):
    key(pv, "rotation_euler", t0, (0, 0, 0)); key(pv, "rotation_euler", t1, (0, math.radians(360 * voltas), 0))

def andar_x(ob, t0, t1, x0, x1):
    p = tuple(ob.location); key(ob, "location", t0, (x0, p[1], p[2]), interp="LINEAR"); key(ob, "location", t1, (x1, p[1], p[2]), interp="LINEAR")

PED = (0.96, 0.92, 0.85, 1)

# =====================================================================
# ZONA A (x = 0) — gancho: "ZERO VIAGEM RÁPIDA" (raio riscado no mapa) → "CHEGA ANTES" (faixa de chegada) → 5 cartões → "?"
# CTA (bloco 7): "ECONOMIZA NA ESTRADA" + CORRE (carrinho) x CALMA (tartaruga)
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.70, 0.85, 0.95, 1), (0.58, 0.74, 0.88, 1), (0.25, 0.35, 0.55, 1))
tze = T(0, "zero"); tes = T(0, "esperto"); tan = T(0, "antes"); tco = T(0, "Como"); tci = T(0, "cinco"); tul = T(0, "último")
mA = mapa_placa("mapaA", (X + 1.6, 1.6, 1.4), 1.8, 1.3); visivel(mA, 0.0, tes - 0.1); pop(mA, 0.05, 1.0)
rA = raio("raioA", (X + 1.6, 1.3, 1.4), 1.4); visivel(rA, 0.0, tes - 0.1); pop(rA, 0.1, 1.4)
xA = xis("xisA", (X + 1.6, 1.15, 1.4), 1.3); visivel(xA, 0.05, tes - 0.1); pop(xA, 0.2, 1.0)
lzA = texto3d("lZero", "ZERO VIAGEM RÁPIDA", (X + 1.4, 1.2, 3.35), 0.22, AMARELO, 0.08); visivel(lzA, 0.0, tes - 0.1); pop(lzA, 0.05, 1.0)
fcA = faixa_chegada("chegadaA", (X + 1.7, 1.6, 0.0), 2.6); visivel(fcA, tes - 0.1, tci - 0.2)
bdA = bandeira("bandeiraA", (X + 2.6, 1.9, 0.0), 0.8); visivel(bdA, tes - 0.1, tci - 0.2); pop(bdA, tes - 0.1, 0.8)
crA = carrinho("carroA", (X + 0.2, 2.4, 0.0), AZUL, 0.4); visivel(crA, tes - 0.1, tci - 0.2); andar_x(crA, tes - 0.1, tci - 0.2, X - 0.6, X + 1.0)
lcA = texto3d("lChega", "CHEGA ANTES", (X + 1.4, 1.2, 3.35), 0.3, VERDE, 0.1); visivel(lcA, tes - 0.1, tci - 0.2); pop(lcA, tes - 0.1, 1.0)
l5A = texto3d("l5Atalhos", "5 ATALHOS", (X + 1.4, 1.2, 3.35), 0.36, AMARELO, 0.1); visivel(l5A, tci - 0.2, t1 + 0.3); pop(l5A, tci - 0.2, 1.0)
for k in range(5):
    caA = cartao(_id("cartaoA"), (X + 0.3 + k * 0.6, 1.2, 2.4), CORES_P[k], 1.0); visivel(caA, tci - 0.15 + 0.08 * k, t1 + 0.3); pop(caA, tci - 0.15 + 0.08 * k, 1.0)
iqA = interroga("iqA", (X + 2.7, 1.2, 1.3), 0.6, VERMELHO); visivel(iqA, tul - 0.2, t1 + 0.3); pop(iqA, tul - 0.2, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tec = T(7, "economiza"); tva = T(7, "vale"); tvc = T(7, "você"); tcr = T(7, "corre"); tca = T(7, "calma")
leA = texto3d("lEconomiza", "ECONOMIZA NA ESTRADA", (X + 1.4, 1.2, 3.35), 0.2, VERDE, 0.06); visivel(leA, t7 - 0.3, tvc - 0.1); pop(leA, tec - 0.2, 1.0)
rlA, pvA = relogio("relogioCTA", (X + 1.4, 1.3, 1.6), 1.6); visivel(rlA, t7 - 0.3, tvc - 0.1); pop(rlA, t7, 1.6); girar_ponteiro(pvA, t7, tvc - 0.1, 1.0)
chA = check("checkCTA", (X + 2.4, 1.2, 2.3), 1.0); visivel(chA, tva - 0.2, tvc - 0.1); pop(chA, tva - 0.2, 1.0)
peC1 = caixa("pedC1", (X + 0.45, 1.5, 0.3), (1.5, 1.0, 0.6), PED); liso(peC1); visivel(peC1, tvc - 0.1)
peC2 = caixa("pedC2", (X + 2.35, 1.5, 0.3), (1.5, 1.0, 0.6), PED); liso(peC2); visivel(peC2, tvc - 0.1)
crC = carrinho("carroCTA", (X + 0.45, 1.5, 0.6), VERMELHO, 0.42); visivel(crC, tvc - 0.1); pop(crC, tcr - 0.2, 0.42)
tgC = tartaruga("tartarugaCTA", (X + 2.35, 1.5, 0.6), 1.0); visivel(tgC, tvc - 0.1); pop(tgC, tca - 0.2, 1.0)
lcC = texto3d("lCorre", "CORRE", (X + 0.45, 1.2, 2.6), 0.28, VERMELHO, 0.08); visivel(lcC, tvc - 0.1); pop(lcC, tcr - 0.25, 1.0)
lmC = texto3d("lCalma", "CALMA", (X + 2.35, 1.2, 2.6), 0.28, VERDE, 0.08); visivel(lmC, tvc - 0.1); pop(lmC, tca - 0.25, 1.0)
iqC = interroga("iqCTA", (X + 1.4, 1.3, 3.35), 0.35, AMARELO); visivel(iqC, tvc - 0.1); pop(iqC, tvc, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
acenar(px, 0.05, 1.0); espanto(px, tze - 0.1, 1.0); apontar(px, tes - 0.2, 0.9, "D", 30); comemorar(px, tan - 0.1, 0.9); apontar(px, tci - 0.2, 0.9, "D", 60); pensar(px, tul - 0.1, 1.0)
apontar(px, tec - 0.2, 0.9, "D", 50); comemorar(px, tva - 0.1, 1.0); apontar(px, tcr - 0.2, 1.0, "D", 30); apontar(px, tca - 0.2, 1.0, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tes, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — atalho 1: o direcional. Controle com a seta de baixo acesa; relógio que desacelera; pinos de loja e missão
# no chão; rota pontilhada do GPS; "SEM ABRIR O MAPA" (mapa riscado) (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, GRAMA, (0.36, 0.66, 0.32, 1), (0.28, 0.32, 0.55, 1))
tdi = T(1, "direcional"); tba = T(1, "baixo"); tte = T(1, "tempo"); tlo = T(1, "lojas"); tmi = T(1, "missões"); tgp = T(1, "GPS"); tsm = T(1, "Sem")
lB = texto3d("lDirecional", "O DIRECIONAL", (X + 1.4, 1.2, 3.35), 0.28, AMARELO, 0.08); visivel(lB, t0 - 0.3, tlo - 0.2); pop(lB, t0 + 0.1, 1.0)
ctB, dbB = controle("controleB", (X + 1.4, 1.2, 1.9), 1.2); visivel(ctB, t0 - 0.3, tlo - 0.2); pop(ctB, t0 + 0.05, 1.2)
piscar(dbB, tba - 0.1, tlo - 0.2, 0.35)
sB = seta3d("setaBaixo", 1.0, AMARELO); sB.location = (X + 0.85, 1.0, 1.0); sB.rotation_euler = (math.radians(180), 0, 0); BRILHO.append(sB.data.materials[0])
visivel(sB, tba - 0.2, tlo - 0.2); pop(sB, tba - 0.2, 0.5)
rlB, pvB = relogio("relogioB", (X + 2.5, 1.2, 1.0), 0.9); visivel(rlB, tte - 0.2, tlo - 0.2); pop(rlB, tte - 0.2, 0.9)
key(pvB, "rotation_euler", tte - 0.2, (0, 0, 0)); key(pvB, "rotation_euler", tte + 0.3, (0, math.radians(200), 0)); key(pvB, "rotation_euler", tlo - 0.2, (0, math.radians(230), 0))
lsB = texto3d("lDevagar", "TEMPO MAIS DEVAGAR", (X + 1.4, 1.2, 2.9), 0.16, BRANCO, 0.05); visivel(lsB, tte - 0.1, tlo - 0.2); pop(lsB, tte - 0.1, 1.0)
chao = caixa("mapaChaoB", (X + 1.6, 2.0, 0.02), (2.6, 2.0, 0.04), (0.88, 0.86, 0.72, 1)); visivel(chao, tlo - 0.3)
for k in range(4):
    rr = caixa(_id("ruaB"), (X + 0.4 + k * 0.8, 2.0, 0.05), (0.12, 2.0, 0.02), ASFALTO, unico="ruaB"); visivel(rr, tlo - 0.3)
lj = casinha("lojaB", (X + 0.9, 2.5, 0.05), ROSA, 0.45, AZUL); visivel(lj, tlo - 0.2); pop(lj, tlo - 0.2, 0.45)
p1 = pino_gps("pinoLoja", (X + 0.9, 2.2, 0.6), AZUL, 1.0); visivel(p1, tlo - 0.1); pop(p1, tlo - 0.1, 1.0)
for k in range(2):
    ca = cartao(_id("missaoB"), (X + 2.0 + k * 0.6, 2.4, 0.5), [ROSA, ROXO][k], 0.9); visivel(ca, tmi - 0.2 + 0.08 * k); pop(ca, tmi - 0.2 + 0.08 * k, 0.9)
p2 = pino_gps("pinoMissao", (X + 2.3, 2.1, 0.9), VERMELHO, 1.1); visivel(p2, tmi - 0.1); pop(p2, tmi - 0.1, 1.1)
rota("rotaB", (X + 0.0, 1.2, 0.12), (X + 2.3, 2.0, 0.12), n=10, cor=AMARELO, t0=tgp - 0.2, passo=0.07)
lgB = texto3d("lGPS", "GPS: ROTA PRONTA", (X + 1.4, 1.2, 3.35), 0.22, VERDE, 0.06); visivel(lgB, tlo - 0.2, tsm - 0.2); pop(lgB, tgp - 0.2, 1.0)
lmB = texto3d("lSemMapa", "SEM ABRIR O MAPA", (X + 1.4, 1.2, 3.35), 0.22, AMARELO, 0.06); visivel(lmB, tsm - 0.2, t1 + 0.3); pop(lmB, tsm - 0.2, 1.0)
mpB = mapa_placa("mapaB", (X + 1.4, 1.1, 2.6), 0.7, 0.5); visivel(mpB, tsm - 0.2, t1 + 0.3); pop(mpB, tsm - 0.2, 1.0)
xB = xis("xisB", (X + 1.4, 1.0, 2.6), 0.7); visivel(xB, tsm - 0.05, t1 + 0.3); pop(xB, tsm - 0.05, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, tdi - 0.2, 0.9, "D", 40); apontar(pxB, tba - 0.2, 0.8, "D", 0); espanto(pxB, tte - 0.1, 0.9); apontar(pxB, tlo - 0.2, 0.9, "D", 30); comemorar(pxB, tgp - 0.1, 1.0); pensar(pxB, tsm - 0.1, 0.9)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tlo, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — atalho 2: a troca. Dois bonecos genéricos (azul = Jason, rosa = Lucia) em pedestais; setas de troca;
# casinha (esconderijo); "CAPÍTULO 2"; "MAIS BARATA" (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.80, 0.80, 0.78, 1), (0.70, 0.70, 0.68, 1), (0.30, 0.42, 0.55, 1))
ttr = T(2, "troca"); tcap = T(2, "capítulo"); tja = T(2, "Jason"); tlu = T(2, "Lucia"); tap = T(2, "aparece"); tesc = T(2, "esconderijo"); tbar = T(2, "barata")
lC = texto3d("lTroca", "A TROCA", (X + 1.4, 1.2, 3.35), 0.34, AMARELO, 0.1); visivel(lC, t0 - 0.3, tcap - 0.2); pop(lC, t0 + 0.1, 1.0)
lcap = texto3d("lCap2", "A PARTIR DO CAPÍTULO 2", (X + 1.4, 1.2, 3.35), 0.18, BRANCO, 0.06); visivel(lcap, tcap - 0.2, tja - 0.2); pop(lcap, tcap - 0.2, 1.0)
pe1 = caixa("pedJ", (X + 0.6, 1.8, 0.2), (0.9, 0.8, 0.4), PED); liso(pe1); visivel(pe1, t0 - 0.3)
pe2 = caixa("pedL", (X + 2.4, 1.8, 0.2), (0.9, 0.8, 0.4), PED); liso(pe2); visivel(pe2, t0 - 0.3)
fj = figura("figJason", (X + 0.6, 1.8, 0.4), AZUL, 1.1); visivel(fj, t0 - 0.3); pop(fj, tja - 0.2, 1.1)
fl = figura("figLucia", (X + 2.4, 1.8, 0.4), ROSA, 1.05); visivel(fl, t0 - 0.3); pop(fl, tlu - 0.2, 1.05)
ljC = texto3d("lJason", "JASON", (X + 0.6, 1.3, 2.25), 0.18, AZUL, 0.05); visivel(ljC, tja - 0.2, t1 + 0.3); pop(ljC, tja - 0.2, 1.0)
llC = texto3d("lLucia", "LUCIA", (X + 2.4, 1.3, 2.25), 0.18, ROSA, 0.05); visivel(llC, tlu - 0.2, t1 + 0.3); pop(llC, tlu - 0.2, 1.0)
s1 = seta_h("setaTroca1", (X + 1.5, 1.4, 1.55), True, AMARELO); visivel(s1, ttr - 0.2, t1 + 0.3); pop(s1, ttr - 0.2, 0.4)
s2 = seta_h("setaTroca2", (X + 1.5, 1.4, 1.05), False, CIANO); visivel(s2, ttr - 0.1, t1 + 0.3); pop(s2, ttr - 0.1, 0.4)
anC = anel("anelLucia", (X + 2.4, 1.8, 0.45), 0.55, 0.05, AMARELO, seg=32); BRILHO.append(anC.data.materials[0]); visivel(anC, tap - 0.2, t1 + 0.3); pop(anC, tap - 0.2, 1.0)
csC = casinha("esconderijoC", (X + 3.1, 2.6, 0.0), AMARELO, 0.7, VERMELHO); visivel(csC, tesc - 0.2, t1 + 0.3); pop(csC, tesc - 0.2, 0.7)
leC = texto3d("lEsconderijo", "PERTO DO ESCONDERIJO", (X + 1.4, 1.2, 3.35), 0.18, LARANJA, 0.06); visivel(leC, tja - 0.2, tbar - 0.4); pop(leC, tesc - 0.3, 1.0)
lbC = texto3d("lBarata", "A VIAGEM MAIS BARATA", (X + 1.4, 1.2, 3.35), 0.18, VERDE, 0.06); visivel(lbC, tbar - 0.4, t1 + 0.3); pop(lbC, tbar - 0.4, 1.0)
chC = check("checkC", (X + 1.5, 1.2, 2.5), 1.0); visivel(chC, tbar - 0.2, t1 + 0.3); pop(chC, tbar - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, t0 + 0.1, 0.9); apontar(pxC, tja - 0.2, 0.9, "D", 30); apontar(pxC, tlu - 0.2, 0.9, "D", 15); espanto(pxC, tap - 0.1, 0.9); apontar(pxC, tesc - 0.2, 0.9, "D", 25); comemorar(pxC, tbar - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tap, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — atalho 3: ônibus e trem. Ônibus passa na frente, trem no trilho atrás; montanha e arbustos = paisagem (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.95, 0.88, 0.70, 1), (0.85, 0.76, 0.58, 1), (0.25, 0.45, 0.55, 1))
toni = T(3, "ônibus"); ttm = T(3, "trem"); tsu = T(3, "sobe"); tre = T(3, "rede"); tpa = T(3, "paisagem")
lD = texto3d("lOnibus", "ÔNIBUS E TREM", (X + 1.4, 1.2, 3.35), 0.28, AMARELO, 0.08); visivel(lD, t0 - 0.3, tpa - 0.2); pop(lD, toni - 0.2, 1.0)
ruD = caixa("ruaD", (X + 1.4, 1.5, 0.02), (4.0, 0.9, 0.04), ASFALTO); visivel(ruD, t0 - 0.3)
trD = trilho("trilhoD", (X + 1.4, 2.7, 0.0), 5.0); visivel(trD, t0 - 0.3)
onD = onibus("onibusD", (X + 1.4, 1.5, 0.05), 0.55, AMARELO); visivel(onD, t0 - 0.3); pop(onD, toni - 0.2, 0.55)
key(onD, "location", toni - 0.2, (X + 0.9, 1.5, 0.05)); key(onD, "location", tsu - 0.1, (X + 1.2, 1.5, 0.05)); key(onD, "location", t1 + 0.3, (X + 3.3, 1.5, 0.05))
tmD = trem("tremD", (X + 1.4, 2.7, 0.05), 0.5); visivel(tmD, ttm - 0.2); pop(tmD, ttm - 0.2, 0.5)
andar_x(tmD, ttm - 0.2, t1 + 0.3, X + 0.4, X + 3.4)
rota("rotaD", (X - 0.2, 2.1, 0.1), (X + 3.2, 2.1, 0.1), n=12, cor=CIANO, t0=tre - 0.2, passo=0.05)
lrD = texto3d("lRede", "PELA REDE DELES", (X + 1.4, 1.2, 2.95), 0.16, BRANCO, 0.05); visivel(lrD, tre - 0.2, t1 + 0.3); pop(lrD, tre - 0.2, 1.0)
mtD = montanha("montanhaD", (X + 2.6, 3.4, 0.0), 1.2); visivel(mtD, tpa - 0.3, t1 + 0.3); pop(mtD, tpa - 0.3, 1.2)
for k in range(3):
    ab = arbusto(_id("arbD"), (X + 0.4 + k * 0.9, 3.3, 0.0), 0.7); visivel(ab, tpa - 0.25 + 0.06 * k, t1 + 0.3); pop(ab, tpa - 0.25 + 0.06 * k, 0.7)
lpD = texto3d("lPaisagem", "SÓ OLHA A PAISAGEM", (X + 1.4, 1.2, 3.35), 0.2, VERDE, 0.06); visivel(lpD, tpa - 0.2, t1 + 0.3); pop(lpD, tpa - 0.2, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
apontar(pxD, toni - 0.2, 0.9, "D", 20); apontar(pxD, ttm - 0.2, 0.9, "D", 40); comemorar(pxD, tsu - 0.1, 0.9); pensar(pxD, tpa - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.4); plano(ttm, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — atalho 4: piloto automático. Pino de destino com bandeira; botão que liga; carrinho na pista sozinho;
# faixas correndo mais rápido em "acelerar" (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.90, 0.70, 1), (0.90, 0.80, 0.58, 1), (0.30, 0.45, 0.40, 1))
tpi = T(4, "piloto"); tma = T(4, "Marca"); tli = T(4, "liga"); tso = T(4, "sozinho"); tac = T(4, "acelerar")
lE = texto3d("lPiloto", "PILOTO AUTOMÁTICO", (X + 1.4, 1.2, 3.35), 0.22, AMARELO, 0.08); visivel(lE, t0 - 0.3, tac - 0.2); pop(lE, tpi - 0.2, 1.0)
pista = caixa("pistaE", (X + 1.4, 2.0, 0.02), (4.0, 1.0, 0.04), ASFALTO); visivel(pista, t0 - 0.3)
for (fa, fb, vv) in ((t0 - 0.3, tso - 0.1, 0.0001), (tso - 0.1, tac - 0.1, 2.0), (tac - 0.1, t1 + 0.3, 7.0)):
    for fo in faixas_pista(X + 1.4, 2.0, 0.06, fa, fb, n=5, larg=4.0, vel=vv): visivel(fo, fa, fb)
crE = carrinho("carroE", (X + 1.4, 2.0, 0.05), VERDE, 0.42); visivel(crE, t0 - 0.3); pop(crE, t0 + 0.1, 0.42)
pdE = pino_gps("pinoDestino", (X + 2.9, 1.4, 0.0), VERMELHO, 1.1); visivel(pdE, tma - 0.2); pop(pdE, tma - 0.2, 1.1)
bdE = bandeira("bandeiraE", (X + 3.1, 2.6, 0.0), 0.7); visivel(bdE, tma - 0.1); pop(bdE, tma - 0.1, 0.7)
btE, tpE = botao("botaoE", (X + 0.9, 1.1, 0.0), 0.7); visivel(btE, tma); pop(btE, tma, 0.7)
key(tpE, "location", tli - 0.1, (0, 0, 0.18)); key(tpE, "location", tli + 0.1, (0, 0, 0.06)); key(tpE, "location", tli + 0.35, (0, 0, 0.18))
loE = texto3d("lLiga", "LIGA", (X + 0.9, 1.0, 0.95), 0.2, VERMELHO, 0.05); visivel(loE, tli - 0.2, tso); pop(loE, tli - 0.2, 1.0)
lsE = texto3d("lSozinho", "VAI SOZINHO", (X + 1.4, 1.2, 2.95), 0.18, BRANCO, 0.05); visivel(lsE, tso - 0.2, tac - 0.2); pop(lsE, tso - 0.2, 1.0)
laE = texto3d("lAcelera", "E ACELERA", (X + 1.4, 1.2, 3.35), 0.3, VERDE, 0.1); visivel(laE, tac - 0.2, t1 + 0.3); pop(laE, tac - 0.2, 1.0)
for k in range(3):
    se = seta_h(_id("setaVel"), (X + 0.9 + k * 0.45, 1.3, 2.4), True, [AMARELO, LARANJA, VERMELHO][k]); visivel(se, tac - 0.1 + 0.08 * k, t1 + 0.3); pop(se, tac - 0.1 + 0.08 * k, 0.35)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tpi - 0.2, 0.9, "D", 30); apontar(pxE, tma - 0.2, 0.9, "D", 15); apontar(pxE, tli - 0.2, 0.7, "D", 0); comemorar(pxE, tso - 0.1, 1.0); espanto(pxE, tac - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tli, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — atalho 5: o relógio. Relógio grande; figuras que só aparecem em certos horários; cama; ponteiro
# dando voltas; sol que vira lua; "HORA CERTA" (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.70, 0.75, 0.90, 1), (0.58, 0.63, 0.80, 1), (0.30, 0.25, 0.45, 1))
trel = T(5, "relógio"); tat = T(5, "atividade"); tho = T(5, "horários"); tdo = T(5, "dorme"); tpu = T(5, "pula"); tce = T(5, "certa")
lF = texto3d("lRelogio", "O RELÓGIO", (X + 1.4, 1.2, 3.35), 0.32, AMARELO, 0.1); visivel(lF, t0 - 0.3, tho - 0.2); pop(lF, trel - 0.2, 1.0)
rlF, pvF = relogio("relogioF", (X + 1.5, 1.6, 2.1), 1.5); visivel(rlF, t0 - 0.3); pop(rlF, trel - 0.2, 1.5)
for k in range(3):
    fg = figura(_id("figHora"), (X + 0.7 + k * 0.8, 2.0, 0.0), [LARANJA, CIANO, ROXO][k], 0.7)
    piscar(fg, tat - 0.2 + 0.3 * k, tdo - 0.2, 0.9)
lhF = texto3d("lHorarios", "SÓ EM CERTOS HORÁRIOS", (X + 1.4, 1.2, 3.35), 0.18, BRANCO, 0.06); visivel(lhF, tho - 0.2, tdo - 0.2); pop(lhF, tho - 0.2, 1.0)
cmF = cama("camaF", (X + 2.3, 1.6, 0.0), 1.0); visivel(cmF, tdo - 0.25, t1 + 0.3); pop(cmF, tdo - 0.25, 1.0)
lzF = texto3d("lZzz", "Zzz", (X + 2.4, 1.3, 1.1), 0.22, CIANO, 0.05); visivel(lzF, tdo - 0.1, tce - 0.2); pop(lzF, tdo - 0.1, 1.0)
girar_ponteiro(pvF, tpu - 0.2, tce - 0.2, 3.0)
soF = sol("solF", (X + 0.4, 1.4, 2.9), 0.7); visivel(soF, tdo - 0.25, tpu + 0.3); pop(soF, tdo - 0.25, 1.0)
luF = lua("luaF", (X + 0.4, 1.4, 2.9), 0.7); visivel(luF, tpu + 0.3, t1 + 0.3); pop(luF, tpu + 0.3, 1.0)
ldF = texto3d("lDorme", "DORME E PULA O TEMPO", (X + 1.4, 1.2, 3.35), 0.18, LARANJA, 0.06); visivel(ldF, tdo - 0.2, tce - 0.25); pop(ldF, tdo - 0.2, 1.0)
lcF = texto3d("lHoraCerta", "NA HORA CERTA", (X + 1.4, 1.2, 3.35), 0.24, VERDE, 0.08); visivel(lcF, tce - 0.25, t1 + 0.3); pop(lcF, tce - 0.25, 1.0)
chF = check("checkF", (X + 2.7, 1.2, 2.2), 1.0); visivel(chF, tce - 0.2, t1 + 0.3); pop(chF, tce - 0.2, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
apontar(pxF, trel - 0.2, 0.9, "D", 70); pensar(pxF, tat - 0.1, 1.2); apontar(pxF, tdo - 0.2, 0.9, "D", 10); espanto(pxF, tpu - 0.1, 0.9); comemorar(pxF, tce - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tdo, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA G (x = 240) — a virada: Kotaku e Thumb Wars dão o mesmo conselho: "VÁ COM CALMA". Duas placas; tartaruga; rede (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[6]; X = 240; CX = X + 0.9
sala("G", X, (0.78, 0.92, 0.80, 1), (0.66, 0.82, 0.68, 1), (0.30, 0.40, 0.35, 1))
tvi = T(6, "virada"); tko = T(6, "Kotaku"); tth = T(6, "Thumb"); tcon = T(6, "conselho"); tva = T(6, "Vá")
lG = texto3d("lViradaG", "A VIRADA", (X + 1.4, 1.2, 3.35), 0.36, VERMELHO, 0.1); visivel(lG, t0 - 0.3, tko - 0.2); pop(lG, t0 + 0.1, 1.0)
pk = placa("placaKotaku", (X + 0.6, 1.8, 1.4), 1.3, 0.6, BRANCO); visivel(pk, tko - 0.2, t1 + 0.3); pop(pk, tko - 0.2, 1.0)
lk = texto3d("lKotaku", "KOTAKU", (X + 0.6, 1.65, 1.4), 0.2, ESCURO, 0.04); visivel(lk, tko - 0.2, t1 + 0.3); pop(lk, tko - 0.2, 1.0)
pt = placa("placaThumb", (X + 2.3, 1.8, 1.4), 1.5, 0.6, BRANCO); visivel(pt, tth - 0.2, t1 + 0.3); pop(pt, tth - 0.2, 1.0)
lt = texto3d("lThumb", "THUMB WARS", (X + 2.3, 1.65, 1.4), 0.17, ESCURO, 0.04); visivel(lt, tth - 0.2, t1 + 0.3); pop(lt, tth - 0.2, 1.0)
lmG = texto3d("lMesmo", "O MESMO CONSELHO", (X + 1.4, 1.2, 3.35), 0.2, BRANCO, 0.06); visivel(lmG, tko - 0.2, tva - 0.2); pop(lmG, tcon - 0.3, 1.0)
lvG = texto3d("lVaCalma", "VÁ COM CALMA", (X + 1.4, 1.2, 3.35), 0.3, VERDE, 0.1); visivel(lvG, tva - 0.2, t1 + 0.3); pop(lvG, tva - 0.2, 1.0)
rdG = rede("redeG", (X + 1.5, 2.6, 0.0), 0.9); visivel(rdG, tva - 0.3, t1 + 0.3); pop(rdG, tva - 0.3, 0.9)
tgG = tartaruga("tartarugaG", (X + 1.5, 1.3, 0.0), 0.9); visivel(tgG, tva - 0.2, t1 + 0.3); pop(tgG, tva - 0.2, 0.9)
andar_x(tgG, tva - 0.2, t1 + 0.3, X + 1.2, X + 1.7)
pxG = pixel("pixelG", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxG["raiz"], 16); respirar(pxG, t0 - 0.3, t1 + 0.3)
espanto(pxG, tvi - 0.2, 1.0); apontar(pxG, tko - 0.2, 0.9, "D", 30); apontar(pxG, tth - 0.2, 0.9, "D", 20); pensar(pxG, tcon - 0.1, 0.8); comemorar(pxG, tva - 0.1, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tko, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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




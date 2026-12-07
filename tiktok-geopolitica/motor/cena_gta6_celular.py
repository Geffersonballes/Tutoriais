"""Série 2 — 'Como funciona o celular do GTA 6?' (lote semanal 06/12, vídeo 14; post 11/12 15:30; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, personagem, ícone real de app ou arte da Rockstar; SEM armas, tiro nem sangue):
celular gigante com ícones saltando + "+10 APPS" + botão POSTAR com X · câmera com flash, setas frente/trás, fotos
voando para a galeria · celular com balões (WHATUP) + coração da Lucia que cai · cadeados que abrem: cofrinho (banco),
carro amarelo (carona), carro que chega (entrega), casinha com garagem (imóveis) · celular com "?" e X + mapa com linha
ROSA até o pino · relógio que não para (não pausa) + olho/coração/comentário + POSTAR com X (fugitivos) ·
CTA SELFIE x MENSAGEM. Não repete os cheats de 05/12 (nada de código nem botão de abrir o celular).
Base: cena_gta6_radios.py (helpers, zonas + corte seco); cartoon.py não foi editado.
Uso: blender -b --factory-startup -P cena_gta6_celular.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(1211)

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


# ---------------------------------------------------------------- modelos novos desta cena (rádio; genéricos, sem marca, SEM armas)
PRETO_V = (0.06, 0.06, 0.08, 1)
def radio_carro(nome, loc, s=1.0, visor=CIANO):
    """Rádio de carro GENÉRICO: caixa preta, visor, dois botões giratórios e teclas coloridas."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("rcC"), (0, 0, 0), (1.8, 0.5, 0.6), (0.14, 0.14, 0.18, 1), unico="rcC"); filho(v, c); liso(c)
    vs = caixa(_id("rcV"), (0, 0, 0), (0.9, 0.02, 0.28), visor, unico="rcV" + str(visor[:3])); filho(v, vs); vs.location = (0, -0.26, 0.06)
    BRILHO.append(mat(visor, "rcV" + str(visor[:3])))
    for sx in (-1, 1):
        b = cilindro(_id("rcB"), (0, 0, 0), 0.13, 0.1, PRATA, seg=16, unico="rcB"); filho(v, b); b.location = (sx * 0.68, -0.28, 0.04); b.rotation_euler = (math.radians(90), 0, 0)
    for k in range(5):
        t = caixa(_id("rcT"), (0, 0, 0), (0.14, 0.04, 0.08), [ROSA, AMARELO, VERDE, LARANJA, ROXO][k], unico=f"rcT{k}"); filho(v, t); t.location = (-0.36 + 0.18 * k, -0.27, -0.18)
    return v

def fone(nome, loc, s=1.0, cor=CIANO):
    """Fone de ouvido genérico (arco + 2 conchas)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("foA"), (0, 0, 0), 0.42, 0.05, ESCURO, seg=28, unico="foA"); filho(v, a); a.rotation_euler = (math.radians(90), 0, 0)
    for sx in (-1, 1):
        c = cilindro(_id("foC"), (0, 0, 0), 0.17, 0.14, cor, seg=20, unico="foC" + str(cor[:3])); filho(v, c); c.location = (sx * 0.42, 0, -0.12); c.rotation_euler = (0, math.radians(90), 0); liso(c)
    return v

def nota_musical(nome, loc, s=1.0, cor=AMARELO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("nmB"), (0, 0, 0), 0.16, cor, sub=2, unico="nm" + str(cor[:3])); filho(v, b); b.scale = (1.25, 0.8, 0.9); liso(b)
    h = caixa(_id("nmH"), (0, 0, 0), (0.05, 0.05, 0.55), cor, unico="nm" + str(cor[:3])); filho(v, h); h.location = (0.16, 0, 0.27)
    fl = caixa(_id("nmF"), (0, 0, 0), (0.22, 0.05, 0.08), cor, unico="nm" + str(cor[:3])); filho(v, fl); fl.location = (0.26, 0, 0.5); fl.rotation_euler = (0, math.radians(-30), 0)
    BRILHO.append(mat(cor, "nm" + str(cor[:3])))
    return v

def notas(nome, pontos, t0, t1, s=0.8):
    """Notas musicais que pulam (sem áudio de música: é só o desenho)."""
    obs = []
    for k, p in enumerate(pontos):
        nt = nota_musical(_id(nome), p, s, [AMARELO, ROSA, CIANO, VERDE, LARANJA][k % 5]); visivel(nt, t0, t1); pop(nt, t0 + 0.08 * k, s)
        pular(nt, t0 + 0.3 + 0.12 * k, t1, dz=0.18, periodo=0.5); obs.append(nt)
    return obs

def disco(nome, loc, s=1.0, rotulo=VERMELHO, texto=None, cor_txt=BRANCO):
    """Disco de vinil genérico de frente para a câmera (sem arte), selo colorido e texto opcional."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("dsD"), (0, 0, 0), 0.5, 0.05, PRETO_V, seg=32, unico="dsD"); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("dsA"), (0, 0, 0), 0.36, 0.012, (0.25, 0.25, 0.30, 1), seg=32, unico="dsA"); filho(v, a); a.location = (0, -0.035, 0); a.rotation_euler = (math.radians(90), 0, 0)
    r = cilindro(_id("dsR"), (0, 0, 0), 0.18, 0.06, rotulo, seg=24, unico="dsR" + str(rotulo[:3])); filho(v, r); r.location = (0, -0.01, 0); r.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(rotulo, "dsR" + str(rotulo[:3])))
    if texto:
        t = texto3d(_id("dsT"), texto, (0, 0, 0), 0.12, cor_txt, 0.02); filho(v, t); t.location = (0, -0.06, 0)
    return v

def play_icone(nome, loc, s=1.0, cor=VERDE):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = cilindro(_id("plC"), (0, 0, 0), 0.3, 0.06, cor, seg=24, unico="plI" + str(cor[:3])); filho(v, c); c.rotation_euler = (math.radians(90), 0, 0); liso(c)
    tri = cilindro(_id("plT"), (0, 0, 0), 0.15, 0.04, BRANCO, seg=3, unico="plT"); filho(v, tri); tri.location = (0.03, -0.05, 0); tri.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(cor, "plI" + str(cor[:3])))
    return v

def microfone(nome, loc, s=1.0):
    """Microfone de estúdio genérico no pedestal."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = cilindro(_id("mcB"), (0, 0, 0), 0.4, 0.08, ESCURO, seg=20, unico="mcB"); filho(v, b); b.location = (0, 0, 0.04)
    h = cilindro(_id("mcH"), (0, 0, 0), 0.04, 1.6, PRATA, seg=10, unico="mcH"); filho(v, h); h.location = (0, 0, 0.84)
    c = capsula(_id("mcC"), (0, 0, 0), 0.2, 0.32, (0.30, 0.30, 0.36, 1), unico="mcC"); filho(v, c); c.location = (0, 0, 1.85)
    a = anel(_id("mcA"), (0, 0, 0), 0.22, 0.03, LARANJA, seg=24, unico="mcA"); filho(v, a); a.location = (0, 0, 1.75)
    return v

def controle(nome, loc, s=1.0):
    """Controle genérico (sem marca), de frente. Devolve (raiz, seta esquerda, gatilho E, gatilho D)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("ctC"), (0, 0, 0), (2.0, 0.4, 0.9), (0.22, 0.24, 0.30, 1), unico="ctC"); filho(v, c); liso(c)
    for sx in (-1, 1):
        p = esfera(_id("ctP"), (0, 0, 0), 0.45, (0.22, 0.24, 0.30, 1), sub=3, unico="ctC"); filho(v, p); p.location = (sx * 0.85, 0, -0.35); liso(p)
    cz = caixa(_id("ctX"), (0, 0, 0), (0.18, 0.06, 0.5), ESCURO, unico="ctX"); filho(v, cz); cz.location = (-0.6, -0.22, 0.05)
    se = caixa(_id("ctSE"), (0, 0, 0), (0.24, 0.07, 0.18), AMARELO, unico="ctSE"); filho(v, se); se.location = (-0.8, -0.23, 0.05)
    BRILHO.append(mat(AMARELO, "ctSE"))
    for k, (dx, dz, cor) in enumerate(((0.6, 0.25, VERDE), (0.85, 0.05, VERMELHO), (0.6, -0.15, AZUL), (0.35, 0.05, ROSA))):
        b = cilindro(_id("ctB"), (0, 0, 0), 0.1, 0.06, cor, seg=16, unico="ctB" + str(cor[:3])); filho(v, b); b.location = (dx, -0.22, dz); b.rotation_euler = (math.radians(90), 0, 0)
    gat = []
    for sx in (-1, 1):
        g = caixa(_id("ctG"), (0, 0, 0), (0.6, 0.3, 0.16), LARANJA, unico="ctG"); filho(v, g); g.location = (sx * 0.65, 0, 0.53); liso(g); gat.append(g)
    BRILHO.append(mat(LARANJA, "ctG"))
    return v, se, gat[0], gat[1]

def apertar(ob, t, dz=-0.1, dur=0.12):
    z = ob.location.z
    key(ob, "location", t, (ob.location.x, ob.location.y, z)); key(ob, "location", t + dur, (ob.location.x, ob.location.y, z + dz))
    key(ob, "location", t + 2 * dur, (ob.location.x, ob.location.y, z))

def lojinha(nome, loc, s=1.0):
    """Lojinha de desenho: caixa + toldo listrado + vitrine com um fone."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("ljC"), (0, 0, 0), (2.0, 1.2, 1.7), (0.95, 0.92, 0.86, 1), unico="ljC"); filho(v, c); c.location = (0, 0, 0.85); liso(c)
    for k in range(5):
        tl = caixa(_id("ljT"), (0, 0, 0), (0.42, 0.5, 0.12), VERMELHO if k % 2 == 0 else BRANCO, unico="ljT" + str(k % 2)); filho(v, tl); tl.location = (-0.84 + k * 0.42, -0.75, 1.75); tl.rotation_euler = (math.radians(-20), 0, 0)
    vt = caixa(_id("ljV"), (0, 0, 0), (1.2, 0.04, 0.75), (0.75, 0.92, 1.0, 1), unico="ljV"); filho(v, vt); vt.location = (0, -0.61, 0.95)
    BRILHO.append(mat((0.75, 0.92, 1.0, 1), "ljV"))
    return v

def alto_falante(nome, loc, s=1.0, cor=CINZA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("afC"), (0, 0, 0), (0.35, 0.3, 0.45), cor, unico="afC" + str(cor[:3])); filho(v, c); liso(c)
    cn = cilindro(_id("afN"), (0, 0, 0), 0.22, 0.45, cor, seg=20, r2=0.55, unico="afC" + str(cor[:3])); filho(v, cn); cn.location = (0.35, 0, 0); cn.rotation_euler = (0, math.radians(90), 0)
    return v

def pedestal(nome, loc, cor=(0.96, 0.92, 0.85, 1)):
    p = caixa(nome, loc, (1.5, 1.0, 0.6), cor); liso(p); return p

# =====================================================================
# ZONA A (x = 0) — gancho: rádio de carro gigante + "22" + notas; "ATÉ SEM CARRO" (carrinho com X). CTA (bloco 6): RAP x COUNTRY

# ---------------------------------------------------------------- modelos novos desta cena (celular; genéricos, sem marca, SEM armas)
CORES_APP = [VERDE, AZUL, ROSA, LARANJA, ROXO, CIANO, AMARELO, VERMELHO, (0.35, 0.85, 0.75, 1)]
def celular_apps(nome, loc, s=1.0, n=9, tela=TELA):
    """Celular genérico (sem marca) com grade 3x3 de ícones de app coloridos na tela. Devolve (raiz, [ícones])."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("caC"), (0, 0, 0), (0.46, 0.06, 0.86), ESCURO, unico="caCorpo"); filho(v, c); liso(c)
    t = caixa(_id("caT"), (0, 0, 0), (0.40, 0.02, 0.74), tela, unico="caTela" + str(tela[:3])); filho(v, t); t.location = (0, -0.035, 0)
    BRILHO.append(mat(tela, "caTela" + str(tela[:3])))
    ics = []
    for k in range(n):
        i_ = caixa(_id("caI"), (0, 0, 0), (0.09, 0.02, 0.09), CORES_APP[k % 9], unico="caI" + str(k % 9)); filho(v, i_)
        i_.location = (-0.12 + (k % 3) * 0.12, -0.05, 0.22 - (k // 3) * 0.14); liso(i_); ics.append(i_)
        BRILHO.append(mat(CORES_APP[k % 9], "caI" + str(k % 9)))
    return v, ics

def balao(nome, loc, cor=VERDE, s=1.0, lado=1):
    """Balão de mensagem: caixa arredondada + rabinho + 3 risquinhos de texto."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("blB"), (0, 0, 0), (1.0, 0.12, 0.5), cor, unico="bl" + str(cor[:3])); filho(v, b); liso(b)
    r = cilindro(_id("blR"), (0, 0, 0), 0.12, 0.1, cor, seg=3, unico="bl" + str(cor[:3])); filho(v, r); r.location = (lado * 0.38, 0, -0.3); r.rotation_euler = (math.radians(90), 0, 0)
    for k in range(2):
        l = caixa(_id("blL"), (0, 0, 0), (0.7 - 0.25 * k, 0.03, 0.06), BRANCO, unico="blL"); filho(v, l); l.location = (-0.05 * k, -0.07, 0.08 - 0.16 * k)
    BRILHO.append(mat(cor, "bl" + str(cor[:3])))
    return v

def camera_foto(nome, loc, s=1.0):
    """Câmera de fotos genérica (corpo + lente + flash). Devolve (raiz, flash)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cfC"), (0, 0, 0), (1.2, 0.5, 0.75), (0.22, 0.24, 0.30, 1), unico="cfCorpo"); filho(v, c); liso(c)
    tp = caixa(_id("cfTp"), (0, 0, 0), (0.4, 0.4, 0.18), (0.22, 0.24, 0.30, 1), unico="cfCorpo"); filho(v, tp); tp.location = (-0.25, 0, 0.45)
    ln = cilindro(_id("cfL"), (0, 0, 0), 0.26, 0.3, PRATA, seg=24, unico="cfL"); filho(v, ln); ln.location = (0.05, -0.35, -0.02); ln.rotation_euler = (math.radians(90), 0, 0)
    vd = cilindro(_id("cfV"), (0, 0, 0), 0.18, 0.04, (0.25, 0.55, 0.95, 1), seg=24, unico="cfV"); filho(v, vd); vd.location = (0.05, -0.51, -0.02); vd.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat((0.25, 0.55, 0.95, 1), "cfV"))
    fl = caixa(_id("cfF"), (0, 0, 0), (0.22, 0.05, 0.12), (1.0, 0.97, 0.75, 1), unico="cfFlash"); filho(v, fl); fl.location = (0.4, -0.27, 0.25)
    BRILHO.append(mat((1.0, 0.97, 0.75, 1), "cfFlash"))
    return v, fl

def moldura(nome, loc, cor=AZUL, s=1.0):
    """Foto polaroide genérica: moldura branca + 'paisagem' de 2 cores (céu + morro)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("mdB"), (0, 0, 0), (0.7, 0.04, 0.8), BRANCO, unico="mdB"); filho(v, b)
    c = caixa(_id("mdC"), (0, 0, 0), (0.58, 0.02, 0.52), cor, unico="mdC" + str(cor[:3])); filho(v, c); c.location = (0, -0.03, 0.07)
    m = esfera(_id("mdM"), (0, 0, 0), 0.2, VERDE, sub=2, unico="mdM"); filho(v, m); m.location = (0.08, -0.04, -0.12); m.scale = (1.4, 0.1, 0.7)
    sol = esfera(_id("mdS"), (0, 0, 0), 0.07, AMARELO, sub=2, unico="mdS"); filho(v, sol); sol.location = (-0.17, -0.045, 0.2); sol.scale = (1, 0.2, 1)
    BRILHO.append(mat(cor, "mdC" + str(cor[:3])))
    return v

def pino(nome, loc, s=1.0, cor=(0.25, 0.95, 1.0, 1)):
    """Pino de mapa genérico (bola + cone para baixo)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("pnB"), (0, 0, 0), 0.25, cor, sub=3, unico="pn" + str(cor[:3])); filho(v, b); b.location = (0, 0, 0.45); liso(b)
    c = cilindro(_id("pnC"), (0, 0, 0), 0.18, 0.4, cor, seg=16, r2=0.0, unico="pn" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.2); c.rotation_euler = (math.radians(180), 0, 0)
    w = esfera(_id("pnW"), (0, 0, 0), 0.1, BRANCO, sub=2, unico="pnW"); filho(v, w); w.location = (0, -0.2, 0.47)
    BRILHO.append(mat(cor, "pn" + str(cor[:3])))
    return v

def casinha(nome, loc, cor=(0.98, 0.80, 0.55, 1), s=1.0):
    """Casinha genérica com porta de garagem listrada."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("csC"), (0, 0, 0), (1.6, 1.0, 1.0), cor, unico="csC" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.5); liso(c)
    t = cilindro(_id("csT"), (0, 0, 0), 0.62, 1.1, VERMELHO, seg=3, unico="csT"); filho(v, t); t.location = (0, 0, 1.25); t.rotation_euler = (math.radians(90), math.radians(90), 0); t.scale = (1.0, 1.5, 1.0)
    for k in range(4):
        g = caixa(_id("csG"), (0, 0, 0), (0.8, 0.04, 0.13), PRATA if k % 2 == 0 else CINZA_B, unico="csG" + str(k % 2)); filho(v, g); g.location = (0.25, -0.52, 0.12 + k * 0.15)
    p = caixa(_id("csP"), (0, 0, 0), (0.3, 0.04, 0.55), (0.55, 0.35, 0.20, 1), unico="csP"); filho(v, p); p.location = (-0.5, -0.52, 0.3)
    return v

def ponteiro_gira(pv, t0, t1, voltas_por_s=0.5):
    t = t0; k = 0
    while t <= t1 + 0.01:
        key(pv, "rotation_euler", t, (0, math.radians(360 * voltas_por_s * (t - t0)), 0), interp="LINEAR"); t += 0.25

def rota(nome, pontos, t0, t1, cor=ROSA, larg=0.16):
    """Linha de rota (segmentos que aparecem em sequência entre os pontos)."""
    obs = []; n = len(pontos) - 1
    for k in range(n):
        (x0, z0), (x1, z1) = pontos[k], pontos[k + 1]
        cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; L = math.hypot(x1 - x0, z1 - z0)
        sgm = caixa(_id(nome), (cx, 1.05, cz), (L + larg, 0.06, larg), cor, unico="rota" + str(cor[:3]))
        sgm.rotation_euler = (0, -math.atan2(z1 - z0, x1 - x0), 0)
        tt = t0 + (t1 - t0) * k / n; visivel(sgm, tt); pop(sgm, tt, 1.0); obs.append(sgm)
    BRILHO.append(mat(cor, "rota" + str(cor[:3])))
    return obs

# =====================================================================
# ZONA A (x = 0) — gancho: celular gigante com ícones saltando + "+10 APPS"; botão POSTAR com X. CTA (bloco 6): SELFIE x MENSAGEM
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.42, 0.40, 0.70, 1), (0.32, 0.30, 0.58, 1), (0.22, 0.20, 0.42, 1))
tde = T(0, "dez"); tap = T(0, "apps"); tma = T(0, "Mas"); tre = T(0, "rede"); tpo = T(0, "postar"); tco = T(0, "Como")
ceA, icA = celular_apps("celA", (X + 1.6, 1.3, 1.75), 2.6); visivel(ceA, 0.0, t1 + 0.3); pop(ceA, 0.05, 2.6)
for k, ic in enumerate(icA):
    pop(ic, 0.12 + 0.07 * k, 1.0)
l10 = texto3d("l10", "+10 APPS", (X + 1.6, 1.2, 3.45), 0.42, AMARELO, 0.12); visivel(l10, 0.0, tma - 0.1); pop(l10, 0.1, 1.0)
# ícones que "saltam" para fora do celular (movimento no 1º segundo)
for k, (dx, dz) in enumerate(((-1.3, 0.9), (1.4, 0.7), (-1.1, -0.4), (1.3, -0.5))):
    ic = caixa(_id("icSalto"), (X + 1.6, 1.15, 1.9), (0.32, 0.08, 0.32), CORES_APP[k], unico="icS" + str(k)); liso(ic)
    BRILHO.append(mat(CORES_APP[k], "icS" + str(k)))
    visivel(ic, 0.0, tma - 0.1); key(ic, "location", 0.05 + 0.08 * k, (X + 1.6, 1.15, 1.9)); key(ic, "location", 0.6 + 0.08 * k, (X + 1.6 + dx, 1.1, 1.9 + dz))
plA = placa("postarA", (X + 1.6, 1.0, 2.75), 1.5, 0.45, AZUL, ESCURO); visivel(plA, tma - 0.1, t1 + 0.3); pop(plA, tma - 0.1, 1.0)
BRILHO.append(mat(AZUL, "plC" + str(AZUL[:3])))
lpA = texto3d("lPostar", "POSTAR", (X + 1.6, 0.9, 2.75), 0.24, BRANCO, 0.04); visivel(lpA, tma - 0.1, t1 + 0.3); pop(lpA, tma - 0.1, 1.0)
xA = xis("xisA", (X + 1.6, 0.8, 2.75), 1.0); visivel(xA, tpo - 0.1, t1 + 0.3); pop(xA, tpo - 0.1, 1.0)
lnA = texto3d("lNaoPosta", "NÃO PODE POSTAR", (X + 1.5, 1.2, 3.45), 0.26, VERMELHO, 0.08); visivel(lnA, tma - 0.1, tco - 0.1); pop(lnA, tma - 0.1, 1.0)
iqA = interroga("iqA", (X + 1.5, 1.3, 3.5), 0.35, AMARELO); visivel(iqA, tco - 0.1, t1 + 0.3); pop(iqA, tco - 0.1, 1.0)
# CTA (bloco 6)
t6 = S[6][0]; tse = T(6, "serve"); tex = T(6, "exibir"); tvc = T(6, "você"); tsf = T(6, "selfie"); tms = T(6, "mensagem"); ts2 = T(6, "selfie", 1); tm2 = T(6, "mensagem", 1)
ceC, icC = celular_apps("celC", (X + 1.6, 1.3, 1.6), 2.0); visivel(ceC, t6 - 0.3, tvc - 0.1); pop(ceC, t6 - 0.2, 2.0)
lsC = texto3d("lServe", "SERVE PARA TUDO", (X + 1.5, 1.2, 3.45), 0.26, AMARELO, 0.08); visivel(lsC, t6 - 0.3, tex - 0.1); pop(lsC, tse - 0.2, 1.0)
leC = texto3d("lExibir", "MENOS SE EXIBIR", (X + 1.5, 1.2, 3.45), 0.26, VERMELHO, 0.08); visivel(leC, tex - 0.1, tvc - 0.1); pop(leC, tex - 0.1, 1.0)
xC = xis("xisC", (X + 2.7, 1.1, 2.2), 0.8); visivel(xC, tex - 0.1, tvc - 0.1); pop(xC, tex - 0.1, 1.0)
peC1 = pedestal("pedC1", (X + 0.45, 1.5, 0.3)); visivel(peC1, tvc - 0.1)
peC2 = pedestal("pedC2", (X + 2.55, 1.5, 0.3)); visivel(peC2, tvc - 0.1)
cfC, flC = camera_foto("camC", (X + 0.45, 1.3, 1.15), 0.9); visivel(cfC, tvc - 0.1); pop(cfC, tsf - 0.2, 0.9)
piscar(flC, ts2 - 0.1, FIM, 0.5)
bC = balao("balaoC", (X + 2.55, 1.3, 1.2), VERDE, 1.0); visivel(bC, tvc - 0.1); pop(bC, tms - 0.2, 1.0)
lgC = texto3d("lSelfie", "SELFIE", (X + 0.45, 1.2, 2.45), 0.28, CIANO, 0.08); visivel(lgC, tvc - 0.1); pop(lgC, tsf - 0.25, 1.0)
lmC = texto3d("lMensagem", "MENSAGEM", (X + 2.55, 1.2, 2.45), 0.24, VERDE, 0.08); visivel(lmC, tvc - 0.1); pop(lmC, tms - 0.25, 1.0)
iqC = interroga("iqCTA", (X + 1.5, 1.3, 3.35), 0.35, AMARELO); visivel(iqC, tvc - 0.1); pop(iqC, tvc, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t6 - 0.3, FIM)
acenar(px, 0.05, 1.0); apontar(px, tap - 0.2, 0.9, "D", 50); espanto(px, tpo - 0.1, 1.0); pensar(px, tco, 1.0)
comemorar(px, tse - 0.2, 1.0); apontar(px, ts2 - 0.2, 1.0, "D", 30); apontar(px, tm2 - 0.2, 1.0, "D", 20)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tma, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t6, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t6 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: a câmera. Câmera com flash, setas frente/trás, Pixel faz selfie; fotos voam para a GALERIA (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.40, 0.62, 0.80, 1), (0.30, 0.50, 0.68, 1), (0.20, 0.30, 0.50, 1))
tpc = T(1, "Peça"); tte = T(1, "Tem"); tfr = T(1, "frente"); ttr = T(1, "trás"); tsf = T(1, "selfie"); tft = T(1, "fotos"); tga = T(1, "galeria")
tP1 = texto3d("tPeca1", "PEÇA 1: A CÂMERA", (X + 1.3, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
cfB, flB = camera_foto("camB", (X + 1.7, 1.3, 1.7), 1.3); visivel(cfB, t0 - 0.3, tft - 0.1); pop(cfB, t0, 1.3)
sF = seta_h("setaFrente", (X + 0.9, 1.1, 2.6), False, VERDE); visivel(sF, tfr - 0.15, tft - 0.1); pop(sF, tfr - 0.15, 1.0)
sT = seta_h("setaTras", (X + 2.5, 1.1, 2.6), True, LARANJA); visivel(sT, ttr - 0.15, tft - 0.1); pop(sT, ttr - 0.15, 1.0)
lfB = texto3d("lFrenteTras", "FRENTE E TRÁS", (X + 1.5, 1.2, 3.45), 0.26, BRANCO, 0.08); visivel(lfB, tte - 0.1, tsf - 0.1); pop(lfB, tte - 0.1, 1.0)
lsB = texto3d("lSelfie", "SELFIE!", (X + 1.5, 1.2, 3.45), 0.32, CIANO, 0.1); visivel(lsB, tsf - 0.15, tft - 0.1); pop(lsB, tsf - 0.15, 1.0)
piscar(flB, tsf - 0.05, tsf + 0.6, 0.25)
glB = placa("galeriaB", (X + 1.7, 1.6, 1.9), 2.6, 1.9, (0.92, 0.94, 0.98, 1), ESCURO); visivel(glB, tft - 0.15); pop(glB, tft - 0.15, 1.0)
for k, cor in enumerate((AZUL, ROSA, LARANJA, ROXO)):
    md = moldura(_id("fotoB"), (X + 1.7, 1.2, 1.6), cor, 0.75)
    alvo_ = (X + 1.1 + (k % 2) * 1.2, 1.45, 2.35 - (k // 2) * 0.95)
    visivel(md, tft - 0.1 + 0.15 * k); key(md, "location", tft - 0.1 + 0.15 * k, (X + 2.4, 1.0, 0.8)); key(md, "location", tft + 0.35 + 0.15 * k, alvo_)
lgB = texto3d("lGaleria", "GALERIA", (X + 1.5, 1.2, 3.45), 0.3, VERDE, 0.08); visivel(lgB, tga - 0.15); pop(lgB, tga - 0.15, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tpc, 1.0); apontar(pxB, tfr - 0.2, 0.9, "D", 50); acenar(pxB, tsf - 0.25, 1.0); comemorar(pxB, tga - 0.2, 1.0)
plano(t0, (CX + 0.3, 1.8), "geral", altura=2.35); plano(tsf, (CX + 0.35, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: as mensagens. Celular com balões subindo (WHATUP); coração da Lucia que racha (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.85, 0.55, 0.62, 1), (0.72, 0.42, 0.50, 1), (0.36, 0.22, 0.36, 1))
tpc = T(2, "Peça"); tme = T(2, "mensagens"); tap = T(2, "app"); tlu = T(2, "Lucia"); tpe = T(2, "pesa"); tig = T(2, "ignorar"); tpi = T(2, "piora"); trl = T(2, "relação")
tP2 = texto3d("tPeca2", "PEÇA 2: AS MENSAGENS", (X + 1.3, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
ceCm, _ = celular_apps("celCm", (X + 1.0, 1.3, 1.5), 2.0, 4, (0.20, 0.55, 0.35, 1)); visivel(ceCm, t0 - 0.3, tlu - 0.1); pop(ceCm, t0, 2.0)
for k, (cor, lado) in enumerate(((VERDE, 1), (BRANCO, -1), (VERDE, 1))):
    b = balao(_id("balaoC"), (X + 2.3, 1.2, 0.9), cor if cor != BRANCO else (0.85, 0.88, 0.95, 1), 0.75, lado)
    ta = tme - 0.1 + 0.35 * k
    visivel(b, ta, tlu - 0.1); key(b, "location", ta, (X + 2.3, 1.2, 0.9)); key(b, "location", ta + 0.4, (X + 2.4 - 0.2 * lado, 1.2, 1.3 + 0.7 * k))
lwC = texto3d("lWhatUp", "APP WHATUP", (X + 1.5, 1.2, 3.45), 0.28, VERDE, 0.08); visivel(lwC, tap - 0.15, tlu - 0.1); pop(lwC, tap - 0.15, 1.0)
lmC = texto3d("lMensagens", "MENSAGENS", (X + 1.5, 1.2, 3.45), 0.28, BRANCO, 0.08); visivel(lmC, tme - 0.15, tap - 0.15); pop(lmC, tme - 0.15, 1.0)
# coração da relação: inteiro no "Lucia", racha no "ignorar"/"piora"
ccE = coracao("coracaoE", (X + 1.65, 1.2, 1.9), 2.2, ROSA); visivel(ccE, tlu - 0.15, t1 + 0.3); pop(ccE, tlu - 0.15, 2.2)
key(ccE, "location", tpi - 0.05, (X + 1.65, 1.2, 1.9)); key(ccE, "location", tpi + 0.3, (X + 1.15, 1.2, 1.75))
key(ccE, "rotation_euler", tpi - 0.05, (0, 0, 0)); key(ccE, "rotation_euler", tpi + 0.3, (0, math.radians(18), 0))
bl2 = balao("balaoIgnorado", (X + 2.7, 1.2, 2.6), (0.85, 0.88, 0.95, 1), 0.6, -1); visivel(bl2, tig - 0.15, t1 + 0.3); pop(bl2, tig - 0.15, 0.6)
xC2 = xis("xisC2", (X + 2.7, 1.0, 2.6), 0.6); visivel(xC2, tig + 0.1, t1 + 0.3); pop(xC2, tig + 0.1, 1.0)
sbC = seta3d("setaPiora", 1.0, VERMELHO); sbC.location = (X + 2.4, 1.1, 1.6); sbC.rotation_euler = (0, math.radians(180), 0); BRILHO.append(sbC.data.materials[0])
visivel(sbC, tpi - 0.1, t1 + 0.3); pop(sbC, tpi - 0.1, 1.0)
lrC = texto3d("lRelacao", "A RELAÇÃO PIORA", (X + 1.5, 1.2, 3.45), 0.24, ROSA, 0.08); visivel(lrC, tig - 0.15, t1 + 0.3); pop(lrC, tig - 0.15, 1.0)
llC = texto3d("lLucia", "LUCIA", (X + 1.5, 1.2, 3.45), 0.3, ROSA, 0.08); visivel(llC, tlu - 0.15, tig - 0.15); pop(llC, tlu - 0.15, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tpc, 1.0); apontar(pxC, tap - 0.2, 1.0, "D", 40); espanto(pxC, tpi - 0.1, 1.0)
plano(t0, (CX + 0.3, 1.8), "geral", altura=2.35); plano(tlu, (CX + 0.35, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o que desbloqueia. Cadeados que abrem: cofrinho (banco), carro amarelo (carona), carro que chega (entrega),
# casinha com garagem (imóveis) (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.55, 0.55, 0.62, 1), (0.42, 0.42, 0.50, 1), (0.25, 0.26, 0.34, 1))
tpc = T(3, "Peça"); tde = T(3, "desbloqueia"); thi = T(3, "história"); tba = T(3, "banco"); tca = T(3, "carona"); tma = T(3, "mapa"); ten = T(3, "entrega"); tim = T(3, "imóveis"); tga = T(3, "garagem")
tP3 = texto3d("tPeca3", "PEÇA 3: O QUE DESBLOQUEIA", (X + 1.3, 1.3, ZT), 0.19, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
ceD, _ = celular_apps("celD", (X + 1.6, 1.3, 1.7), 2.2, 9); visivel(ceD, t0 - 0.3, tba - 0.1); pop(ceD, t0, 2.2)
for k in range(3):
    cd = cadeado(_id("cadD"), (X + 0.6 + k * 1.0, 1.0, 2.75), 0.7); visivel(cd, tde - 0.15 + 0.1 * k, thi + 0.6); pop(cd, tde - 0.15 + 0.1 * k, 0.7)
    key(cd, "location", thi + 0.2, (X + 0.6 + k * 1.0, 1.0, 2.75)); key(cd, "location", thi + 0.6, (X + 0.6 + k * 1.0, 1.0, 4.2))
lnD = texto3d("lAppsNovos", "APPS NOVOS", (X + 1.5, 1.2, 3.45), 0.28, VERDE, 0.08); visivel(lnD, thi - 0.1, tba - 0.1); pop(lnD, thi - 0.1, 1.0)
pqD = cofrinho("cofrinhoD", (X + 1.7, 1.3, 0.3), 1.4); visivel(pqD, tba - 0.15, tca - 0.1); pop(pqD, tba - 0.15, 1.4)
for k in range(3):
    mo = moeda(_id("moedaD"), (X + 1.7, 1.25, 2.7), 1.0); visivel(mo, tba + 0.1 * k, tca - 0.1)
    key(mo, "location", tba + 0.1 * k, (X + 1.7 + 0.3 * (k - 1), 1.25, 2.8)); key(mo, "location", tba + 0.5 + 0.1 * k, (X + 1.7, 1.25, 1.75))
lbD = texto3d("lBanco", "BANCO", (X + 1.5, 1.2, 3.45), 0.3, ROSA, 0.08); visivel(lbD, tba - 0.15, tca - 0.1); pop(lbD, tba - 0.15, 1.0)
cyD = carrinho("caronaD", (X + 1.7, 1.4, 0.0), AMARELO, 1.1); visivel(cyD, tca - 0.15, ten - 0.1); pop(cyD, tca - 0.15, 1.1)
key(cyD, "location", tca + 0.4, (X + 1.7, 1.4, 0.0)); key(cyD, "location", ten - 0.1, (X + 3.2, 1.4, 0.0))
pnD = pino("pinoD", (X + 2.9, 1.2, 1.6), 0.9); visivel(pnD, tma - 0.2, ten - 0.1); pop(pnD, tma - 0.2, 0.9)
lcD = texto3d("lCarona", "CARONA PELO MAPA", (X + 1.5, 1.2, 3.45), 0.24, AMARELO, 0.08); visivel(lcD, tca - 0.15, ten - 0.1); pop(lcD, tca - 0.15, 1.0)
crD = carrinho("entregaD", (X + 4.6, 1.4, 0.0), VERMELHO, 1.1); visivel(crD, ten - 0.15, tim - 0.1)
key(crD, "location", ten - 0.15, (X + 4.6, 1.4, 0.0)); key(crD, "location", ten + 0.6, (X + 1.9, 1.4, 0.0))
key(crD, "rotation_euler", ten - 0.15, (0, 0, math.radians(180)))
peD = pino("pinoVoceD", (X + 1.4, 1.2, 1.4), 0.8, VERDE); visivel(peD, ten - 0.1, tim - 0.1); pop(peD, ten - 0.1, 0.8)
leD = texto3d("lEntrega", "ENTREGA O SEU CARRO", (X + 1.5, 1.2, 3.45), 0.22, LARANJA, 0.08); visivel(leD, ten - 0.15, tim - 0.1); pop(leD, ten - 0.15, 1.0)
csD = casinha("casaD", (X + 1.8, 1.5, 0.0), (0.98, 0.80, 0.55, 1), 1.3); visivel(csD, tim - 0.15); pop(csD, tim - 0.15, 1.3)
ckD = check("ckD", (X + 3.0, 1.1, 2.3), 0.8); visivel(ckD, tga - 0.2); pop(ckD, tga - 0.2, 0.8)
liD = texto3d("lImoveis", "IMÓVEIS: GARAGEM", (X + 1.5, 1.2, 3.45), 0.24, CIANO, 0.08); visivel(liD, tim - 0.15); pop(liD, tim - 0.15, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); espanto(pxD, thi - 0.1, 1.0); apontar(pxD, tba - 0.2, 0.9, "D", 30); apontar(pxD, tca - 0.2, 0.9, "D", 20)
acenar(pxD, ten - 0.2, 1.0); comemorar(pxD, tga - 0.3, 1.0)
plano(t0, (CX + 0.3, 1.8), "geral", altura=2.35); plano(tba, (CX + 0.35, 1.8), "geral", altura=2.4); plano(ten, (CX + 0.4, 1.8), "geral", altura=2.4)
plano(t1 - 0.05, (CX + 0.35, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: o GPS. Celular com "?" e X ("não fica no celular"); mapa em pé com linha ROSA até o pino (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.95, 0.78, 0.45, 1), (0.82, 0.62, 0.30, 1), (0.40, 0.30, 0.45, 1))
tpc = T(4, "Peça"); tgp = T(4, "GPS"); tpg = T(4, "Pegadinha"); tce = T(4, "celular"); tvc = T(4, "Você"); tde = T(4, "destino"); tli = T(4, "linha"); tro = T(4, "rosa"); tmi = T(4, "minimapa")
tP4 = texto3d("tPeca4", "PEÇA 4: O GPS", (X + 1.3, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
ceE, _ = celular_apps("celE", (X + 1.6, 1.3, 1.7), 2.2, 6); visivel(ceE, t0 - 0.3, tvc - 0.1); pop(ceE, t0, 2.2)
lgE = lupa("lupaE", (X + 2.6, 1.0, 2.1), 1.0); visivel(lgE, tgp - 0.1, tvc - 0.1); pop(lgE, tgp - 0.1, 1.0)
iqE = interroga("iqE", (X + 1.6, 0.95, 1.75), 0.5, AMARELO); visivel(iqE, tpg - 0.15, tvc - 0.1); pop(iqE, tpg - 0.15, 1.0)
xE = xis("xisE", (X + 1.6, 0.85, 1.75), 1.4); visivel(xE, tce - 0.1, tvc - 0.1); pop(xE, tce - 0.1, 1.0)
lpE = texto3d("lPegadinha", "NÃO FICA NO CELULAR", (X + 1.5, 1.2, 3.45), 0.22, VERMELHO, 0.08); visivel(lpE, tpg - 0.15, tvc - 0.1); pop(lpE, tpg - 0.15, 1.0)
mpE = placa("mapaE", (X + 1.7, 1.3, 1.65), 3.0, 2.1, (0.45, 0.78, 0.45, 1), (0.95, 0.92, 0.80, 1)); visivel(mpE, tvc - 0.15); pop(mpE, tvc - 0.15, 1.0)
for k, (cx_, cz_, w_, h_) in enumerate(((0.0, 0.0, 3.0, 0.14), (-0.6, 0.0, 0.14, 2.1), (0.7, 0.0, 0.14, 2.1))):
    rd = caixa(_id("ruaE"), (X + 1.7 + cx_, 1.18, 1.65 + cz_), (w_, 0.04, h_), (0.95, 0.95, 0.95, 1), unico="ruaE"); visivel(rd, tvc - 0.15); pop(rd, tvc - 0.1, 1.0)
lagoE = esfera("lagoE", (X + 2.6, 1.2, 2.25), 0.35, (0.35, 0.70, 0.98, 1), sub=2); lagoE.scale = (1.3, 0.1, 0.8); visivel(lagoE, tvc - 0.15)
pnE = pino("pinoE", (X + 2.4, 1.0, 2.1), 0.8, CIANO); visivel(pnE, tde - 0.15); pop(pnE, tde - 0.15, 0.8)
voE = esfera("voceE", (X + 0.6, 1.0, 1.0), 0.16, AMARELO, sub=2); BRILHO.append(voE.data.materials[0]); visivel(voE, tvc - 0.1); pop(voE, tvc - 0.1, 1.0)
rota("rotaE", [(X + 0.6, 1.0), (X + 1.1, 1.0), (X + 1.1, 1.65), (X + 2.4, 1.65), (X + 2.4, 2.1)], tli - 0.1, tmi, ROSA, 0.14)
lmE = texto3d("lNoMapa", "MARCA NO MAPA", (X + 1.5, 1.2, 3.45), 0.26, BRANCO, 0.08); visivel(lmE, tvc - 0.15, tli - 0.15); pop(lmE, tvc - 0.15, 1.0)
lrE = texto3d("lLinhaRosa", "LINHA ROSA", (X + 1.5, 1.2, 3.45), 0.3, ROSA, 0.08); visivel(lrE, tli - 0.15); pop(lrE, tli - 0.15, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, tgp - 0.1, 1.0); espanto(pxE, tce - 0.2, 1.0); apontar(pxE, tde - 0.2, 1.0, "D", 40); comemorar(pxE, tmi - 0.3, 1.0)
plano(t0, (CX + 0.3, 1.8), "geral", altura=2.35); plano(tvc, (CX + 0.35, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.35, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — a virada: relógio que não para (NÃO PAUSA); celular com corações e balão de comentário (VER, CURTIR, COMENTAR);
# botão POSTAR com X + "FUGITIVOS" (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.75, 0.55, 1), (0.42, 0.60, 0.42, 1), (0.25, 0.35, 0.40, 1))
tvi = T(5, "virada"); tce = T(5, "celular"); tpa = T(5, "pausa"); tre = T(5, "rede"); tve = T(5, "ver"); tcu = T(5, "curtir"); tcm = T(5, "comentar"); tja = T(5, "Jason"); tpo = T(5, "postam"); tfu = T(5, "fugitivos")
lvF = texto3d("lVirada", "A VIRADA", (X + 1.3, 1.3, ZT), 0.28, VERDE, 0.08); visivel(lvF, t0 - 0.3); pop(lvF, tvi - 0.15, 1.0)
rlF, ptF = relogio("relogioF", (X + 2.2, 1.2, 2.0), 1.6); visivel(rlF, tce - 0.15, tre - 0.1); pop(rlF, tce - 0.15, 1.6)
ponteiro_gira(ptF, tce - 0.15, tre, 0.8)
cfF, _ = celular_apps("celPausaF", (X + 0.9, 1.3, 1.6), 1.6, 9); visivel(cfF, tce - 0.15, tre - 0.1); pop(cfF, tce - 0.15, 1.6)
lpF = texto3d("lNaoPausa", "NÃO PAUSA O JOGO", (X + 1.5, 1.2, 3.45), 0.24, VERMELHO, 0.08); visivel(lpF, tpa - 0.2, tre - 0.1); pop(lpF, tpa - 0.2, 1.0)
csF, _ = celular_apps("celSnapF", (X + 1.6, 1.3, 1.7), 2.3, 3, (0.95, 0.45, 0.70, 1)); visivel(csF, tre - 0.15); pop(csF, tre - 0.15, 2.3)
olF = olho("olhoF", (X + 0.6, 1.1, 2.4), 0.8); visivel(olF, tve - 0.15); pop(olF, tve - 0.15, 0.8)
ccF = coracao("coracaoF", (X + 2.7, 1.1, 2.4), 1.2, VERMELHO); visivel(ccF, tcu - 0.15); pop(ccF, tcu - 0.15, 1.2)
bcF = balao("comentarioF", (X + 2.75, 1.1, 1.15), AZUL, 0.7, -1); visivel(bcF, tcm - 0.15); pop(bcF, tcm - 0.15, 0.7)
lsF = texto3d("lVerCurtir", "VER · CURTIR · COMENTAR", (X + 1.5, 1.2, 3.45), 0.19, CIANO, 0.06); visivel(lsF, tve - 0.15, tja - 0.15); pop(lsF, tve - 0.15, 1.0)
lsn = texto3d("lSnap", "REDE SOCIAL", (X + 1.5, 1.2, 3.45), 0.28, ROSA, 0.08); visivel(lsn, tre - 0.15, tve - 0.15); pop(lsn, tre - 0.15, 1.0)
ppF = placa("postarF", (X + 1.6, 0.95, 0.75), 1.5, 0.45, AZUL, ESCURO); visivel(ppF, tja - 0.15); pop(ppF, tja - 0.15, 1.0)
lppF = texto3d("lPostarF", "POSTAR", (X + 1.6, 0.85, 0.75), 0.24, BRANCO, 0.04); visivel(lppF, tja - 0.15); pop(lppF, tja - 0.15, 1.0)
xF = xis("xisF", (X + 1.6, 0.75, 0.75), 1.0); visivel(xF, tpo - 0.1); pop(xF, tpo - 0.1, 1.0)
lfF = texto3d("lFugitivos", "SÃO FUGITIVOS", (X + 1.5, 1.2, 3.45), 0.28, AMARELO, 0.08); visivel(lfF, tja - 0.15); pop(lfF, tfu - 0.3, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
espanto(pxF, tvi - 0.2, 1.0); apontar(pxF, tpa - 0.2, 1.0, "D", 40); apontar(pxF, tcu - 0.2, 1.0, "D", 30); pensar(pxF, tpo - 0.1, 1.2)
plano(t0, (CX + 0.3, 1.8), "geral", altura=2.35); plano(tre, (CX + 0.35, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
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




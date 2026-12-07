"""Série 2 — 'Por que um jogo novo custa R$ 350 no Brasil?' (lote semanal 06/12, vídeo 20; post 13/12 15:30; estilo C cartoon,
mascote Pixel, visual nível 2; formato PIXEL EM TELA INTEIRA, sem tela dividida e sem imagem oficial, no padrão do vídeo do
Fortnite — ver serie-games/producao/2026-12-13_preco-jogo/status.md).
Mecanismo em objetos GENÉRICOS (caixa de jogo sem nome nem arte, disco liso, etiqueta de preço, notas verdes sem país, moedas
lisas, balança, globo, quadro de tabela, carimbos "II/IPI/ICMS", mapa de blocos, fábrica/caminhão/depósito/loja de brinquedo,
pizza de fatias, prédio "EDITORA", monitores, megafone; NENHUMA capa, logotipo, console de marca ou arte de jogo; sem armas,
sem aposta, sem pirataria): caixa + etiqueta "R$ 350" → "SONY: R$ 400" → "?" → "4 PEÇAS" · balança nota x moedas "US$ 70",
"ALGUNS: US$ 80", "x 5,70", "= QUASE R$ 400" · globo + tabela por país, "R$ 349,90 = US$ 61", "DESCONTO", calendário
"OUT 2025" → "R$ 399,90", "POR CAUSA DA MOEDA" · disco importado + carimbos, mapa "ATÉ 25%", cadeia fábrica → loja ·
pizzas "ATÉ 30%" e "12%", editora (estúdio + marketing) · CTA "DÓLAR · TABELA · IMPOSTO · LOJA", LANÇAMENTO x PROMOÇÃO.
Base: cena_roblox_criadores.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_preco_jogo.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(1312)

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

# ---------------------------------------------------------------- modelos novos desta cena (cubos genéricos de desenho; sem bloco,
# personagem, mob ou logotipo do Minecraft; sem armas)
GRAMA = (0.36, 0.78, 0.30, 1); TERRA = (0.62, 0.42, 0.24, 1); PEDRA = (0.58, 0.60, 0.64, 1); NEVE = (0.96, 0.97, 1.0, 1)
AGUA = (0.18, 0.55, 0.95, 1)

def bloco(nome, loc, s=0.32, topo=GRAMA, lado=TERRA):
    """Cubo de desenho com 'tampa' colorida (genérico)."""
    v = vazio(nome, loc)
    c = caixa(_id("blC"), (0, 0, 0), (s, s, s * 0.82), lado, unico="blC" + str(lado[:3])); filho(v, c); c.location = (0, 0, s * 0.41)
    t = caixa(_id("blT"), (0, 0, 0), (s * 1.02, s * 1.02, s * 0.2), topo, unico="blT" + str(topo[:3])); filho(v, t); t.location = (0, 0, s * 0.9)
    return v

def coluna(nome, loc, n, s=0.32, topo=GRAMA, lado=TERRA):
    v = vazio(nome, loc)
    for k in range(n):
        b = bloco(_id("colB"), (0, 0, 0), s, topo if k == n - 1 else lado, lado); filho(v, b); b.location = (0, 0, k * s)
    return v

def morro(nome, X, y, alturas, s=0.32, t_ini=None, passo=0.05, topo=GRAMA, lado=TERRA, z0=0.0):
    obs = []
    for i, h in enumerate(alturas):
        c = coluna(_id(nome), (X + i * s, y, z0), h, s, NEVE if (topo == GRAMA and h >= 7) else topo, PEDRA if (lado == TERRA and h >= 6) else lado)
        obs.append(c)
        if t_ini is not None: pop(c, t_ini + passo * i, 1.0)
    return obs

def semente(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("smC"), (0, 0, 0), 0.3, OURO, sub=3, unico="smC"); filho(v, c); c.scale = (0.8, 0.6, 1.15); liso(c)
    b = caixa(_id("smB"), (0, 0, 0), (0.06, 0.04, 0.42), (0.85, 0.55, 0.10, 1), unico="smB"); filho(v, b); b.location = (0, -0.17, 0)
    fo = caixa(_id("smF"), (0, 0, 0), (0.28, 0.05, 0.12), FOLHA, unico="smF"); filho(v, fo); fo.location = (0.12, 0, 0.42); fo.rotation_euler = (0, math.radians(-30), 0)
    BRILHO.append(mat(OURO, "smC"))
    return v

def globo(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    g = esfera(_id("glG"), (0, 0, 0), 0.5, (0.20, 0.50, 0.95, 1), sub=3, unico="glG"); filho(v, g); liso(g)
    for dx, dz, r in ((-0.18, 0.15, 0.2), (0.2, -0.1, 0.17), (0.05, 0.3, 0.12)):
        c = esfera(_id("glC"), (0, 0, 0), r, (0.25, 0.75, 0.35, 1), sub=2, unico="glC"); filho(v, c); c.location = (dx, -0.38, dz); c.scale = (1.2, 0.35, 0.9)
    return v

def termometro(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    t = cilindro(_id("tmT"), (0, 0, 0), 0.09, 0.9, BRANCO, seg=12, unico="tmT"); filho(v, t); t.location = (0, 0, 0.55)
    r = cilindro(_id("tmR"), (0, 0, 0), 0.05, 0.6, VERMELHO, seg=10, unico="tmR"); filho(v, r); r.location = (0, -0.05, 0.4)
    b = esfera(_id("tmB"), (0, 0, 0), 0.16, VERMELHO, sub=2, unico="tmR"); filho(v, b); b.location = (0, 0, 0.05)
    BRILHO.append(mat(VERMELHO, "tmR"))
    return v

def gota(nome, loc, s=1.0, cor=AZUL):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("gtB"), (0, 0, 0), 0.25, cor, sub=3, unico="gt" + str(cor[:3])); filho(v, b); b.location = (0, 0, 0.25); liso(b)
    p = cilindro(_id("gtP"), (0, 0, 0), 0.22, 0.3, cor, seg=16, r2=0.0, unico="gt" + str(cor[:3])); filho(v, p); p.location = (0, 0, 0.5)
    return v

def onda(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(5):
        b = caixa(_id("ondB"), (0, 0, 0), (0.2, 0.08, 0.14), CIANO, unico="ondB"); filho(v, b)
        b.location = (k * 0.18 - 0.36, 0, 0.12 * math.sin(k * 1.4)); b.rotation_euler = (0, math.radians(-40 * math.cos(k * 1.4)), 0)
    BRILHO.append(mat(CIANO, "ondB"))
    return v

def parede_borda(nome, loc, larg=1.4, alt=2.6, n=7):
    """Parede listrada de 'fim do mapa' (listras diagonais roxo/escuro, genérica)."""
    v = vazio(nome, loc)
    for k in range(n):
        c = caixa(_id("pbL"), (0, 0, 0), (larg / n, 0.1, alt), ROXO if k % 2 == 0 else ESCURO, unico="pb" + str(k % 2)); filho(v, c)
        c.location = (-larg / 2 + (k + 0.5) * larg / n, 0, alt / 2)
    BRILHO.append(mat(ROXO, "pb0"))
    return v


# ---------------------------------------------------------------- modelos novos desta cena (genéricos; sem nada do Fortnite; sem armas)
CINZA_I = (0.62, 0.64, 0.68, 1); CINZA_IE = (0.48, 0.50, 0.54, 1)
def tam(txt, mx=0.4, k=4.0): return min(mx, k / max(1, len(txt)))

def casinha(nome, loc, s=1.0, cor=LARANJA, telhado=VERMELHO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("csC"), (0, 0, 0), (0.34, 0.3, 0.26), cor, unico="csC" + str(cor[:3])); filho(v, c); c.location = (0, 0, 0.13)
    t = cilindro(_id("csT"), (0, 0, 0), 0.28, 0.2, telhado, seg=4, r2=0.0, unico="csT" + str(telhado[:3])); filho(v, t)
    t.location = (0, 0, 0.36); t.rotation_euler = (0, 0, math.radians(45))
    return v

def ilha_g(nome, loc, s=1.0, topo=GRAMA, areia=AREIA, cor_casa=LARANJA, palm=True):
    """Ilha de brinquedo genérica: base de areia + tampa de grama + casinha + palmeira."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = cilindro(_id("igA"), (0, 0, 0), 0.75, 0.18, areia, seg=28, r2=0.6, unico="igA" + str(areia[:3])); filho(v, a); a.location = (0, 0, 0.09); liso(a)
    g = cilindro(_id("igG"), (0, 0, 0), 0.6, 0.08, topo, seg=28, unico="igG" + str(topo[:3])); filho(v, g); g.location = (0, 0, 0.22); liso(g)
    h = casinha(_id("igH"), (0, 0, 0), 0.9, cor_casa, VERMELHO if topo != CINZA_I else CINZA_IE); filho(v, h); h.location = (-0.22, 0.05, 0.26)
    if palm:
        p = palmeira(_id("igP"), (0, 0, 0), 0.5); filho(v, p); p.location = (0.28, 0.0, 0.26)
    return v

def redemoinho(nome, loc, s=1.0):
    """Buraco negro de desenho: disco escuro + anéis coloridos (gira). Devolve (raiz, anéis)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("rdD"), (0, 0, 0), 0.55, 0.04, ESCURO, seg=32, unico="rdD"); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0)
    an = vazio(_id("rdAn")); filho(v, an); an.rotation_euler = (math.radians(90), 0, 0)
    for k, (R, cor) in enumerate(((0.65, ROXO), (0.82, ROSA), (1.0, CIANO))):
        r = anel(_id("rdR"), (0, 0, 0), R, 0.035, cor, seg=36, unico="rdR" + str(k)); filho(an, r); r.scale = (1.0, 0.85 + 0.05 * k, 1.0)
        BRILHO.append(mat(cor, "rdR" + str(k)))
    return v, an

def calendario(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("caB"), (0, 0, 0), (1.6, 0.08, 1.3), BRANCO, unico="calB"); filho(v, b); liso(b)
    t = caixa(_id("caT"), (0, 0, 0), (1.6, 0.1, 0.3), VERMELHO, unico="calT"); filho(v, t); t.location = (0, -0.02, 0.6)
    for dx in (-0.45, 0.45):
        a = anel(_id("caA"), (0, 0, 0), 0.08, 0.025, CINZA, seg=12, unico="calA"); filho(v, a); a.location = (dx, -0.05, 0.78)
    for i in range(4):
        for j in range(3):
            q = caixa(_id("caQ"), (0, 0, 0), (0.28, 0.03, 0.2), (0.85, 0.88, 0.95, 1), unico="calQ"); filho(v, q); q.location = (-0.54 + i * 0.36, -0.05, 0.22 - j * 0.3)
    return v

def ampulheta(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dz in (0.0, 0.9):
        p = cilindro(_id("amP"), (0, 0, 0), 0.32, 0.06, TRONCO, seg=16, unico="amP"); filho(v, p); p.location = (0, 0, dz)
    for dz, rot in ((0.25, 0), (0.65, 180)):
        c = cilindro(_id("amV"), (0, 0, 0), 0.24, 0.4, (0.75, 0.92, 1.0, 1), seg=16, r2=0.03, unico="amV"); filho(v, c); c.location = (0, 0, dz); c.rotation_euler = (math.radians(rot), 0, 0)
    ar = cilindro(_id("amA"), (0, 0, 0), 0.16, 0.18, AREIA, seg=12, r2=0.02, unico="amA"); filho(v, ar); ar.location = (0, 0, 0.12)
    BRILHO.append(mat(AREIA, "amA"))
    return v

def holofote(nome, loc, cor=AMARELO, ang=0):
    v = vazio(nome, loc)
    c = cilindro(_id("hoC"), (0, 0, 0), 0.06, 1.6, cor, seg=16, r2=0.35, unico="hoF" + str(cor[:3])); filho(v, c); c.location = (0, 0, -0.8)
    v.rotation_euler = (0, math.radians(ang), 0)
    m = c.data.materials[0]; BRILHO.append(m)
    return v

def palco(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("plB"), (0, 0, 0), (2.4, 1.0, 0.3), ESCURO, unico="plB"); filho(v, b); b.location = (0, 0, 0.15); liso(b)
    f = caixa(_id("plF"), (0, 0, 0), (2.4, 0.1, 1.6), ROXO, unico="plF"); filho(v, f); f.location = (0, 0.45, 1.1)
    for k in range(5):
        l = esfera(_id("plL"), (0, 0, 0), 0.08, [AMARELO, CIANO, ROSA, VERDE, LARANJA][k], sub=2, unico="plL" + str(k)); filho(v, l); l.location = (-0.9 + k * 0.45, 0.38, 1.85)
        BRILHO.append(mat([AMARELO, CIANO, ROSA, VERDE, LARANJA][k], "plL" + str(k)))
    return v

def engrenagem(nome, loc, s=1.0, cor=LARANJA, dentes=10):
    v = vazio(nome, loc); v.scale = (s, s, s)
    g = vazio(_id("enG")); filho(v, g)
    d = cilindro(_id("enD"), (0, 0, 0), 0.45, 0.16, cor, seg=28, unico="enD" + str(cor[:3])); filho(g, d); d.rotation_euler = (math.radians(90), 0, 0)
    for k in range(dentes):
        a = 2 * math.pi * k / dentes
        t = caixa(_id("enT"), (0, 0, 0), (0.16, 0.16, 0.18), cor, unico="enD" + str(cor[:3])); filho(g, t)
        t.location = (0.5 * math.cos(a), 0, 0.5 * math.sin(a)); t.rotation_euler = (0, -a, 0)
    m = cilindro(_id("enM"), (0, 0, 0), 0.12, 0.2, ESCURO, seg=16, unico="enM"); filho(g, m); m.rotation_euler = (math.radians(90), 0, 0)
    return v, g

def girarY(ob, t0, t1, voltas=1.0):
    key(ob, "rotation_euler", t0, (0, 0, 0), interp="LINEAR"); key(ob, "rotation_euler", t1, (0, math.radians(360 * voltas), 0), interp="LINEAR")

def ponto_vivo(nome, loc, t0, t1, per=0.5):
    e = esfera(nome, loc, 0.12, VERMELHO, sub=2, unico="vivo"); BRILHO.append(mat(VERMELHO, "vivo"))
    jan = []; t = t0
    while t < t1: jan.append((t, min(t1, t + per * 0.6))); t += per
    visivel_janelas(e, jan); return e

# ---------------------------------------------------------------- modelos novos desta cena (genéricos; NADA do Roblox: sem
# avatar, logotipo, ícone da moeda ou personagem; sem armas, sem aposta)
NOTA_V = (0.35, 0.78, 0.45, 1); NOTA_E = (0.18, 0.55, 0.28, 1)

def moeda_g(nome, loc, s=1.0, cor=OURO):
    """Moeda genérica de desenho (disco dourado com estrela em relevo), de frente para -Y."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("mgD"), (0, 0, 0), 0.4, 0.1, cor, seg=28, unico="mgD" + str(cor[:3])); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("mgA"), (0, 0, 0), 0.4, 0.035, (0.85, 0.55, 0.08, 1), seg=28, unico="mgA"); filho(v, a); a.rotation_euler = (math.radians(90), 0, 0)
    e = cilindro(_id("mgE"), (0, 0, 0), 0.24, 0.12, (1.0, 0.92, 0.45, 1), seg=5, unico="mgE"); filho(v, e); e.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(cor, "mgD" + str(cor[:3])))
    return v

def pilha_moedas(nome, loc, n, s=1.0):
    """Pilha de discos dourados deitados (cresce com pop em sequência)."""
    v = vazio(nome, loc); v.scale = (s, s, s); obs = []
    for k in range(n):
        d = cilindro(_id("pmD"), (0, 0, 0), 0.32, 0.09, OURO, seg=24, unico="pmD"); filho(v, d); d.location = (0.02 * ((k % 3) - 1), 0, 0.05 + k * 0.1); obs.append(d)
    BRILHO.append(mat(OURO, "pmD"))
    return v, obs

def nota_din(nome, loc, s=1.0):
    """Maço de notas genéricas (verde, sem moeda de país)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(4):
        n_ = caixa(_id("ndN"), (0, 0, 0), (0.9, 0.42, 0.05), NOTA_V, unico="ndN"); filho(v, n_); n_.location = (0.02 * k, 0, 0.03 + 0.055 * k); n_.rotation_euler = (0, 0, math.radians(4 * k - 6))
    c = cilindro(_id("ndC"), (0, 0, 0), 0.12, 0.02, NOTA_E, seg=16, unico="ndC"); filho(v, c); c.location = (0.06, 0, 0.26)
    f_ = caixa(_id("ndF"), (0, 0, 0), (0.16, 0.46, 0.25), (0.95, 0.85, 0.30, 1), unico="ndF"); filho(v, f_); f_.location = (0.02, 0, 0.12)
    return v

def balanca(nome, loc, s=1.0):
    """Balança de dois pratos genérica. Devolve (raiz, travessão)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("baB"), (0, 0, 0), (0.9, 0.5, 0.12), TRONCO, unico="baB"); filho(v, b); b.location = (0, 0, 0.06)
    p = cilindro(_id("baP"), (0, 0, 0), 0.06, 1.5, PRATA, seg=10, unico="baP"); filho(v, p); p.location = (0, 0, 0.8)
    tr = vazio(_id("baT")); filho(v, tr); tr.location = (0, 0, 1.55)
    t = caixa(_id("baTr"), (0, 0, 0), (2.2, 0.1, 0.08), PRATA, unico="baP"); filho(tr, t)
    for dx in (-1.0, 1.0):
        fio = caixa(_id("baF"), (0, 0, 0), (0.03, 0.03, 0.5), CINZA, unico="baF"); filho(tr, fio); fio.location = (dx, 0, -0.25)
        pr = cilindro(_id("baPr"), (0, 0, 0), 0.4, 0.05, OURO, seg=24, unico="baPr"); filho(tr, pr); pr.location = (dx, 0, -0.52)
    return v, tr

def coroa(nome, loc, s=1.0, cor=OURO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = cilindro(_id("coB"), (0, 0, 0), 0.35, 0.22, cor, seg=20, unico="coB"); filho(v, b); b.location = (0, 0, 0.11)
    for k in range(5):
        a = 2 * math.pi * k / 5
        p = cilindro(_id("coP"), (0, 0, 0), 0.09, 0.25, cor, seg=4, r2=0.0, unico="coB"); filho(v, p); p.location = (0.33 * math.cos(a), 0.33 * math.sin(a), 0.33)
        g = esfera(_id("coG"), (0, 0, 0), 0.05, [VERMELHO, AZUL, VERDE, ROXO, CIANO][k], sub=1, unico="coG" + str(k)); filho(v, g); g.location = (0.33 * math.cos(a), 0.33 * math.sin(a), 0.47)
    BRILHO.append(mat(cor, "coB"))
    return v

def console_g(nome, loc, s=1.0):
    """Monitor + controle genéricos (sem marca). Devolve (raiz, tela)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    m = caixa(_id("cgM"), (0, 0, 0), (1.3, 0.1, 0.8), ESCURO, unico="cgM"); filho(v, m); m.location = (0, 0, 0.75); liso(m)
    t = caixa(_id("cgT"), (0, 0, 0), (1.18, 0.04, 0.68), (0.30, 0.75, 0.95, 1), unico="cgT"); filho(v, t); t.location = (0, -0.06, 0.75)
    pe = caixa(_id("cgP"), (0, 0, 0), (0.12, 0.1, 0.35), ESCURO, unico="cgM"); filho(v, pe); pe.location = (0, 0, 0.18)
    for k in range(5):
        c = caixa(_id("cgB"), (0, 0, 0), (0.16, 0.02, 0.16), [VERMELHO, AMARELO, VERDE, ROXO, LARANJA][k], unico="cgB" + str(k)); filho(v, c)
        c.location = (-0.4 + 0.2 * k, -0.09, 0.62 + 0.18 * ((k * 3) % 2))
    BRILHO.append(mat((0.30, 0.75, 0.95, 1), "cgT"))
    return v

def pizza(nome, loc, s=1.0, fatias=((0.7, VERDE), (0.3, LARANJA))):
    """Gráfico de pizza de frente (-Y), fatias por fração. Devolve (raiz, lista de fatias)."""
    v = vazio(nome, loc); v.scale = (s, s, s); obs = []; a0 = 90.0
    for frac, cor in fatias:
        n = max(3, int(48 * frac)); bm = bmesh.new()
        c = bm.verts.new((0, 0, 0)); vs = []
        for i in range(n + 1):
            a = math.radians(a0 - 360 * frac * i / n); vs.append(bm.verts.new((0.8 * math.cos(a), 0, 0.8 * math.sin(a))))
        for i in range(n): bm.faces.new((c, vs[i + 1], vs[i]))
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.12)
        me = bpy.data.meshes.new(_id("pzF")); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(_id("pzF"), me); bpy.context.collection.objects.link(ob); ob.data.materials.append(mat(cor, "pz" + str(cor[:3])))
        filho(v, ob); obs.append(ob); a0 -= 360 * frac
    return v, obs

def servidor(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("svC"), (0, 0, 0), (0.6, 0.5, 1.2), ESCURO, unico="svC"); filho(v, c); c.location = (0, 0, 0.6)
    for k in range(4):
        l = caixa(_id("svL"), (0, 0, 0), (0.45, 0.02, 0.06), CIANO, unico="svL"); filho(v, l); l.location = (0, -0.26, 0.25 + 0.25 * k)
    BRILHO.append(mat(CIANO, "svL"))
    return v

def lojinha(nome, loc, s=1.0):
    """Celular com sacolinha de loja (loja de aplicativo genérica)."""
    v = celular(nome, loc, s)
    sa = caixa(_id("sjS"), (0, 0, 0), (0.22, 0.04, 0.2), BRANCO, unico="sjS"); filho(v, sa); sa.location = (0, -0.06, 0)
    al = anel(_id("sjA"), (0, 0, 0), 0.06, 0.015, ESCURO, seg=12, unico="sjA"); filho(v, al); al.location = (0, -0.07, 0.12); al.rotation_euler = (math.radians(90), 0, 0)
    return v

def placa_idade(nome, loc, txt="13+", s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("piD"), (0, 0, 0), 0.5, 0.08, BRANCO, seg=28, unico="piD"); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0)
    a = anel(_id("piA"), (0, 0, 0), 0.5, 0.06, VERMELHO, seg=28, unico="piA"); filho(v, a); a.rotation_euler = (math.radians(90), 0, 0)
    t = texto3d(_id("piT"), txt, (0, 0, 0), 0.32, ESCURO, 0.04); filho(v, t); t.location = (0, -0.07, 0)
    return v

def girar_moeda(ob, t0, t1, voltas=2.0):
    key(ob, "rotation_euler", t0, (0, 0, 0), interp="LINEAR"); key(ob, "rotation_euler", t1, (0, 0, math.radians(360 * voltas)), interp="LINEAR")

# ---------------------------------------------------------------- modelos novos desta cena (genéricos; NENHUMA capa, logotipo,
# console de marca ou arte de jogo; sem armas, sem aposta, sem pirataria)
def caixa_jogo(nome, loc, s=1.0, cor=AZUL):
    """Estojo de jogo genérico (frente -Y): plástico + 'capa' de formas lisas, sem nome nem arte."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    e = caixa(_id("cjE"), (0, 0, 0), (0.9, 0.12, 1.15), ESCURO, unico="cjE"); filho(v, e); e.location = (0, 0, 0.58); liso(e)
    c = caixa(_id("cjC"), (0, 0, 0), (0.8, 0.04, 0.98), cor, unico="cjC" + str(cor[:3])); filho(v, c); c.location = (0, -0.07, 0.56)
    f1 = esfera(_id("cjF"), (0, 0, 0), 0.2, AMARELO, sub=2, unico="cjF1"); filho(v, f1); f1.location = (0.15, -0.1, 0.75); f1.scale = (1, 0.25, 1)
    f2 = caixa(_id("cjF"), (0, 0, 0), (0.5, 0.03, 0.12), BRANCO, unico="cjF2"); filho(v, f2); f2.location = (-0.05, -0.1, 0.3)
    t = caixa(_id("cjT"), (0, 0, 0), (0.8, 0.05, 0.12), BRANCO, unico="cjT"); filho(v, t); t.location = (0, -0.08, 1.02)
    return v

def etiqueta(nome, loc, texto, s=1.0, cor=AMARELO, cor_txt=ESCURO):
    """Etiqueta de preço (cartão com furo e barbante) com texto 3D."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("etC"), (0, 0, 0), (1.1, 0.06, 0.5), cor, unico="etC" + str(cor[:3])); filho(v, c); liso(c)
    f_ = cilindro(_id("etF"), (0, 0, 0), 0.05, 0.08, ESCURO, seg=12, unico="etF"); filho(v, f_); f_.location = (-0.44, -0.02, 0.1); f_.rotation_euler = (math.radians(90), 0, 0)
    b = caixa(_id("etB"), (0, 0, 0), (0.4, 0.02, 0.02), BRANCO, unico="etB"); filho(v, b); b.location = (-0.62, 0, 0.2); b.rotation_euler = (0, math.radians(-30), 0)
    t = texto3d(_id("etT"), texto, (0, 0, 0), tam(texto, 0.3, 1.6), cor_txt, 0.03); filho(v, t); t.location = (0.05, -0.05, -0.02)
    BRILHO.append(mat(cor, "etC" + str(cor[:3])))
    return v

def disco(nome, loc, s=1.0):
    """Disco liso de desenho (frente -Y), sem rótulo."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("dsD"), (0, 0, 0), 0.5, 0.04, PRATA, seg=32, unico="dsD"); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("dsA"), (0, 0, 0), 0.3, 0.06, CIANO, seg=28, unico="dsA"); filho(v, a); a.location = (0, -0.03, 0); a.rotation_euler = (math.radians(90), 0, 0)
    m = cilindro(_id("dsM"), (0, 0, 0), 0.08, 0.06, ESCURO, seg=16, unico="dsM"); filho(v, m); m.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(CIANO, "dsA"))
    return v

def carimbo(nome, loc, texto, cor=VERMELHO, s=1.0):
    """Bloco de carimbo com texto na frente."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("cbB"), (0, 0, 0), (1.0, 0.4, 0.42), cor, unico="cbB" + str(cor[:3])); filho(v, b); liso(b)
    t = texto3d(_id("cbT"), texto, (0, 0, 0), tam(texto, 0.3, 1.0), BRANCO, 0.03); filho(v, t); t.location = (0, -0.22, -0.02)
    return v

def caixote(nome, loc, s=1.0):
    """Caixa de papelão de envio."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cxC"), (0, 0, 0), (0.9, 0.7, 0.7), (0.78, 0.58, 0.35, 1), unico="cxC"); filho(v, c); c.location = (0, 0, 0.35)
    f_ = caixa(_id("cxF"), (0, 0, 0), (0.92, 0.72, 0.1), (0.95, 0.85, 0.55, 1), unico="cxF"); filho(v, f_); f_.location = (0, 0, 0.6)
    return v

def caminhao(nome, loc, s=1.0, cor=AZUL):
    """Caminhão de brinquedo genérico (frente +X), sem marca."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("cmB"), (0, 0, 0), (1.6, 0.9, 0.9), BRANCO, unico="cmB"); filho(v, b); b.location = (-0.3, 0, 0.75); liso(b)
    c = caixa(_id("cmC"), (0, 0, 0), (0.7, 0.86, 0.7), cor, unico="cmC" + str(cor[:3])); filho(v, c); c.location = (0.85, 0, 0.62); liso(c)
    j = caixa(_id("cmJ"), (0, 0, 0), (0.05, 0.7, 0.3), (0.78, 0.92, 1.0, 1), unico="cmJ"); filho(v, j); j.location = (1.2, 0, 0.75)
    for x in (-0.75, 0.0, 0.85):
        rd = cilindro(_id("cmR"), (0, 0, 0), 0.22, 0.95, ESCURO, seg=14, unico="roda"); rd.rotation_euler = (math.radians(90), 0, 0); filho(v, rd); rd.location = (x, 0, 0.22)
    return v

def mapa_blocos(nome, loc, s=1.0):
    """Mapa de desenho feito de blocos coloridos (estados genéricos), de pé, frente -Y."""
    v = vazio(nome, loc); v.scale = (s, s, s); obs = []
    cores = [VERDE, AMARELO, LARANJA, ROSA, CIANO, ROXO, AZUL, VERMELHO]
    forma = [(0, 2), (1, 2), (2, 2), (0, 1), (1, 1), (2, 1), (3, 1), (1, 0), (2, 0), (1, -1)]
    for k, (i, j) in enumerate(forma):
        b = caixa(_id("mbB"), (0, 0, 0), (0.46, 0.12, 0.46), cores[k % len(cores)], unico="mbB" + str(k % len(cores))); filho(v, b)
        b.location = (-0.75 + i * 0.5, 0, 0.5 + j * 0.5); obs.append(b)
    return v, obs

def megafone(nome, loc, s=1.0, cor=LARANJA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = cilindro(_id("mfC"), (0, 0, 0), 0.12, 0.8, cor, seg=20, r2=0.42, unico="mfC" + str(cor[:3])); filho(v, c); c.rotation_euler = (0, math.radians(-90), 0)
    p = caixa(_id("mfP"), (0, 0, 0), (0.12, 0.12, 0.35), ESCURO, unico="mfP"); filho(v, p); p.location = (-0.2, 0, -0.25)
    for k in range(3):
        o = anel(_id("mfO"), (0, 0, 0), 0.25 + 0.18 * k, 0.025, AMARELO, seg=20, unico="mfO"); filho(v, o); o.location = (0.7 + 0.18 * k, 0, 0); o.rotation_euler = (0, math.radians(90), 0)
    BRILHO.append(mat(AMARELO, "mfO"))
    return v

def seta_v(nome, loc, para_cima=True, cor=VERDE, s=1.0):
    """Seta vertical (para cima ou para baixo)."""
    a = seta3d(nome, 1.0 * s, cor); a.location = loc
    a.rotation_euler = (0, 0, 0) if para_cima else (0, math.radians(180), 0); BRILHO.append(a.data.materials[0])
    return a

def cair(ob, t0, z0, z1, dur=0.6):
    x, y = ob.location.x, ob.location.y
    key(ob, "location", t0, (x, y, z0)); key(ob, "location", t0 + dur, (x, y, z1))

def tremer(ob, t0, t1, amp=4.0, per=0.12):
    t = t0; k = 0
    while t < t1:
        key(ob, "rotation_euler", t, (0, math.radians(amp if k % 2 else -amp), 0)); t += per; k += 1
    key(ob, "rotation_euler", t, (0, 0, 0))

# =====================================================================
# ZONA A (x = 0) — gancho: caixa de jogo + etiqueta "R$ 350" → "SONY: R$ 400" → "?" → "4 PEÇAS" + 4 cartões (o 4º gira).
#                 CTA (bloco 5): cartões "DÓLAR", "TABELA", "IMPOSTO", "LOJA"; "LANÇAMENTO" x "PROMOÇÃO"
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.30, 0.60, 0.90, 1))
tso = T(0, "Sony"); tqu = T(0, "quatrocentos"); tpa = T(0, "Para"); tdi = T(0, "dinheiro"); tsa = T(0, "São"); tul = T(0, "última"); tve = T(0, "vê")
cjA = caixa_jogo("caixaA", (X + 1.25, 2.0, 0.0), 1.7, AZUL); visivel(cjA, 0.0, tsa - 0.1); pop(cjA, 0.03, 1.7)
key(cjA, "rotation_euler", 0.0, (0, 0, math.radians(-12))); key(cjA, "rotation_euler", tsa, (0, 0, math.radians(12)))
e350 = etiqueta("et350", (X + 2.35, 1.5, 1.5), "R$ 350", 1.0, AMARELO); visivel(e350, 0.0, tso - 0.1); pop(e350, 0.05, 1.0)
e400 = etiqueta("et400", (X + 2.35, 1.5, 1.5), "R$ 400", 1.0, VERMELHO, BRANCO); visivel(e400, tso - 0.1, tsa - 0.1); pop(e400, tso - 0.1, 1.0); tremer(e400, tqu, tqu + 0.8, 6)
l350 = texto3d("l350", "R$ 350", (X + 1.0, 1.3, 3.35), 0.42, AMARELO, 0.1); visivel(l350, 0.0, tso - 0.1); pop(l350, 0.04, 1.0)
l400 = texto3d("l400", "SONY: R$ 400", (X + 1.0, 1.3, 3.35), 0.34, BRANCO, 0.09); visivel(l400, tso - 0.1, tpa - 0.1); pop(l400, tso - 0.1, 1.0)
iqA = interroga("iqA", (X + 1.0, 1.3, 3.2), 0.45, AMARELO); visivel(iqA, tpa - 0.1, tsa - 0.1); pop(iqA, tpa - 0.1, 1.0)
for k in range(6):
    mg = moeda_g(_id("moedaA"), (X + 0.4 + 0.45 * k, 1.5 + 0.1 * (k % 2), 3.0), 0.45); visivel(mg, 0.0, tsa - 0.1)
    cair(mg, 0.03 + 0.08 * k, 3.2, 0.25 + 0.05 * (k % 3), 0.7); girar_moeda(mg, 0.0, tsa, 2 + k % 3)
ndA = nota_din("notaA", (X + 0.3, 1.6, 0.0), 0.9); visivel(ndA, tdi - 0.2, tsa - 0.1); pop(ndA, tdi - 0.2, 0.9)
l4A = texto3d("l4Pecas", "4 PEÇAS", (X + 1.0, 1.3, 3.35), 0.4, AMARELO, 0.1); visivel(l4A, tsa - 0.1, t1 + 0.3); pop(l4A, tsa - 0.1, 1.0)
for k in range(4):
    ca = cartao(_id("cartA"), (X + 0.4 + k * 0.62, 1.4, 2.4), [AZUL, VERDE, LARANJA, VERMELHO][k], 0.85); visivel(ca, tsa + 0.12 * k, t1 + 0.3)
    pop(ca, tsa + 0.12 * k, 0.85 if k < 3 else 1.0)
    if k == 3: key(ca, "rotation_euler", tul, (0, 0, 0)); key(ca, "rotation_euler", tve + 0.3, (0, math.radians(360), 0))
cjA2 = caixa_jogo("caixaA2", (X + 1.3, 2.2, 0.0), 1.2, ROXO); visivel(cjA2, tsa - 0.1, t1 + 0.3); pop(cjA2, tsa - 0.1, 1.2)
# CTA (bloco 5)
t5 = S[5][0]; td5 = T(5, "dólar"); tt5 = T(5, "tabela"); ti5 = T(5, "imposto"); tl5 = T(5, "loja"); tvc = T(5, "você"); tla = T(5, "lançamento"); tpr = T(5, "promoção")
cjC = caixa_jogo("caixaC", (X + 1.3, 2.2, 0.0), 1.3, AZUL); visivel(cjC, t5 - 0.3); pop(cjC, t5 - 0.3, 1.3)
for k, (pal, tt, cor) in enumerate((("DÓLAR", td5, VERDE), ("TABELA", tt5, AZUL), ("IMPOSTO", ti5, VERMELHO), ("LOJA", tl5, LARANJA))):
    ca = cartao(_id("cartC"), (X + 0.15 + k * 0.72, 1.4, 2.55), cor, 1.05); visivel(ca, tt - 0.2, tvc - 0.1); pop(ca, tt - 0.2, 1.05)
    lt = texto3d(_id("lCta"), pal, (X + 0.15 + k * 0.72, 1.3, 2.95), tam(pal, 0.15, 0.9), BRANCO, 0.03); visivel(lt, tt - 0.2, tvc - 0.1); pop(lt, tt - 0.15, 1.0)
lsC = texto3d("lLanc", "LANÇAMENTO", (X + 0.45, 1.2, 2.75), 0.24, VERDE, 0.07); visivel(lsC, tvc - 0.1); pop(lsC, tla - 0.3, 1.0)
lnC = texto3d("lPromo", "PROMOÇÃO", (X + 2.15, 1.2, 2.75), 0.26, LARANJA, 0.07); visivel(lnC, tvc - 0.1); pop(lnC, tpr - 0.3, 1.0)
etC = etiqueta("etPromo", (X + 2.3, 1.5, 1.55), "-50%", 0.8, LARANJA, BRANCO); visivel(etC, tpr - 0.2); pop(etC, tpr - 0.2, 0.8)
iqC = interroga("iqCTA", (X + 1.3, 1.3, 3.3), 0.35, AMARELO); visivel(iqC, tvc - 0.1); pop(iqC, tvc, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t5 - 0.3, FIM)
espanto(px, 0.05, 1.1); apontar(px, tso - 0.1, 1.0, "D", 50); pensar(px, tpa - 0.1, 1.0); apontar(px, tsa, 1.1, "D", 40); apontar(px, tul - 0.1, 0.9, "D", 60)
apontar(px, td5 - 0.2, 1.0, "D", 30); apontar(px, tl5 - 0.2, 0.8, "D", 50); pensar(px, tvc - 0.1, 0.9); apontar(px, tla - 0.2, 0.8, "D", 20); apontar(px, tpr - 0.2, 0.8, "D", 50)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tpa, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t5, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t5 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: o dólar. Balança nota "US$ 70" x moedas; "ALGUNS: US$ 80"; placa "x 5,70"; "= QUASE R$ 400" (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.25, 0.65, 0.45, 1))
tpc = T(1, "Peça"); tdo = T(1, "dólar"); tla = T(1, "Lá"); tse = T(1, "setenta"); toi = T(1, "oitenta"); tco = T(1, "Com"); tci = T(1, "cinco"); tvi = T(1, "viram"); tqu = T(1, "quatrocentos")
tP1 = texto3d("tPec1", "PEÇA 1: O DÓLAR", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
baB, trB = balanca("balancaB", (X + 1.4, 2.0, 0.0), 1.0); visivel(baB, t0 - 0.3); pop(baB, tdo - 0.2, 1.0)
key(trB, "rotation_euler", tla, (0, 0, 0)); key(trB, "rotation_euler", tse + 0.3, (0, math.radians(-10), 0)); key(trB, "rotation_euler", tvi, (0, math.radians(-10), 0)); key(trB, "rotation_euler", tqu + 0.4, (0, math.radians(8), 0))
ndB = nota_din("notaB", (X, 0, 0), 0.75); filho(trB, ndB); ndB.location = (-1.0, 0, -0.48); visivel(ndB, t0 - 0.3); pop(ndB, tse - 0.2, 0.75)
pmB, pmObs = pilha_moedas("pilhaB", (X, 0, 0), 1, 0.7); filho(trB, pmB); pmB.location = (1.0, 0, -0.5); visivel(pmB, t0 - 0.3)
for k in range(6):
    d = cilindro(_id("pbM"), (0, 0, 0), 0.32, 0.09, OURO, seg=24, unico="pmD"); filho(pmB, d); d.location = (0, 0, 0.15 + 0.1 * k); visivel(d, tvi - 0.1 + 0.06 * k); pop(d, tvi - 0.1 + 0.06 * k, 1.0)
l70 = texto3d("l70", "US$ 70", (X + 1.0, 1.3, 3.35), 0.42, VERDE, 0.1); visivel(l70, tse - 0.2, toi - 0.1); pop(l70, tse - 0.2, 1.0)
l80 = texto3d("l80", "ALGUNS: US$ 80", (X + 1.0, 1.3, 3.35), tam("ALGUNS: US$ 80", 0.32), LARANJA, 0.08); visivel(l80, toi - 0.1, tco - 0.1); pop(l80, toi - 0.1, 1.0)
ldB = texto3d("lDol", "DÓLAR x 5,70", (X + 1.0, 1.3, 3.35), tam("DÓLAR x 5,70", 0.34), BRANCO, 0.08); visivel(ldB, tco - 0.1, tvi - 0.1); pop(ldB, tci - 0.2, 1.0)
mgB = moeda_g("moedaB", (X + 2.5, 1.5, 2.3), 1.0); visivel(mgB, tco - 0.2, tvi - 0.1); pop(mgB, tco - 0.2, 1.0); girar_moeda(mgB, tco, tvi, 2)
lqB = texto3d("lQuase", "= QUASE R$ 400", (X + 1.0, 1.3, 3.35), tam("= QUASE R$ 400", 0.32), AMARELO, 0.08); visivel(lqB, tvi - 0.1); pop(lqB, tvi - 0.1, 1.0)
eB = etiqueta("etB", (X + 2.45, 1.45, 2.4), "R$ 399", 0.9, VERMELHO, BRANCO); visivel(eB, tqu - 0.2); pop(eB, tqu - 0.2, 0.9)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tpc, 1.0); apontar(pxB, tse - 0.1, 1.0, "D", 50); espanto(pxB, toi - 0.1, 0.9); apontar(pxB, tci - 0.2, 1.0, "D", 60); espanto(pxB, tqu - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tco - 0.15, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: o preço regional. Globo + quadro "TABELA" por país; etiqueta "R$ 349,90 = US$ 61" + seta verde
#                 "DESCONTO"; calendário "OUT 2025" → etiqueta "R$ 399,90" + seta vermelha; "POR CAUSA DA MOEDA" (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.55, 0.40, 0.85, 1))
tpc = T(2, "Peça"); tre = T(2, "regional"); tca = T(2, "Cada"); ttb = T(2, "tabela"); tde = T(2, "Desde"); ttz = T(2, "trezentos"); tdl = T(2, "dólares"); tds = T(2, "desconto")
tma = T(2, "Mas"); tou = T(2, "outubro"); tsu = T(2, "subiu"); tqu = T(2, "quatrocentos"); tmo = T(2, "moeda")
tP2 = texto3d("tPec2", "PEÇA 2: O PREÇO REGIONAL", (X + 1.0, 1.3, ZT), tam("PEÇA 2: O PREÇO REGIONAL", 0.24), AMARELO, 0.07); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
glC = globo("globoC", (X + 0.55, 1.7, 1.7), 1.3); visivel(glC, t0 - 0.3, tde - 0.1); pop(glC, tre - 0.2, 1.3)
key(glC, "rotation_euler", t0, (0, 0, math.radians(-30)), interp="LINEAR"); key(glC, "rotation_euler", tde, (0, 0, math.radians(30)), interp="LINEAR")
pcC = placa("tabelaC", (X + 1.95, 2.0, 1.6), 1.6, 1.5, BRANCO, ESCURO); visivel(pcC, tca - 0.2, tde - 0.1); pop(pcC, tca - 0.2, 1.0)
for k, (txt, cor) in enumerate((("EUA  US$ 70", AZUL), ("BRASIL  R$ ?", VERDE), ("OUTRO  ...", LARANJA))):
    lt = texto3d(_id("lTab"), txt, (X + 1.95, 1.9, 2.0 - 0.42 * k), tam(txt, 0.2, 2.2), cor, 0.03); visivel(lt, ttb - 0.2 + 0.12 * k, tde - 0.1); pop(lt, ttb - 0.2 + 0.12 * k, 1.0)
ltC = texto3d("lTabela", "CADA PAÍS, UMA TABELA", (X + 1.0, 1.3, 3.35), tam("CADA PAÍS, UMA TABELA", 0.27), BRANCO, 0.07); visivel(ltC, tca - 0.1, tde - 0.1); pop(ltC, tca - 0.1, 1.0)
cjC2 = caixa_jogo("caixaC2", (X + 1.05, 2.1, 0.0), 1.3, AZUL); visivel(cjC2, tde - 0.2, tma - 0.1); pop(cjC2, tde - 0.2, 1.3)
e349 = etiqueta("et349", (X + 2.2, 1.5, 1.6), "R$ 349,90", 1.0, AMARELO); visivel(e349, ttz - 0.2, tma - 0.1); pop(e349, ttz - 0.2, 1.0)
l61 = texto3d("l61", "R$ 349,90 = US$ 61", (X + 1.0, 1.3, 3.35), tam("R$ 349,90 = US$ 61", 0.28), AMARELO, 0.07); visivel(l61, tdl - 0.2, tds - 0.1); pop(l61, tdl - 0.2, 1.0)
svC = seta_v("setaDesc", (X + 2.55, 1.5, 2.6), False, VERDE, 0.9); visivel(svC, tds - 0.2, tma - 0.1); pop(svC, tds - 0.2, 1.0)
ldC = texto3d("lDesc", "UM DESCONTO", (X + 1.0, 1.3, 3.35), 0.34, VERDE, 0.08); visivel(ldC, tds - 0.1, tma - 0.1); pop(ldC, tds - 0.1, 1.0)
caC = calendario("calC", (X + 0.7, 2.2, 1.7), 1.0); visivel(caC, tma - 0.2); pop(caC, tma - 0.2, 1.0)
loC = texto3d("lOut", "OUT 2025", (X + 0.7, 2.05, 1.6), 0.24, VERMELHO, 0.04); visivel(loC, tou - 0.2); pop(loC, tou - 0.2, 1.0)
cjC3 = caixa_jogo("caixaC3", (X + 1.85, 2.1, 0.0), 1.2, VERMELHO); visivel(cjC3, tma - 0.2); pop(cjC3, tma - 0.2, 1.2)
e399 = etiqueta("et399", (X + 2.3, 1.5, 1.7), "R$ 399,90", 1.0, VERMELHO, BRANCO); visivel(e399, tsu - 0.2); pop(e399, tsu - 0.2, 1.0); tremer(e399, tqu, tqu + 0.8, 6)
suC = seta_v("setaSobe", (X + 2.7, 1.5, 2.3), True, VERMELHO, 0.9); visivel(suC, tsu - 0.1); pop(suC, tsu - 0.1, 1.0)
lsC2 = texto3d("lSony", "SONY: R$ 399,90", (X + 1.0, 1.3, 3.35), tam("SONY: R$ 399,90", 0.3), BRANCO, 0.08); visivel(lsC2, tou - 0.1, tmo - 0.2); pop(lsC2, tsu - 0.2, 1.0)
lmC = texto3d("lMoeda", "POR CAUSA DA MOEDA", (X + 1.0, 1.3, 3.35), tam("POR CAUSA DA MOEDA", 0.27), BRANCO, 0.07); visivel(lmC, tmo - 0.2); pop(lmC, tmo - 0.2, 1.0)
mgC = moeda_g("moedaC", (X + 1.3, 1.5, 2.6), 0.8); visivel(mgC, tmo - 0.3); pop(mgC, tmo - 0.3, 0.8); tremer(mgC, tmo, t1, 10, 0.1)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tpc, 1.0); apontar(pxC, tca - 0.1, 1.0, "D", 40); apontar(pxC, ttz - 0.1, 1.0, "D", 30); comemorar(pxC, tds - 0.1, 1.0); espanto(pxC, tsu - 0.2, 1.1); pensar(pxC, tmo - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tde - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o imposto. Disco + caixote "IMPORTADO"; carimbos "II", "IPI", "ICMS"; mapa de blocos "ATÉ 25%";
#                 cadeia fábrica → caminhão → depósito → loja (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.25, 0.65, 0.65, 1))
tpc = T(3, "Peça"); tim = T(3, "imposto"); tdi = T(3, "disco"); tip = T(3, "importado"); tii = T(3, "importação"); tpi = T(3, "IPI"); tic = T(3, "ICMS"); tvi = T(3, "vinte"); tes = T(3, "estado")
tpg = T(3, "paga"); tfa = T(3, "fábrica"); tfr = T(3, "frete"); tdt = T(3, "distribuidora"); tlj = T(3, "loja")
tP3 = texto3d("tPec3", "PEÇA 3: O IMPOSTO", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
dsD = disco("discoD", (X + 0.6, 1.6, 2.0), 1.2); visivel(dsD, t0 - 0.3, tvi - 0.1); pop(dsD, tdi - 0.25, 1.2); girar_moeda(dsD, tdi, tvi, 1.5)
cxD = caixote("caixoteD", (X + 0.6, 1.9, 0.0), 1.3); visivel(cxD, tip - 0.2, tvi - 0.1); pop(cxD, tip - 0.2, 1.3)
liD = texto3d("lImport", "DISCO IMPORTADO", (X + 1.0, 1.3, 3.35), tam("DISCO IMPORTADO", 0.3), BRANCO, 0.07); visivel(liD, tdi - 0.2, tvi - 0.1); pop(liD, tdi - 0.2, 1.0)
for k, (txt, tt, cor) in enumerate((("II", tii, VERMELHO), ("IPI", tpi, LARANJA), ("ICMS", tic, ROXO))):
    cb = carimbo(_id("carD"), (X + 1.95, 1.7, 0.25 + 0.48 * k), txt, cor, 1.0); visivel(cb, tt - 0.25, tvi - 0.1); pop(cb, tt - 0.25, 1.0)
    cair(cb, tt - 0.25, 3.0, 0.25 + 0.48 * k, 0.35)
mbD, mbObs = mapa_blocos("mapaD", (X + 1.6, 2.0, 0.4), 1.0); visivel(mbD, tvi - 0.2, tpg - 0.1); pop(mbD, tvi - 0.2, 1.0)
for k, b in enumerate(mbObs): pop(b, tvi - 0.15 + 0.05 * k, 1.0)
l25 = texto3d("l25", "ICMS: ATÉ 25%", (X + 1.0, 1.3, 3.35), tam("ICMS: ATÉ 25%", 0.34), AMARELO, 0.08); visivel(l25, tvi - 0.1, tpg - 0.1); pop(l25, tvi - 0.1, 1.0)
lvD = texto3d("lVaria", "VARIA POR ESTADO", (X + 1.6, 1.6, 2.75), tam("VARIA POR ESTADO", 0.22), BRANCO, 0.05); visivel(lvD, tes - 0.2, tpg - 0.1); pop(lvD, tes - 0.2, 1.0)
cadeia = ((predio, tfa, (X + 0.15, 2.0, 0.0), "FÁBRICA"), (None, tfr, (X + 1.0, 1.7, 0.0), "FRETE"), (predio, tdt, (X + 1.85, 2.0, 0.0), "DEPÓSITO"), (None, tlj, (X + 2.6, 1.7, 0.0), "LOJA"))
camD = None
for k, (fn, tt, loc, txt) in enumerate(cadeia):
    if k == 0: ob = predio(_id("fabD"), loc, (0.9, 0.6, 1.6), CINZA_B)
    elif k == 1: ob = camD = caminhao(_id("camD"), loc, 0.55, AZUL)
    elif k == 2: ob = predio(_id("depD"), loc, (0.9, 0.6, 1.2), LARANJA)
    else: ob = lojinha(_id("lojD"), (loc[0], loc[1], 0.6), 1.3)
    visivel(ob, tt - 0.2); pop(ob, tt - 0.2, ob.scale.x)
    lt = texto3d(_id("lCad"), txt, (loc[0], 1.2, 2.25), tam(txt, 0.16, 1.0), AMARELO, 0.04); visivel(lt, tt - 0.15); pop(lt, tt - 0.15, 1.0)
key(camD, "location", tfr - 0.2, (X + 0.7, 1.7, 0.0)); key(camD, "location", tlj + 0.3, (X + 1.25, 1.7, 0.0))
lpD = texto3d("lPaga", "+ O CAMINHO ATÉ A LOJA", (X + 1.0, 1.3, 3.35), tam("+ O CAMINHO ATÉ A LOJA", 0.26), AMARELO, 0.07); visivel(lpD, tpg - 0.1); pop(lpD, tpg - 0.1, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tpc, 1.0); apontar(pxD, tdi - 0.1, 1.0, "D", 50); espanto(pxD, tic - 0.2, 1.0); apontar(pxD, tvi - 0.1, 1.0, "D", 60); apontar(pxD, tfa - 0.1, 1.6, "D", 20)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tvi - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: quem fica com o quê. Monitor "DIGITAL"; pizza "STEAM: ATÉ 30%"; pizza "EPIC: 12%"; prédio "EDITORA"
#                 com estúdio (monitores) e megafone "MARKETING" (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.45, 0.30, 0.60, 1))
tpc = T(4, "Peça"); tqm = T(4, "quem"); tdg = T(4, "digital"); tmo = T(4, "morde"); tst = T(4, "Steam"); ttr = T(4, "trinta"); tep = T(4, "Epic"); tdz = T(4, "doze")
tre = T(4, "resto"); ted = T(4, "editora"); tes = T(4, "estúdio"); tmk = T(4, "marketing")
tP4 = texto3d("tPec4", "PEÇA 4: QUEM FICA COM O QUÊ", (X + 1.0, 1.3, ZT), tam("PEÇA 4: QUEM FICA COM O QUÊ", 0.24), AMARELO, 0.07); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
cgE = console_g("monitorE", (X + 1.3, 2.3, 0.0), 1.3); visivel(cgE, t0 - 0.3, tst - 0.1); pop(cgE, tdg - 0.25, 1.3)
lgE = texto3d("lDig", "NO DIGITAL", (X + 1.0, 1.3, 3.35), 0.32, CIANO, 0.08); visivel(lgE, tdg - 0.2, tst - 0.1); pop(lgE, tdg - 0.2, 1.0)
cjE = caixa_jogo("caixaE", (X + 2.4, 1.8, 0.0), 0.9, AZUL); visivel(cjE, tqm - 0.2, tst - 0.1); pop(cjE, tqm - 0.2, 0.9)
pz30, _f = pizza("pizza30", (X + 1.3, 1.7, 1.55), 1.25, ((0.30, VERMELHO), (0.70, VERDE))); visivel(pz30, tst - 0.15, tep - 0.1); pop(pz30, tst - 0.15, 1.25)
key(pz30, "rotation_euler", tst, (0, 0, 0)); key(pz30, "rotation_euler", ttr + 0.5, (0, math.radians(-25), 0))
l30 = texto3d("l30", "STEAM: ATÉ 30%", (X + 1.0, 1.3, 3.35), tam("STEAM: ATÉ 30%", 0.32), BRANCO, 0.08); visivel(l30, tst - 0.1, tep - 0.1); pop(l30, ttr - 0.25, 1.0)
pz12, _f = pizza("pizza12", (X + 1.3, 1.7, 1.55), 1.25, ((0.12, VERMELHO), (0.88, VERDE))); visivel(pz12, tep - 0.1, tre - 0.1); pop(pz12, tep - 0.1, 1.25)
l12 = texto3d("l12", "EPIC: 12%", (X + 1.0, 1.3, 3.35), 0.36, BRANCO, 0.09); visivel(l12, tep - 0.1, tre - 0.1); pop(l12, tdz - 0.2, 1.0)
prE = predio("editoraE", (X + 1.4, 2.4, 0.0), (1.4, 0.7, 2.4), ROXO); visivel(prE, tre - 0.2); pop(prE, ted - 0.25, 1.0)
lpE = texto3d("lEdit", "EDITORA", (X + 1.4, 1.95, 2.65), 0.24, AMARELO, 0.05); visivel(lpE, ted - 0.2); pop(lpE, ted - 0.2, 1.0)
lrE = texto3d("lResto", "O RESTO: A EDITORA", (X + 1.0, 1.3, 3.35), tam("O RESTO: A EDITORA", 0.28), VERDE, 0.07); visivel(lrE, tre - 0.1); pop(lrE, tre - 0.1, 1.0)
for k in range(2):
    m = console_g(_id("estE"), (X + 0.15 + 0.6 * k, 1.6, 0.0), 0.5); visivel(m, tes - 0.2 + 0.1 * k); pop(m, tes - 0.2 + 0.1 * k, 0.55)
lsE = texto3d("lEst", "ESTÚDIO", (X + 0.45, 1.2, 1.25), 0.16, BRANCO, 0.04); visivel(lsE, tes - 0.15); pop(lsE, tes - 0.15, 1.0)
mfE = megafone("megaE", (X + 2.35, 1.6, 1.3), 0.9); visivel(mfE, tmk - 0.25); pop(mfE, tmk - 0.25, 0.9)
lmE = texto3d("lMkt", "MARKETING", (X + 2.4, 1.2, 2.25), 0.16, BRANCO, 0.04); visivel(lmE, tmk - 0.2); pop(lmE, tmk - 0.2, 1.0)
for k in range(3):
    mg = moeda_g(_id("moedaE"), (X + 1.1 + 0.3 * k, 1.5, 0.35), 0.45); visivel(mg, tre - 0.1 + 0.08 * k); pop(mg, tre - 0.1 + 0.08 * k, 0.45)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, tpc, 1.0); apontar(pxE, tdg - 0.1, 1.0, "D", 40); espanto(pxE, tst - 0.1, 1.0); apontar(pxE, tep - 0.1, 0.9, "D", 50); apontar(pxE, tre - 0.1, 1.0, "D", 30); comemorar(pxE, tmk - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tst - 0.15, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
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




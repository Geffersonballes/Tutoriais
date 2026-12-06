"""Série 2 — 'Como o EA FC decide a nota de cada jogador?' (lote semanal 06/12, vídeo 13; post 11/12 10:00; estilo C
cartoon, mascote Pixel, visual nível 2; formato PIXEL EM TELA INTEIRA, sem tela dividida: sem material oficial da EA com uso
claro e sem rosto/nome de jogador real — ver serie-games/producao/2026-12-11_eafc-notas/status.md).
Mecanismo em objetos GENÉRICOS (NENHUM jogador real, escudo de clube, logotipo, carta do Ultimate Team ou arte do EA FC; sem
armas): placa "NOTA ??" + lupa, plateia de bonequinhos com pranchetas "6 MIL+" → "?" → "4 ETAPAS" + 4 cartões · arquibancada de
avaliadores, envelopes de sugestão indo para a mesa, check verde "A EA CONFERE" · ficha gigante "300+ CAMPOS", globo + barras
"OPTA" "200+ COMPETIÇÕES" · radar de 6 pontas (RIT CHU PAS DRI DEF FÍS) "35+ ATRIBUTOS", balança DESARME x FINALIZAÇÃO
"PESO POR POSIÇÃO" · placa NOTA com setas sobe/desce "NÃO É FIXA", calendário "JANEIRO", seta circular "REVISÃO" ·
CTA "OLHEIRO + DADO + POSIÇÃO", "QUAL NOTA É INJUSTA?".
Base: cena_fortnite_mapa.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_eafc_notas.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(1311)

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

# ---------------------------------------------------------------- modelos novos desta cena (genéricos; sem jogador real, escudo de
# clube, logotipo, carta do Ultimate Team ou arte do EA FC; sem armas)
MADEIRA = (0.72, 0.50, 0.28, 1); PAPEL = (0.98, 0.97, 0.92, 1)
def tam(txt, mx=0.4, k=4.0): return min(mx, k / max(1, len(txt)))

def prancheta(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("prB"), (0, 0, 0), (0.42, 0.04, 0.56), MADEIRA, unico="prB"); filho(v, b); liso(b)
    p = caixa(_id("prP"), (0, 0, 0), (0.34, 0.03, 0.44), PAPEL, unico="prP"); filho(v, p); p.location = (0, -0.03, -0.03)
    c = caixa(_id("prC"), (0, 0, 0), (0.16, 0.05, 0.06), CINZA, unico="prC"); filho(v, c); c.location = (0, -0.03, 0.27)
    for k in range(3):
        l = caixa(_id("prL"), (0, 0, 0), (0.24, 0.02, 0.03), CINZA, unico="prL"); filho(v, l); l.location = (0, -0.05, 0.1 - k * 0.1)
    return v

def avaliador(nome, loc, cor, s=1.0):
    """Bonequinho genérico segurando prancheta (sem uniforme, sem rosto)."""
    v = fa_(nome, loc, cor, s)
    p = prancheta(_id("avP"), (0, 0, 0), 0.7); filho(v, p); p.location = (0.22, -0.25, 0.62); p.rotation_euler = (math.radians(-15), 0, 0)
    return v

def placa_nota(nome, loc, s=1.0, cor=BRANCO):
    """Quadro de nota genérico (retângulo claro com moldura escura e faixa) — NÃO é carta de Ultimate Team."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("pnB"), (0, 0, 0), (1.3, 0.1, 1.0), ESCURO, unico="pnB"); filho(v, b); liso(b)
    c = caixa(_id("pnC"), (0, 0, 0), (1.18, 0.1, 0.88), cor, unico="pnC" + str(cor[:3])); filho(v, c); c.location = (0, -0.03, 0)
    t = texto3d(_id("pnT"), "NOTA", (0, 0, 0), 0.2, AZUL, 0.03); filho(v, t); t.location = (0, -0.1, 0.28)
    return v

def escudo_def(nome, loc, s=1.0, cor=AZUL):
    """Ícone genérico de defesa: escudo liso (sem brasão)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = caixa(_id("esA"), (0, 0, 0), (0.5, 0.1, 0.36), cor, unico="es" + str(cor[:3])); filho(v, a); a.location = (0, 0, 0.12)
    p = cilindro(_id("esP"), (0, 0, 0), 0.29, 0.1, cor, seg=3, unico="es" + str(cor[:3])); filho(v, p)
    p.rotation_euler = (math.radians(90), math.radians(30), 0); p.location = (0, 0, -0.04); p.scale = (1.0, 1.0, 1.0)
    f = caixa(_id("esF"), (0, 0, 0), (0.08, 0.04, 0.4), BRANCO, unico="esF"); filho(v, f); f.location = (0, -0.07, 0.05)
    return v

def bola(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("bo"), (0, 0, 0), 0.25, BRANCO, sub=3, unico="boB"); filho(v, b); liso(b)
    for dx, dz in ((0, 0.0), (-0.16, 0.13), (0.16, 0.13), (-0.14, -0.15), (0.14, -0.15)):
        m = esfera(_id("boM"), (0, 0, 0), 0.07, ESCURO, sub=1, unico="boM"); filho(v, m); m.location = (dx, -0.2, dz); m.scale = (1, 0.4, 1)
    return v

def balanca(nome, loc, s=1.0):
    """Balança de pratos genérica. Devolve (raiz, braço, prato_esq, prato_dir) — pratos filhos do braço."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    ba = cilindro(_id("blB"), (0, 0, 0), 0.4, 0.1, CINZA_E, seg=20, unico="blB"); filho(v, ba); ba.location = (0, 0, 0.05)
    co = cilindro(_id("blC"), (0, 0, 0), 0.06, 1.5, OURO, seg=10, unico="blO"); filho(v, co); co.location = (0, 0, 0.8)
    br = vazio(_id("blBr")); filho(v, br); br.location = (0, 0, 1.55)
    vi = caixa(_id("blV"), (0, 0, 0), (2.3, 0.1, 0.08), OURO, unico="blO"); filho(br, vi)
    pratos = []
    for dx in (-1.05, 1.05):
        for dy in (-0.12, 0.12):
            fio = cilindro(_id("blF"), (0, 0, 0), 0.012, 0.55, ESCURO, seg=4, unico="blF"); filho(br, fio); fio.location = (dx, dy, -0.28)
        pr = cilindro(_id("blP"), (0, 0, 0), 0.38, 0.05, OURO, seg=20, unico="blO"); filho(br, pr); pr.location = (dx, 0, -0.56)
        pratos.append(pr)
    BRILHO.append(mat(OURO, "blO"))
    return v, br, pratos[0], pratos[1]

def radar6(nome, loc, valores, R=0.85, rotulos=("RIT", "CHU", "PAS", "DRI", "DEF", "FÍS")):
    """Radar de 6 pontas (plano XZ, de frente para a câmera). Devolve (raiz, preenchimento, rótulos)."""
    v = vazio(nome, loc)
    angs = [math.radians(90 - 60 * k) for k in range(6)]
    for k, a in enumerate(angs):
        c = cabo(_id("rdS"), (0, 0, 0), (R * math.cos(a), 0, R * math.sin(a)), 0.035, BRANCO, unico="rdS"); filho(v, c)
        for fr in (0.5, 1.0):
            b = (fr * R * math.cos(angs[(k + 1) % 6]), 0, fr * R * math.sin(angs[(k + 1) % 6]))
            l = cabo(_id("rdL"), (fr * R * math.cos(a), 0, fr * R * math.sin(a)), b, 0.03, ESCURO, unico="rdL"); filho(v, l)
    bm = bmesh.new()
    vs = [bm.verts.new((valores[k] * R * math.cos(a), -0.04, valores[k] * R * math.sin(a))) for k, a in enumerate(angs)]
    bm.faces.new(vs); me = bpy.data.meshes.new(_id("rdF")); bm.to_mesh(me); bm.free()
    fi = bpy.data.objects.new(_id("rdFill"), me); bpy.context.collection.objects.link(fi); fi.data.materials.append(mat(VERDE, "rdFill")); filho(v, fi)
    BRILHO.append(mat(VERDE, "rdFill"))
    rots = []
    for k, a in enumerate(angs):
        t = texto3d(_id("rdT"), rotulos[k], (0, 0, 0), 0.17, BRANCO, 0.03); filho(v, t)
        t.location = ((R + 0.25) * math.cos(a), -0.06, (R + 0.2) * math.sin(a) - 0.05); rots.append(t)
    return v, fi, rots

def seta_v(nome, loc, cima=True, cor=VERDE, s=0.5):
    a = seta3d(nome, 1.0, cor); a.location = loc; a.scale = (s, s, s)
    a.rotation_euler = (0, 0 if cima else math.radians(180), 0); BRILHO.append(a.data.materials[0]); return a

def voar(ob, t0, t1, p0, p1):
    key(ob, "location", t0, p0); key(ob, "location", t1, p1)

# =====================================================================
# ZONA A (x = 0) — gancho: placa "NOTA ??" + lupa; plateia de avaliadores "6 MIL+"; "?" → "4 ETAPAS" + 4 cartões (o 4º gira).
#                 CTA (bloco 5): prancheta + barras + balança → "OLHEIRO + DADO + POSIÇÃO"; placa NOTA com "?" e "COMENTA"
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.20, 0.55, 0.35, 1))
tmi = T(0, "mil"); tvo = T(0, "voluntários"); tno = T(0, "nota"); tde = T(0, "decide"); tsa = T(0, "São"); tul = T(0, "última"); ttp = T(0, "temporada")
pnA = placa_nota("notaA", (X + 1.4, 1.8, 1.55), 1.4); visivel(pnA, 0.0, tsa - 0.1); pop(pnA, 0.05, 1.4)
qqA = texto3d("qqA", "??", (X + 1.4, 1.62, 1.4), 0.62, VERMELHO, 0.1); visivel(qqA, 0.0, tsa - 0.1); pop(qqA, 0.1, 1.0)
key(qqA, "rotation_euler", tde, (math.radians(90), 0, 0)); key(qqA, "rotation_euler", tsa - 0.2, (math.radians(90), 0, math.radians(360)))
luA = lupa("lupaA", (X + 2.35, 1.3, 2.45), 0.9); visivel(luA, 0.0, tsa - 0.1); pop(luA, 0.05, 0.9)
voar(luA, 0.05, tde, (X + 2.45, 1.3, 2.5), (X + 2.2, 1.3, 2.3)); flutuar(luA, tde, tsa - 0.1, 0.1, 0.8)
l6A = texto3d("l6mil", "6 MIL+ VOLUNTÁRIOS", (X + 1.0, 1.3, 3.35), tam("6 MIL+ VOLUNTÁRIOS", 0.28), AMARELO, 0.07); visivel(l6A, 0.0, tde - 0.1); pop(l6A, 0.1, 1.0)
for k in range(8):
    av = avaliador(_id("avA"), (X + 0.25 + k * 0.38, 0.9 + 0.05 * (k % 2), 0.0), [AZUL, VERMELHO, VERDE, ROXO, LARANJA, ROSA, CIANO, AZUL][k], 0.5)
    visivel(av, tmi - 0.3 + 0.05 * k, tsa - 0.1); pop(av, tmi - 0.3 + 0.05 * k, 0.5); pular(av, tvo, tde, 0.12, 0.4 + 0.03 * (k % 3))
iqA = interroga("iqA", (X + 1.0, 1.3, 3.2), 0.45, AMARELO); visivel(iqA, tde - 0.1, tsa - 0.1); pop(iqA, tde - 0.1, 1.0)
l4A = texto3d("l4Etapas", "4 ETAPAS", (X + 1.0, 1.3, 3.35), 0.38, AMARELO, 0.1); visivel(l4A, tsa - 0.1, t1 + 0.3); pop(l4A, tsa - 0.1, 1.0)
for k in range(4):
    ca = cartao(_id("cartA"), (X + 0.6 + k * 0.62, 1.4, 2.4), [AZUL, VERDE, LARANJA, VERMELHO][k], 0.85); visivel(ca, tsa + 0.12 * k, t1 + 0.3)
    pop(ca, tsa + 0.12 * k, 0.85 if k < 3 else 1.0)
    if k == 3: key(ca, "rotation_euler", tul, (0, 0, 0)); key(ca, "rotation_euler", ttp + 0.3, (0, math.radians(360), 0))
pnA2 = placa_nota("notaA2", (X + 1.4, 1.8, 1.2), 1.1); visivel(pnA2, tsa - 0.1, t1 + 0.3); pop(pnA2, tsa, 1.1)
for k, cima in enumerate((True, False)):
    sa = seta_v(_id("setaA"), (X + 2.45, 1.6, 1.0 + 0.6 * k), cima, VERDE if cima else VERMELHO, 0.45); visivel(sa, tul - 0.1, t1 + 0.3); pop(sa, tul - 0.1 + 0.1 * k, 0.45)
# CTA (bloco 5)
t5 = S[5][0]; tol = T(5, "olheiro"); tda = T(5, "dado"); tpo5 = T(5, "posição"); trv = T(5, "revisados"); tvc = T(5, "você"); tin = T(5, "injusta"); tcm = T(5, "Comenta")
prC = prancheta("prCTA", (X + 0.55, 1.5, 1.9), 1.6); visivel(prC, t5 - 0.3, tvc - 0.1); pop(prC, tol - 0.2, 1.6)
for k in range(3):
    bc = caixa(_id("barCTA"), (X + 1.25 + k * 0.28, 1.5, 1.45 + 0.15 * k), (0.2, 0.15, 0.3 + 0.3 * k), [AZUL, VERDE, AMARELO][k], unico=f"barC{k}")
    visivel(bc, t5 - 0.3, tvc - 0.1); pop(bc, tda - 0.2 + 0.06 * k, 1.0)
blC, brC, _p1, _p2 = balanca("balCTA", (X + 2.4, 1.7, 0.6), 0.6); visivel(blC, t5 - 0.3, tvc - 0.1); pop(blC, tpo5 - 0.2, 0.6)
lcC = texto3d("lCombo", "OLHEIRO + DADO + POSIÇÃO", (X + 1.0, 1.3, 3.35), tam("OLHEIRO + DADO + POSIÇÃO", 0.24), VERDE, 0.06); visivel(lcC, t5 - 0.3, tvc - 0.1); pop(lcC, tol - 0.2, 1.0)
pnC = placa_nota("notaCTA", (X + 1.4, 1.8, 1.5), 1.4); visivel(pnC, tvc - 0.1); pop(pnC, tvc - 0.1, 1.4)
iqC = interroga("iqCTA", (X + 1.4, 1.62, 1.3), 0.4, VERMELHO); visivel(iqC, tvc - 0.1); pop(iqC, tvc, 1.0)
liC = texto3d("lInjusta", "NOTA INJUSTA?", (X + 1.0, 1.3, 3.35), tam("NOTA INJUSTA?", 0.32), AMARELO, 0.08); visivel(liC, tvc - 0.1, tcm - 0.1); pop(liC, tin - 0.3, 1.0)
lcm = texto3d("lComenta", "COMENTA O NOME", (X + 1.0, 1.3, 3.35), tam("COMENTA O NOME", 0.3), VERDE, 0.08); visivel(lcm, tcm - 0.1); pop(lcm, tcm - 0.1, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t5 - 0.3, FIM)
espanto(px, 0.05, 1.1); apontar(px, tmi - 0.1, 1.0, "D", 30); pensar(px, tde - 0.1, 1.0); apontar(px, tsa, 1.1, "D", 40); apontar(px, tul - 0.1, 0.9, "D", 60)
apontar(px, tol - 0.2, 0.8, "D", 30); apontar(px, tda - 0.2, 0.8, "D", 40); apontar(px, tpo5 - 0.2, 0.8, "D", 60); pensar(px, tvc - 0.1, 0.9); comemorar(px, tcm - 0.1, 1.0)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tde, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t5, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t5 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — etapa 1: os olheiros. Arquibancada de avaliadores com pranchetas (TREINADORES · OLHEIROS · TORCEDORES);
#                 envelopes de sugestão voando para a mesa da EA; check verde "A EA CONFERE" (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.85, 0.38, 0.30, 1))
tet = T(1, "Etapa"); tfi = T(1, "FIFA"); ttr = T(1, "treinadores"); tob = T(1, "olheiros", 1); tto = T(1, "torcedor"); tsu = T(1, "sugestões"); tna = T(1, "nada")
tea = T(1, "EA"); tcf = T(1, "conferir")
tP1 = texto3d("tEt1", "ETAPA 1: OS OLHEIROS", (X + 1.0, 1.3, ZT), tam("ETAPA 1: OS OLHEIROS", 0.24), AMARELO, 0.07); visivel(tP1, t0 - 0.3); pop(tP1, tet - 0.15, 1.0)
for k in range(3):
    caixa(_id("degB"), (X + 1.4, 2.0 + 0.5 * k, 0.15 + 0.3 * k), (3.2, 0.5, 0.3 + 0.6 * k), [CINZA_B, CINZA_I, CINZA_B][k], unico=f"degB{k}")
random.seed(1717)
for k in range(9):
    fila = k // 3; col = k % 3
    av = avaliador(_id("avB"), (X + 0.6 + col * 0.8 + 0.2 * fila, 1.95 + 0.5 * fila, 0.3 + 0.6 * fila), [AZUL, VERMELHO, VERDE, ROXO, LARANJA, ROSA, CIANO, AZUL, VERDE][k], 0.55)
    visivel(av, t0 - 0.3, tsu + 0.2); pop(av, ttr - 0.3 + 0.06 * k, 0.55); pular(av, tto, tsu, 0.1, 0.4 + 0.04 * (k % 3))
lfB = texto3d("lFifa", "DESDE OS TEMPOS DO FIFA", (X + 1.0, 1.3, 3.35), tam("DESDE OS TEMPOS DO FIFA", 0.24), BRANCO, 0.06); visivel(lfB, t0 - 0.3, ttr - 0.1); pop(lfB, tfi - 0.3, 1.0)
ltB = texto3d("lTrein", "TREINADORES", (X + 1.0, 1.3, 3.35), 0.3, AZUL, 0.08); visivel(ltB, ttr - 0.1, tob - 0.1); pop(ltB, ttr - 0.1, 1.0)
loB = texto3d("lOlh", "OLHEIROS", (X + 1.0, 1.3, 3.35), 0.32, ROXO, 0.08); visivel(loB, tob - 0.1, tto - 0.1); pop(loB, tob - 0.1, 1.0)
lcB = texto3d("lTorc", "TORCEDORES", (X + 1.0, 1.3, 3.35), 0.32, VERMELHO, 0.08); visivel(lcB, tto - 0.1, tsu - 0.1); pop(lcB, tto - 0.1, 1.0)
luB = lupa("lupaB", (X + 2.4, 1.3, 1.4), 1.1); visivel(luB, tob - 0.1, tsu); pop(luB, tob - 0.1, 1.1); flutuar(luB, tob, tsu, 0.15, 0.8)
mesa = caixa("mesaB", (X + 2.3, 1.2, 0.45), (1.2, 0.7, 0.9), MADEIRA); visivel(mesa, tsu - 0.2); pop(mesa, tsu - 0.2, 1.0)
for k in range(5):
    en = cartao(_id("envB"), (0, 0, 0), BRANCO, 0.6); visivel(en, tsu + 0.12 * k, t1 + 0.3)
    voar(en, tsu + 0.12 * k, tsu + 0.12 * k + 0.7, (X + 0.6 + 0.3 * k, 1.8, 1.8 + 0.2 * (k % 2)), (X + 2.2 + 0.05 * k, 1.2, 0.95 + 0.04 * k))
lsB = texto3d("lSug", "SUGESTÕES", (X + 1.0, 1.3, 3.35), 0.32, AMARELO, 0.08); visivel(lsB, tsu - 0.1, tna - 0.1); pop(lsB, tsu - 0.1, 1.0)
xB = xis("xisB", (X + 1.3, 1.2, 1.6), 0.9); visivel(xB, tna - 0.1, tcf - 0.1); pop(xB, tna - 0.1, 1.0)
chB = check("checkB", (X + 1.3, 1.2, 1.6), 1.4); visivel(chB, tcf - 0.1); pop(chB, tcf - 0.1, 1.4)
leB = texto3d("lConf", "A EA CONFERE", (X + 1.0, 1.3, 3.35), tam("A EA CONFERE", 0.32), VERDE, 0.08); visivel(leB, tna - 0.1); pop(leB, tea - 0.2, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tet, 1.0); apontar(pxB, ttr - 0.1, 1.0, "D", 50); apontar(pxB, tto - 0.1, 0.9, "D", 30); apontar(pxB, tsu - 0.1, 1.0, "D", 20); espanto(pxB, tna - 0.1, 0.9); comemorar(pxB, tcf - 0.1, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tsu, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — etapa 2: os números. Ficha gigante com linhas "300+ CAMPOS"; globo + barras que crescem "OPTA",
#                 "DESDE O FC 24", "200+ COMPETIÇÕES" (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.30, 0.55, 0.90, 1))
tet = T(2, "Etapa"); tjo = T(2, "jogador"); ttz = T(2, "trezentos"); tfi = T(2, "ficha"); tds = T(2, "desde"); tvq = T(2, "vinte"); top = T(2, "Opta"); tdz = T(2, "duzentas"); taj = T(2, "ajustar")
tP2 = texto3d("tEt2", "ETAPA 2: OS NÚMEROS", (X + 1.0, 1.3, ZT), tam("ETAPA 2: OS NÚMEROS", 0.24), AMARELO, 0.07); visivel(tP2, t0 - 0.3); pop(tP2, tet - 0.15, 1.0)
fiC = placa("fichaC", (X + 1.4, 1.9, 1.5), 2.2, 2.2, PAPEL, ESCURO); visivel(fiC, t0 - 0.3, tds - 0.1); pop(fiC, tjo - 0.2, 1.0)
for k in range(10):
    li = caixa(_id("linC"), (X + 0.55, 1.8, 2.4 - k * 0.2), (0.35, 0.05, 0.08), [AZUL, VERDE, LARANJA, ROXO, VERMELHO][k % 5], unico=f"linC{k % 5}")
    visivel(li, ttz - 0.2 + 0.05 * k, tds - 0.1); pop(li, ttz - 0.2 + 0.05 * k, 1.0)
    br_ = caixa(_id("valC"), (X + 1.65, 1.8, 2.4 - k * 0.2), (1.2 - 0.07 * ((k * 3) % 7), 0.05, 0.08), CINZA, unico="valC")
    visivel(br_, ttz + 0.05 * k, tds - 0.1); pop(br_, ttz + 0.05 * k, 1.0)
l3C = texto3d("l300", "300+ CAMPOS", (X + 1.0, 1.3, 3.35), 0.32, AMARELO, 0.08); visivel(l3C, ttz - 0.3, tds - 0.1); pop(l3C, ttz - 0.3, 1.0)
glC = globo("globoC", (X + 0.7, 1.7, 1.6), 1.6); visivel(glC, tds - 0.2); pop(glC, top - 0.3, 1.6)
key(glC, "rotation_euler", top - 0.3, (0, 0, 0)); key(glC, "rotation_euler", t1 + 0.3, (0, 0, math.radians(200)))
for k in range(4):
    m_, en_, _ = barra(_id("barC"), X + 1.75 + k * 0.42, 1.7, 0.2, 2.0, 0.3, [AZUL, VERDE, AMARELO, VERMELHO][k])
    visivel(m_, tds - 0.2); visivel(en_, tds - 0.2); pop(m_, tds - 0.2 + 0.06 * k, 1.0); encher(en_, tdz - 0.4 + 0.1 * k, tdz + 0.6 + 0.1 * k, 0.05, [0.5, 0.8, 0.65, 1.0][k])
lfC = texto3d("lFc24", "DESDE O FC 24", (X + 1.0, 1.3, 3.35), tam("DESDE O FC 24", 0.32), BRANCO, 0.08); visivel(lfC, tds - 0.1, top - 0.1); pop(lfC, tds - 0.1, 1.0)
loC = texto3d("lOpta", "DADOS DA OPTA", (X + 1.0, 1.3, 3.35), tam("DADOS DA OPTA", 0.32), CIANO, 0.08); visivel(loC, top - 0.1, tdz - 0.1); pop(loC, top - 0.1, 1.0)
l2C = texto3d("l200", "200+ COMPETIÇÕES", (X + 1.0, 1.3, 3.35), tam("200+ COMPETIÇÕES", 0.3), AMARELO, 0.08); visivel(l2C, tdz - 0.1); pop(l2C, tdz - 0.1, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tet, 1.0); apontar(pxC, tjo - 0.1, 1.0, "D", 40); espanto(pxC, ttz - 0.2, 1.0); apontar(pxC, top - 0.2, 1.0, "D", 30); comemorar(pxC, tdz - 0.1, 1.2); apontar(pxC, taj, 0.9, "D", 60)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tds - 0.15, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — etapa 3: a posição. Radar de 6 pontas (RIT CHU PAS DRI DEF FÍS) "35+ ATRIBUTOS" / "6 GRANDES";
#                 balança: escudo (DESARME) pesa mais que bola (FINALIZAÇÃO) "PESO POR POSIÇÃO" (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.25, 0.65, 0.65, 1))
tet = T(3, "Etapa"); ttc = T(3, "trinta"); tat = T(3, "atributos"); tse = T(3, "seis"); tri = T(3, "ritmo"); tfs = T(3, "físico"); tge = T(3, "geral"); tpe = T(3, "pesa")
tps = T(3, "posição", 1); tza = T(3, "zagueiro"); tdsm = T(3, "desarme"); tfn = T(3, "finalização")
tP3 = texto3d("tEt3", "ETAPA 3: A POSIÇÃO", (X + 1.0, 1.3, ZT), tam("ETAPA 3: A POSIÇÃO", 0.24), AMARELO, 0.07); visivel(tP3, t0 - 0.3); pop(tP3, tet - 0.15, 1.0)
rdD, fiD, rotD = radar6("radarD", (X + 1.45, 1.7, 1.55), (0.85, 0.6, 0.75, 0.9, 0.45, 0.7), 0.85)
visivel(rdD, t0 - 0.3, tge - 0.1); pop(rdD, ttc - 0.3, 1.0)
fiD.scale = (0.02, 1, 0.02); fiD.keyframe_insert("scale", frame=f(tat - 0.1)); fiD.scale = (1, 1, 1); fiD.keyframe_insert("scale", frame=f(tfs + 0.3))
for k, (rt, pal) in enumerate(zip(rotD, ("ritmo", "chute", "passe", "drible", "defesa", "físico"))):
    tk = T(3, pal); visivel(rt, tk - 0.1, tge - 0.1); pop(rt, tk - 0.1, 1.0)
l35 = texto3d("l35", "35+ ATRIBUTOS", (X + 1.0, 1.3, 3.35), tam("35+ ATRIBUTOS", 0.32), AMARELO, 0.08); visivel(l35, ttc - 0.3, tse - 0.1); pop(l35, ttc - 0.3, 1.0)
l6g = texto3d("l6g", "6 GRANDES", (X + 1.0, 1.3, 3.35), 0.34, VERDE, 0.09); visivel(l6g, tse - 0.1, tge - 0.1); pop(l6g, tse - 0.1, 1.0)
blD, brD, peD, pdD = balanca("balD", (X + 1.4, 1.8, 0.0), 1.0); visivel(blD, tge - 0.2); pop(blD, tge - 0.2, 1.0)
esD = escudo_def("escD", (0, 0, 0), 1.0, AZUL); filho(peD, esD); esD.location = (0, 0, 0.28); visivel(esD, tdsm - 0.2); pop(esD, tdsm - 0.2, 1.0)
boD = bola("bolaD", (0, 0, 0), 0.9); filho(pdD, boD); boD.location = (0, 0, 0.26); visivel(boD, tfn - 0.3); pop(boD, tfn - 0.3, 0.9)
key(brD, "rotation_euler", tge, (0, math.radians(8), 0)); key(brD, "rotation_euler", tps, (0, math.radians(-8), 0)); key(brD, "rotation_euler", tza, (0, 0, 0))
key(brD, "rotation_euler", tdsm, (0, math.radians(-4), 0)); key(brD, "rotation_euler", tfn + 0.4, (0, math.radians(-14), 0))
lpD = texto3d("lPeso", "PESO POR POSIÇÃO", (X + 1.0, 1.3, 3.35), tam("PESO POR POSIÇÃO", 0.3), AMARELO, 0.08); visivel(lpD, tge - 0.1, tza - 0.1); pop(lpD, tpe - 0.2, 1.0)
lzD = texto3d("lZag", "ZAGUEIRO", (X + 1.0, 1.3, 3.35), 0.34, AZUL, 0.09); visivel(lzD, tza - 0.1, tdsm - 0.1); pop(lzD, tza - 0.1, 1.0)
ldD = texto3d("lDes", "DESARME > FINALIZAÇÃO", (X + 1.0, 1.3, 3.35), tam("DESARME > FINALIZAÇÃO", 0.24), VERDE, 0.06); visivel(ldD, tdsm - 0.1); pop(ldD, tdsm - 0.1, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tet, 1.0); apontar(pxD, ttc - 0.2, 1.0, "D", 50); apontar(pxD, tri - 0.1, 1.2, "D", 70); apontar(pxD, tfs - 0.2, 0.8, "D", 30); pensar(pxD, tpe - 0.1, 1.0)
espanto(pxD, tza - 0.1, 0.9); apontar(pxD, tdsm - 0.1, 0.9, "D", 20); comemorar(pxD, tfn + 0.3, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tge - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — etapa 4: a temporada. Placa NOTA com setas sobe/desce "NÃO É FIXA"; "ATUALIZAÇÃO DE FORMA";
#                 calendário "JANEIRO" + seta circular "REVISÃO GERAL" (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.55, 0.85, 0.45, 1), (0.45, 0.75, 0.38, 1), (0.45, 0.30, 0.60, 1))
tet = T(4, "Etapa"); tnf = T(4, "não"); tfx = T(4, "fixa"); tpr = T(4, "própria"); tat = T(4, "atualizações"); tco = T(4, "começo"); trv = T(4, "revisão")
tP4 = texto3d("tEt4", "ETAPA 4: A TEMPORADA", (X + 1.0, 1.3, ZT), tam("ETAPA 4: A TEMPORADA", 0.24), AMARELO, 0.07); visivel(tP4, t0 - 0.3); pop(tP4, tet - 0.15, 1.0)
pnE = placa_nota("notaE", (X + 1.3, 1.8, 1.5), 1.4); visivel(pnE, t0 - 0.3, tco - 0.1); pop(pnE, t0, 1.4)
suE = seta_v("sobeE", (X + 1.3, 1.6, 1.25), True, VERDE, 0.55); visivel(suE, tnf - 0.1, tco - 0.1); pop(suE, tnf - 0.1, 0.55)
deE = seta_v("desceE", (X + 1.3, 1.6, 1.25), False, VERMELHO, 0.55)
visivel_janelas(deE, [(tfx + 0.4, tpr - 0.05), (tat + 0.5, tco - 0.1)])
visivel_janelas(suE, [(tnf - 0.1, tfx + 0.4), (tpr - 0.05, tat + 0.5)])
lnE = texto3d("lFixa", "NÃO É FIXA", (X + 1.0, 1.3, 3.35), 0.34, VERMELHO, 0.09); visivel(lnE, tnf - 0.1, tat - 0.1); pop(lnE, tnf - 0.1, 1.0)
laE = texto3d("lForma", "ATUALIZAÇÃO DE FORMA", (X + 1.0, 1.3, 3.35), tam("ATUALIZAÇÃO DE FORMA", 0.24), CIANO, 0.06); visivel(laE, tat - 0.1, tco - 0.1); pop(laE, tat - 0.1, 1.0)
caE = calendario("calE", (X + 1.3, 2.2, 1.45), 1.2); visivel(caE, tco - 0.2); pop(caE, tco - 0.2, 1.2)
ljE = texto3d("lJan", "JANEIRO", (X + 1.3, 2.05, 2.17), 0.18, BRANCO, 0.03); visivel(ljE, tco - 0.1); pop(ljE, tco - 0.1, 1.0)
svE = seta_volta("setaE", (X + 2.5, 1.6, 1.0), 1.0, VERDE); visivel(svE, trv - 0.3); pop(svE, trv - 0.3, 1.0)
key(svE, "rotation_euler", trv - 0.3, (0, 0, 0)); key(svE, "rotation_euler", t1 + 0.3, (0, math.radians(-540), 0))
lrE = texto3d("lRev", "REVISÃO NO COMEÇO DO ANO", (X + 1.0, 1.3, 3.35), tam("REVISÃO NO COMEÇO DO ANO", 0.24), AMARELO, 0.06); visivel(lrE, tco - 0.1); pop(lrE, tco - 0.1, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
pensar(pxE, tet, 1.0); espanto(pxE, tnf - 0.1, 1.0); apontar(pxE, tpr - 0.1, 1.0, "D", 40); apontar(pxE, tco - 0.1, 1.0, "D", 50); comemorar(pxE, trv - 0.1, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tco - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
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





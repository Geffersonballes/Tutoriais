"""Série 2 — 'Detalhes do GTA 6 que ninguém percebe' (02/12, games; estilo C cartoon, mascote Pixel, visual nível 2;
formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, personagem ou arte da Rockstar; sem armas): lupa + 5 peças (gancho) ·
areia que afunda com pegadas e pedestres com pouca x muita areia nos pés · mapa com chuva de um lado e sol do outro,
nuvem ao longe, poças · vento barrado por prédios, mar calmo x agitado, barco balança, avião treme · medidor de
esforço x gotas de suor, globo de balada e haltere · geladeira velha que treme e faz barulho x geladeira nova com
zumbido · 5 peças "o mundo reage" · CTA AREIA / CHUVA / GELADEIRA.
Base: cena_gta6_seis_estrelas.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_detalhes.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(3012)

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

# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca, sem armas)
def estrela(nome, loc, s=1.0, cor=OURO, emite=True):
    """Estrela de 5 pontas de frente para a câmera."""
    e = cilindro(nome, loc, 0.6 * s, 0.18 * s, cor, seg=10, unico="estrela" + str(cor[:3]))
    e.rotation_euler = (math.radians(90), 0, 0)
    bm = bmesh.new(); bm.from_mesh(e.data)
    for v in bm.verts:
        ang = math.atan2(v.co.y, v.co.x); k = round((ang + math.pi) / (2 * math.pi / 10))
        if k % 2: v.co.x *= 0.45; v.co.y *= 0.45
    bm.to_mesh(e.data); bm.free()
    if emite: BRILHO.append(e.data.materials[0])
    return e

def estrela_vazada(nome, loc, s=1.0, cor=BRANCO, miolo=(0.16, 0.17, 0.22, 1)):
    """Estrela 'vazada': contorno claro + miolo escuro na frente."""
    v = vazio(nome, loc)
    a = estrela(_id("evA"), (0, 0, 0), s, cor); filho(v, a); a.location = (0, 0, 0)
    b = estrela(_id("evB"), (0, 0, 0), s * 0.62, miolo, emite=False); filho(v, b); b.location = (0, -0.1 * s, 0)
    return v

def painel_estrelas(nome, x, z, y=1.7, s=0.26, n=6):
    """Placa escura com n estrelas cinzentas (apagadas). Devolve (objs, lista de posições)."""
    larg = n * s * 1.45 + 0.3
    p = caixa(nome, (x, y, z), (larg, 0.12, s * 2.2), ESCURO); liso(p)
    obs = [p]; pos = []
    for k in range(n):
        px_ = x - larg / 2 + 0.15 + s * 0.72 + k * s * 1.45
        e = estrela(_id(nome + "g"), (px_, y - 0.12, z), s, CINZA_E, emite=False); obs.append(e); pos.append((px_, y - 0.2, z))
    return obs, pos

def acender(pos, t, s=0.26, cor=OURO, fim=None):
    """Estrela dourada que aparece por cima de uma cinzenta."""
    e = estrela(_id("acesa"), pos, s, cor); visivel(e, t, fim); pop(e, t, 1.0)
    return e

def olho(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("olB"), (0, 0, 0), 0.4, BRANCO, sub=3, unico="olB"); filho(v, b); b.scale = (1.35, 0.5, 0.85); liso(b)
    i = cilindro(_id("olI"), (0, 0, 0), 0.2, 0.05, AZUL, seg=24, unico="olI"); filho(v, i); i.location = (0, -0.2, 0); i.rotation_euler = (math.radians(90), 0, 0)
    p = cilindro(_id("olP"), (0, 0, 0), 0.09, 0.05, ESCURO, seg=20, unico="olP"); filho(v, p); p.location = (0, -0.23, 0); p.rotation_euler = (math.radians(90), 0, 0)
    for sz in (-1, 1):
        c = caixa(_id("olC"), (0, 0, 0), (1.15, 0.08, 0.08), ESCURO, unico="olC"); filho(v, c); c.location = (0, -0.05, sz * 0.36)
    return v

def sino(nome, loc, s=1.0):
    """Sino de alarme genérico (cúpula vermelha + martelinho)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = cilindro(_id("siC"), (0, 0, 0), 0.45, 0.25, VERMELHO, seg=24, unico="siC"); filho(v, c); c.rotation_euler = (math.radians(90), 0, 0); liso(c)
    m = esfera(_id("siM"), (0, 0, 0), 0.1, PRATA, sub=2, unico="siM"); filho(v, m); m.location = (0, -0.2, 0)
    b = caixa(_id("siB"), (0, 0, 0), (0.3, 0.2, 0.25), CINZA_E, unico="siB"); filho(v, b); b.location = (0, 0.1, -0.55)
    BRILHO.append(mat(VERMELHO, "siC"))
    return v

def camera_poste(nome, loc, s=1.0):
    """Câmera de segurança genérica num poste, virada para a frente."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    pt = cilindro(_id("cpP"), (0, 0, 0), 0.06, 2.2, CINZA_B, seg=10, unico="cpP"); filho(v, pt); pt.location = (0, 0.2, 1.1)
    br = caixa(_id("cpB"), (0, 0, 0), (0.5, 0.08, 0.08), CINZA_B, unico="cpP"); filho(v, br); br.location = (-0.2, 0.2, 2.15)
    c = caixa(_id("cpC"), (0, 0, 0), (0.7, 0.4, 0.32), BRANCO, unico="cpC"); filho(v, c); c.location = (-0.4, 0.05, 2.0); liso(c)
    l = cilindro(_id("cpL"), (0, 0, 0), 0.12, 0.1, ESCURO, seg=16, unico="cpL"); filho(v, l); l.location = (-0.4, -0.18, 2.0); l.rotation_euler = (math.radians(90), 0, 0)
    led = esfera(_id("cpR"), (0, 0, 0), 0.04, VERMELHO, sub=1, unico="cpR"); filho(v, led); led.location = (-0.15, -0.16, 2.1)
    return v

def placa_icone(nome, loc, texto, s=1.0):
    """Placa vermelha (ícone de pista) com o nome embaixo."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    p = caixa(_id("piP"), (0, 0, 0), (0.75, 0.1, 0.75), VERMELHO, unico="piP"); filho(v, p); liso(p)
    BRILHO.append(mat(VERMELHO, "piP"))
    t = texto3d(_id("piT"), texto, (0, 0, 0), 0.16, BRANCO, 0.04); filho(v, t); t.location = (0, -0.08, -0.55)
    return v, p

def simbolo_rosto(pai):
    h = esfera(_id("srH"), (0, 0, 0), 0.22, PELE, sub=3, unico="pele"); filho(pai, h); h.location = (0, -0.1, 0.02); liso(h)
    c = esfera(_id("srC"), (0, 0, 0), 0.23, ESCURO, sub=2, unico="srC"); filho(pai, c); c.location = (0, -0.06, 0.12); c.scale = (1, 1, 0.6)

def simbolo_roupa(pai, cor=AMARELO):
    c = caixa(_id("ssC"), (0, 0, 0), (0.3, 0.05, 0.36), cor, unico="ssC" + str(cor[0])); filho(pai, c); c.location = (0, -0.08, -0.04)
    for sx in (-1, 1):
        m = caixa(_id("ssM"), (0, 0, 0), (0.16, 0.05, 0.12), cor, unico="ssC" + str(cor[0])); filho(pai, m); m.location = (sx * 0.2, -0.08, 0.08)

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

def helicoptero(nome, loc, s=1.0, cor=AZUL):
    """Helicóptero genérico (sem texto) com holofote. Devolve (raiz, rotor)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("heC"), (0, 0, 0), 0.6, cor, sub=3, unico="heC"); filho(v, c); c.scale = (1.5, 0.8, 0.8); liso(c)
    j = esfera(_id("heJ"), (0, 0, 0), 0.42, (0.70, 0.90, 1.0, 1), sub=3, unico="heJ"); filho(v, j); j.location = (0.55, -0.12, 0.05); j.scale = (1.0, 0.8, 0.8)
    cd = cilindro(_id("heT"), (0, 0, 0), 0.12, 1.6, cor, seg=10, unico="heC"); filho(v, cd); cd.location = (-1.5, 0, 0.15); cd.rotation_euler = (0, math.radians(90), 0)
    ft = caixa(_id("heF"), (0, 0, 0), (0.3, 0.08, 0.6), cor, unico="heC"); filho(v, ft); ft.location = (-2.25, 0, 0.4)
    for dy in (-0.45, 0.45):
        e = caixa(_id("heE"), (0, 0, 0), (1.6, 0.08, 0.08), ESCURO, unico="heE"); filho(v, e); e.location = (0, dy, -0.65)
    m = cilindro(_id("heM"), (0, 0, 0), 0.08, 0.3, ESCURO, seg=8, unico="heE"); filho(v, m); m.location = (0, 0, 0.6)
    rot = vazio(_id("heR")); filho(v, rot); rot.location = (0, 0, 0.76)
    for a in (0, 90):
        p = caixa(_id("heP"), (0, 0, 0), (3.2, 0.14, 0.04), ESCURO, unico="heE"); filho(rot, p); p.rotation_euler = (0, 0, math.radians(a))
    luz = cilindro(_id("heL"), (0, 0, 0), 0.08, 2.2, (1.0, 0.95, 0.55, 1), seg=16, r2=0.7, unico="heL"); filho(v, luz); luz.location = (0.6, 0, -1.6)
    BRILHO.append(mat((1.0, 0.95, 0.55, 1), "heL"))
    return v, rot

def tapete_pregos(nome, loc, larg=2.4):
    v = vazio(nome, loc)
    b = caixa(_id("tpB"), (0, 0, 0), (larg, 0.5, 0.06), ESCURO, unico="tpB"); filho(v, b)
    for k in range(9):
        p = cilindro(_id("tpP"), (0, 0, 0), 0.06, 0.18, PRATA, seg=6, r2=0.0, unico="tpP"); filho(v, p); p.location = (-larg / 2 + 0.15 + k * (larg - 0.3) / 8, -0.05, 0.11)
    return v

def mapa_mini(nome, x, y=1.7, z=1.15):
    """Mapa em miniatura genérico: mar azul, ilha verde, quarteirões e estradas (sem nomes)."""
    obs = [caixa(_id(nome + "m"), (x, y, z), (2.9, 1.4, 0.1), (0.25, 0.65, 0.90, 1))]
    il = esfera(_id(nome + "i"), (x, y, z + 0.05), 1.0, (0.35, 0.75, 0.40, 1), sub=2); il.scale = (1.25, 0.6, 0.06); liso(il); obs.append(il)
    random.seed(77)
    for k in range(10):
        bx = x - 0.9 + random.random() * 1.8; by = y - 0.3 + random.random() * 0.6
        obs.append(caixa(_id(nome + "q"), (bx, by, z + 0.15), (0.2, 0.2, 0.1 + random.random() * 0.25), [BRANCO, ROSA, AMARELO, CIANO][k % 4], unico=f"mq{k % 4}"))
    obs.append(caixa(_id(nome + "e"), (x, y - 0.05, z + 0.12), (2.3, 0.08, 0.02), CINZA_B))
    obs.append(caixa(_id(nome + "e2"), (x + 0.2, y, z + 0.12), (0.08, 1.0, 0.02), CINZA_B))
    return obs

def zona_vermelha(nome, loc, r=0.4):
    z = cilindro(nome, loc, r, 0.05, VERMELHO, seg=32, unico="zonaV"); BRILHO.append(mat(VERMELHO, "zonaV"))
    return z

def radar_disco(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("rdD"), (0, 0, 0), 0.7, 0.08, (0.05, 0.25, 0.12, 1), seg=32, unico="rdD"); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    for r in (0.3, 0.55):
        a = anel(_id("rdA"), (0, 0, 0), r, 0.015, VERDE, seg=32, unico="rdA"); filho(v, a); a.location = (0, -0.05, 0); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(VERDE, "rdA"))
    seta = caixa(_id("rdS"), (0, 0, 0), (0.08, 0.04, 0.16), BRANCO, unico="rdS"); filho(v, seta); seta.location = (0, -0.07, 0)
    piv = vazio(_id("rdV")); filho(v, piv); piv.location = (0, -0.06, 0)
    var = caixa(_id("rdW"), (0, 0, 0), (0.6, 0.02, 0.03), VERDE, unico="rdA"); filho(piv, var); var.location = (0.3, 0, 0)
    return v, piv

def grade(nome, loc, s=1.0):
    """Grade de cela genérica (barras)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(5):
        b = cilindro(_id("grB"), (0, 0, 0), 0.04, 1.2, CINZA_B, seg=8, unico="grB"); filho(v, b); b.location = (-0.4 + k * 0.2, -0.1, 0)
    for sz in (-1, 1):
        t = caixa(_id("grT"), (0, 0, 0), (1.0, 0.08, 0.08), CINZA_E, unico="grT"); filho(v, t); t.location = (0, -0.1, sz * 0.6)
    return v

def tenis(nome, loc, s=1.0, cor=VERDE):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("teC"), (0, 0, 0), (0.8, 0.35, 0.28), cor, unico="teC"); filho(v, c); liso(c)
    b = caixa(_id("teB"), (0, 0, 0), (0.85, 0.37, 0.1), BRANCO, unico="teB"); filho(v, b); b.location = (0, 0, -0.17)
    p = caixa(_id("teP"), (0, 0, 0), (0.35, 0.33, 0.25), cor, unico="teC"); filho(v, p); p.location = (-0.22, 0, 0.22)
    return v

def girar_y(ob, t0, t1, rps=4.0):
    ob.rotation_euler = (0, 0, 0); ob.keyframe_insert("rotation_euler", frame=f(t0), index=2)
    ob.rotation_euler = (0, 0, 2 * math.pi * rps * (t1 - t0)); ob.keyframe_insert("rotation_euler", frame=f(t1), index=2)
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == "rotation_euler":
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

def lupa(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("lupaA"), (0, 0, 0), 0.45, 0.07, ESCURO, seg=28, unico="lupaA"); filho(v, a); a.location = (0, 0, 0); a.rotation_euler = (math.radians(90), 0, 0)
    vd = cilindro(_id("lupaV"), (0, 0, 0), 0.42, 0.03, (0.75, 0.92, 1.0, 1), seg=28, unico="lupaV"); filho(v, vd); vd.location = (0, 0, 0); vd.rotation_euler = (math.radians(90), 0, 0)
    c = cilindro(_id("lupaC"), (0, 0, 0), 0.07, 0.6, LARANJA, seg=10, unico="lupaC"); filho(v, c); c.location = (0.45, 0, -0.45); c.rotation_euler = (0, math.radians(45), 0)
    return v

def girar_plano(ob, t0, t1, rps=0.5):
    """Giro contínuo no plano de frente para a câmera (eixo Y)."""
    ob.rotation_euler = (0, 0, 0); ob.keyframe_insert("rotation_euler", frame=f(t0), index=1)
    ob.rotation_euler = (0, 2 * math.pi * rps * (t1 - t0), 0); ob.keyframe_insert("rotation_euler", frame=f(t1), index=1)
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == "rotation_euler":
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

def piscar(ob, t0, t1, periodo=0.4):
    jan = []; t = t0
    while t < t1:
        jan.append((t, min(t1, t + periodo * 0.55))); t += periodo
    visivel_janelas(ob, jan)

# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca, sem armas)
AREIA = (0.96, 0.84, 0.58, 1); AREIA_E = (0.80, 0.66, 0.40, 1); AGUA = (0.25, 0.62, 0.95, 1); AGUA_E = (0.15, 0.45, 0.80, 1)
NUVEM = (0.92, 0.94, 0.98, 1); NUVEM_E = (0.42, 0.45, 0.55, 1)

def nuvem(nome, loc, s=1.0, cor=NUVEM):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx, dz, r in ((-0.45, 0, 0.38), (0, 0.15, 0.5), (0.45, 0, 0.36), (0.2, -0.12, 0.32), (-0.2, -0.12, 0.32)):
        b = esfera(_id("nuB"), (0, 0, 0), r, cor, sub=2, unico="nu" + str(cor[0])); filho(v, b); b.location = (dx, 0, dz); liso(b)
    return v

def sol3d(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("soC"), (0, 0, 0), 0.42, AMARELO, sub=3, unico="soC"); filho(v, c); liso(c)
    for k in range(8):
        a = math.radians(45 * k)
        r = caixa(_id("soR"), (0, 0, 0), (0.28, 0.06, 0.08), LARANJA, unico="soR"); filho(v, r)
        r.location = (0.66 * math.cos(a), 0, 0.66 * math.sin(a)); r.rotation_euler = (0, -a, 0)
    BRILHO.append(mat(AMARELO, "soC")); BRILHO.append(mat(LARANJA, "soR"))
    return v

def chuva(nome, x0, x1, y, ztop, zbot, t0, t1, n=10, periodo=0.45):
    """Gotas finas caindo em laço entre t0 e t1."""
    obs = []
    random.seed(len(nome) * 7)
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n; off = random.random() * periodo
        g = cilindro(_id(nome + "g"), (x, y, ztop), 0.045, 0.3, AGUA, seg=6, unico="gota"); visivel(g, t0, t1)
        t = t0 - off
        while t < t1:
            key(g, "location", max(t0, t), (x, y, ztop), "LINEAR"); key(g, "location", t + periodo, (x, y, zbot), "LINEAR")
            t += periodo + 1 / 30
        obs.append(g)
    return obs

def poca(nome, loc, r=0.35):
    p = cilindro(nome, loc, r, 0.03, AGUA, seg=24, unico="poca"); p.scale = (1, 0.55, 1); BRILHO.append(mat(AGUA, "poca"))
    return p

def pegada(nome, loc, lado=1):
    v = vazio(nome, loc)
    s = esfera(_id("pgS"), (0, 0, 0), 0.12, AREIA_E, sub=2, unico="pg"); filho(v, s); s.scale = (1.0, 1.6, 0.15); s.location = (0, 0, 0)
    c = esfera(_id("pgC"), (0, 0, 0), 0.08, AREIA_E, sub=2, unico="pg"); filho(v, c); c.scale = (1.0, 1.0, 0.15); c.location = (0, -0.2, 0)
    return v

def predio(nome, loc, h, cor):
    p = caixa(nome, (loc[0], loc[1], h / 2), (0.7, 0.7, h), cor); liso(p)
    for k in range(int(h / 0.45)):
        j = caixa(_id("jan"), (0, 0, 0), (0.45, 0.04, 0.18), (0.70, 0.88, 1.0, 1), unico="painelLuz"); filho(p, j)
        j.location = (0, -0.36, 0.3 + k * 0.42 - h / 2)
    return p

def barco(nome, loc, s=1.0, cor=BRANCO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("baC"), (0, 0, 0), (1.6, 0.6, 0.35), cor, unico="baC"); filho(v, c); liso(c)
    p = cilindro(_id("baP"), (0, 0, 0), 0.3, 0.6, cor, seg=3, unico="baC"); filho(v, p); p.location = (0.9, 0, 0); p.rotation_euler = (math.radians(90), 0, math.radians(90))
    k = caixa(_id("baK"), (0, 0, 0), (0.6, 0.45, 0.35), AZUL, unico="baK"); filho(v, k); k.location = (-0.2, 0, 0.35)
    return v

def aviao(nome, loc, s=1.0, cor=BRANCO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    f_ = cilindro(_id("avF"), (0, 0, 0), 0.22, 2.0, cor, seg=12, unico="avF"); filho(v, f_); f_.rotation_euler = (0, math.radians(90), 0); liso(f_)
    n = esfera(_id("avN"), (0, 0, 0), 0.22, cor, sub=2, unico="avF"); filho(v, n); n.location = (1.0, 0, 0)
    a = caixa(_id("avA"), (0, 0, 0), (0.55, 0.08, 1.5), AZUL, unico="avA"); filho(v, a); a.location = (0.1, -0.15, 0)
    a.rotation_euler = (0, math.radians(25), 0)
    c = caixa(_id("avC"), (0, 0, 0), (0.35, 0.06, 0.45), AZUL, unico="avA"); filho(v, c); c.location = (-0.9, 0, 0.3)
    return v

def tremer(ob, t0, t1, amp=6, periodo=0.16, eixo=1):
    k = 0; t = t0
    while t < t1:
        r = [0, 0, 0]; r[eixo] = math.radians(amp if k % 2 else -amp)
        key(ob, "rotation_euler", t, tuple(r)); t += periodo / 2; k += 1
    key(ob, "rotation_euler", t, (0, 0, 0))

def onda(nome, x0, x1, y, z, t0, t1, amp=0.12):
    obs = []
    for k in range(int((x1 - x0) / 0.35)):
        o = esfera(_id(nome), (x0 + k * 0.35, y, z), 0.16, AGUA_E, sub=2, unico="onda"); o.scale = (1.2, 1, 0.6); liso(o); obs.append(o)
        pular(o, t0 + 0.07 * k, t1, amp, 0.5)
    return obs

def gota_suor(nome, loc, s=1.0):
    g = esfera(nome, loc, 0.09 * s, CIANO, sub=2, unico="suor"); g.scale = (1, 1, 1.4); liso(g); BRILHO.append(mat(CIANO, "suor"))
    return g

def haltere(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = cilindro(_id("haB"), (0, 0, 0), 0.05, 1.6, PRATA, seg=10, unico="haB"); filho(v, b); b.rotation_euler = (0, math.radians(90), 0)
    for dx in (-0.65, 0.65):
        d = cilindro(_id("haD"), (0, 0, 0), 0.3, 0.14, ESCURO, seg=18, unico="haD"); filho(v, d); d.location = (dx, 0, 0); d.rotation_euler = (0, math.radians(90), 0)
    return v

def globo(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    g = esfera(_id("glG"), (0, 0, 0), 0.4, PRATA, sub=2, unico="glG"); filho(v, g)
    for k in range(6):
        c = caixa(_id("glC"), (0, 0, 0), (0.12, 0.12, 0.12), [ROSA, CIANO, VERDE][k % 3], unico=f"glC{k % 3}"); filho(v, c)
        a = math.radians(60 * k); c.location = (0.42 * math.cos(a), -0.1, 0.42 * math.sin(a))
        BRILHO.append(mat([ROSA, CIANO, VERDE][k % 3], f"glC{k % 3}"))
    return v

def geladeira(nome, loc, s=1.0, cor=BRANCO, velha=False):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("geC"), (0, 0, 0), (1.0, 0.6, 1.8), cor, unico="geC" + str(cor[0])); filho(v, c); c.location = (0, 0, 0.9); liso(c)
    vd = caixa(_id("geV"), (0, 0, 0), (0.8, 0.04, 1.4), (0.75, 0.92, 1.0, 1), unico="geV"); filho(v, vd); vd.location = (0, -0.31, 0.95)
    gs = []
    for i in range(3):
        for j in range(2):
            g = cilindro(_id("geG"), (0, 0, 0), 0.07, 0.3, [VERDE, LARANJA, ROSA][i], seg=8, unico=f"geG{i}"); filho(v, g)
            g.location = (-0.25 + i * 0.25, -0.18, 0.5 + j * 0.6); gs.append(g)
    if velha:
        m = caixa(_id("geM"), (0, 0, 0), (0.3, 0.05, 0.2), (0.55, 0.40, 0.25, 1), unico="geM"); filho(v, m); m.location = (0.3, -0.34, 1.6)
    return v, gs

def ondas_som(nome, loc, n, t0, t1, cor, rmax=1.0):
    """Anéis que crescem em laço (som). n = intensidade."""
    for k in range(n):
        a = anel(_id(nome), loc, 0.2, 0.025, cor, seg=24, unico="som" + str(cor[0])); a.rotation_euler = (math.radians(90), 0, 0)
        BRILHO.append(mat(cor, "som" + str(cor[0])))
        visivel(a, t0, t1); t = t0 + k * 0.6 / n
        while t < t1:
            key(a, "scale", t, (0.5, 0.5, 0.5), "LINEAR"); key(a, "scale", t + 0.6, (rmax * 3, rmax * 3, rmax * 3), "LINEAR")
            t += 0.6 + 1 / 30

def peca_cubo(nome, loc, cor, s=0.35):
    c = caixa(nome, loc, (s, s * 0.5, s), cor, unico="peca" + str(cor[:3])); liso(c); BRILHO.append(c.data.materials[0]); return c

# =====================================================================
# ZONA A (x = 0) — gancho: lupa varre o mundo, 5 peças aparecem (bloco 0) · CTA AREIA / CHUVA / GELADEIRA (bloco 7)
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tde = T(0, "detalhe"); tni = T(0, "ninguém"); tca = T(0, "cada"); ttr = T(0, "truque")
lA = texto3d("lDet", "DETALHES", (X + 1.0, 1.3, 3.45), 0.32, AMARELO, 0.1); visivel(lA, tde - 0.2, t1 + 0.3); pop(lA, tde - 0.2, 1.0)
luA = lupa("lupaA", (X + 0.2, 1.2, 2.3), 0.8); visivel(luA, CAPA, t1 + 0.3); pop(luA, CAPA, 0.8)
key(luA, "location", tni, (X + 0.2, 1.2, 2.3)); key(luA, "location", tca, (X + 1.9, 1.2, 2.2))
for k, c in enumerate(CORES_P):
    pc = peca_cubo(_id("pecaA"), (X + 0.2 + k * 0.45, 1.3, 1.45), c, 0.34); visivel(pc, tca + 0.1 * k, t1 + 0.3); pop(pc, tca + 0.1 * k, 1.0)
iqA = interroga("iqA", (X + 1.9, 1.2, 1.5), 0.3, AMARELO); visivel(iqA, ttr - 0.1, t1 + 0.3); pop(iqA, ttr - 0.1, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tqd = T(7, "detalhe"); tar7 = T(7, "areia"); tch7 = T(7, "chuva"); tge7 = T(7, "geladeira")
for k, (txt, cor, tt) in enumerate((("AREIA", AMARELO, tar7), ("CHUVA", AZUL, tch7), ("GELADEIRA", BRANCO, tge7))):
    pl = caixa(_id("ctaP"), (X + 0.2 + k * 0.95, 1.4, 2.2), (0.85, 0.1, 0.5), [LARANJA, AZUL, VERDE][k]); liso(pl)
    visivel(pl, tt - 0.3); pop(pl, tt - 0.3, 1.0)
    lt = texto3d(_id("ctaT"), txt, (X + 0.2 + k * 0.95, 1.3, 2.2), 0.15 if k < 2 else 0.11, BRANCO, 0.04); visivel(lt, tt - 0.3); pop(lt, tt - 0.3, 1.0)
iq7 = interroga("iq7", (X + 1.15, 1.2, 3.3), 0.3, AMARELO); visivel(iq7, t7 - 0.2); pop(iq7, t7 - 0.2, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
espanto(px, tni - 0.1, 1.1); apontar(px, tca - 0.1, 1.1, "D", 30); pensar(px, ttr - 0.1, 1.1)
acenar(px, t7 + 0.1, 1.0); pensar(px, tqd - 0.1, 1.0); apontar(px, tar7 - 0.2, 0.9, "D", 40); apontar(px, tge7 - 0.2, 0.9, "D", 20)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tca - 0.2, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: areia que afunda (pegadas) e pedestres com mais ou menos areia nos pés (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.30, 0.55, 0.75, 1))
tpc = T(1, "Peça"); tseg = T(1, "Segundo"); taf = T(1, "afunda"); tpi = T(1, "pisa"); tpe = T(1, "pedestres"); tpes = T(1, "pés")
tP1 = texto3d("tPeca1", "PEÇA 1: A AREIA", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
areiaB = caixa("areiaB", (X + 1.1, 1.6, 0.06), (3.6, 1.6, 0.12), AREIA)
marB = caixa("marB", (X + 1.1, 2.6, 0.04), (3.6, 0.5, 0.08), AGUA)
lsB = texto3d("lTrailers", "ANÁLISE DOS TRAILERS", (X + 1.1, 1.2, 3.4), 0.13, BRANCO, 0.04); visivel(lsB, tseg - 0.1, tpe); pop(lsB, tseg - 0.1, 1.0)
teB = tenis("tenisB", (X + 0.1, 1.4, 0.45), 0.6, VERDE); visivel(teB, taf - 0.6, tpe)
for k in range(5):
    tk = taf - 0.4 + k * 0.35; xk = X + 0.1 + k * 0.5
    key(teB, "location", tk, (xk, 1.4 + (0.12 if k % 2 else -0.12), 0.25)); key(teB, "location", tk + 0.17, (xk + 0.25, 1.4, 0.55))
    pg = pegada(_id("pegB"), (xk, 1.4 + (0.12 if k % 2 else -0.12), 0.13)); visivel(pg, tk + 0.05, tpe); pop(pg, tk + 0.05, 1.0)
laf = texto3d("lAfunda", "AFUNDA", (X + 1.1, 1.2, 2.4), 0.24, LARANJA, 0.06); visivel(laf, taf - 0.1, tpe); pop(laf, taf - 0.1, 1.0)
for k, (qt, cor) in enumerate(((1, ROXO), (4, AZUL))):
    b = fa_(_id("pedB"), (X + 0.6 + k * 1.2, 1.5, 0.12), cor, 0.8); visivel(b, tpe - 0.2); pop(b, tpe - 0.2, 0.8)
    for j in range(qt):
        a = esfera(_id("arP"), (X + 0.45 + k * 1.2 + j * 0.1, 1.3, 0.2), 0.08, AREIA_E, sub=1, unico="arP"); visivel(a, tpes - 0.3); pop(a, tpes - 0.3 + 0.05 * j, 1.0)
lmm = texto3d("lMaisMenos", "POUCA  x  MUITA", (X + 1.2, 1.2, 2.4), 0.18, BRANCO, 0.05); visivel(lmm, tpes - 0.3); pop(lmm, tpes - 0.3, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tseg - 0.1, 1.0); apontar(pxB, taf - 0.2, 1.1, "D", 40); espanto(pxB, tpi, 0.9); apontar(pxB, tpes - 0.3, 1.0, "D", 30)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(taf - 0.3, (CX + 0.25, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: clima por bairro (chuva aqui, sol ali), tempestade ao longe, chão molhado e poças (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tbai = T(2, "bairro"); tcho = T(2, "chover"); tsol = T(2, "sol"); ttem = T(2, "tempestade"); tlon = T(2, "longe")
tqu = T(2, "Quando"); tmol = T(2, "molhado"); tpoc = T(2, "poças")
tP2 = texto3d("tPeca2", "PEÇA 2: O CLIMA", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
mesaC = caixa("mesaC", (X + 1.0, 1.7, 0.55), (3.2, 1.6, 1.1), (0.55, 0.40, 0.30, 1)); liso(mesaC)
for o in mapa_mini("mapaC", X + 1.0, 1.7, 1.15): visivel(o, t0 - 0.3, t1 + 0.3)
divC = caixa("divC", (X + 1.0, 1.4, 2.4), (0.04, 0.04, 1.6), BRANCO); visivel(divC, tbai - 0.2, tqu); pop(divC, tbai - 0.2, 1.0)
nC = nuvem("nuvemC", (X + 0.4, 1.6, 2.9), 0.9, NUVEM_E); visivel(nC, tcho - 0.3, tqu + 0.2); pop(nC, tcho - 0.3, 0.9)
chuva("chC", X - 0.1, X + 0.9, 1.6, 2.6, 1.25, tcho, tqu + 0.1, n=8)
sC = sol3d("solC", (X + 1.85, 1.6, 3.05), 0.7); visivel(sC, tsol - 0.2, t1 + 0.3); pop(sC, tsol - 0.2, 0.7)
girar_plano(sC, tsol - 0.2, t1 + 0.3, 0.15)
nL = nuvem("nuvemLonge", (X + 3.2, 2.6, 2.3), 0.5, NUVEM_E); visivel(nL, ttem - 0.2, tqu); pop(nL, ttem - 0.2, 0.5)
mover(nL, ttem - 0.2, tqu, (X + 2.4, 2.3, 2.5), (X + 3.2, 2.6, 2.3))
lol = olho("olhoC", (X + 2.2, 1.2, 1.7), 0.4); visivel(lol, tlon - 0.4, tqu); pop(lol, tlon - 0.4, 0.4)
for k in range(4):
    pc_ = poca(_id("pocaC"), (X + 0.2 + k * 0.5, 1.4 + 0.15 * (k % 2), 1.23), 0.22); visivel(pc_, tmol + 0.15 * k, t1 + 0.3); pop(pc_, tmol + 0.15 * k, 1.0)
lmo = texto3d("lMolhado", "CONTINUA MOLHADO", (X + 1.0, 1.2, 2.05), 0.18, AZUL, 0.05); visivel(lmo, tmol - 0.2, t1 + 0.3); pop(lmo, tmol - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tbai - 0.2, 1.0); apontar(pxC, tcho - 0.1, 1.0, "D", 60); apontar(pxC, tsol - 0.1, 0.9, "D", 30); espanto(pxC, ttem - 0.1, 1.0); apontar(pxC, tpoc - 0.2, 1.0, "D", 20)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tcho - 0.2, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: vento barrado por prédios e ilhas, mar calmo x agitado, barco balança, avião treme (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.20, 0.22, 0.40, 1))
tpc = T(3, "Peça"); tpr = T(3, "Prédios"); tbl = T(3, "bloqueiam"); tcal = T(3, "calmo"); tag = T(3, "agitado"); tbar = T(3, "barco"); tav = T(3, "avião"); ttre = T(3, "treme")
tP3 = texto3d("tPeca3", "PEÇA 3: O VENTO", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
marD = caixa("marD", (X + 1.1, 1.8, 0.05), (3.8, 1.6, 0.1), AGUA)
pr1 = predio("predD1", (X + 1.0, 1.9), 2.2, ROSA); pr2 = predio("predD2", (X + 1.0, 2.4), 1.6, CIANO)
for o in (pr1, pr2): visivel(o, tpr - 0.3, tav - 0.2); pop(o, tpr - 0.3, 1.0)
for k in range(3):
    sv = seta3d(_id("ventoD"), 0.9, BRANCO); sv.rotation_euler = (0, math.radians(90), 0)
    sv.location = (X - 0.6, 1.5, 1.2 + k * 0.5); visivel(sv, t0 + 0.3, tav - 0.2); pop(sv, t0 + 0.3 + 0.1 * k, 0.6)
    mover(sv, tpr, tbl + 0.4, (X + 0.55, 1.5, 1.2 + k * 0.5), (X - 0.6, 1.5, 1.2 + k * 0.5))
xD = xis("xD", (X + 0.3, 1.2, 1.7), 0.6); visivel(xD, tbl, tav - 0.2); pop(xD, tbl, 0.9)
lcal = texto3d("lCalmo", "CALMO", (X + 1.0, 1.05, 0.25), 0.2, BRANCO, 0.04); visivel(lcal, tcal - 0.2, tav - 0.2); pop(lcal, tcal - 0.2, 1.0)
for o in onda("ondaD", X + 1.5, X + 2.5, 1.35, 0.2, tag - 0.2, tav): visivel(o, tag - 0.2, tav - 0.2)
lag = texto3d("lAgitado", "AGITADO", (X + 2.0, 1.05, 1.2), 0.2, VERMELHO, 0.04); visivel(lag, tag - 0.2, tav - 0.2); pop(lag, tag - 0.2, 1.0)
bD = barco("barcoD", (X + 2.0, 1.15, 0.35), 0.7); visivel(bD, tbar - 0.3, tav - 0.2); pop(bD, tbar - 0.3, 0.8); tremer(bD, tbar, tav - 0.2, 12, 0.5, 0)
nD = nuvem("nuvemD", (X + 1.4, 1.8, 3.0), 0.8, NUVEM_E); visivel(nD, tav - 0.3, t1 + 0.3); pop(nD, tav - 0.3, 0.8)
aD = aviao("aviaoD", (X + 1.3, 1.2, 2.3), 0.9); visivel(aD, tav - 0.3, t1 + 0.3); pop(aD, tav - 0.3, 0.9)
mover(aD, tav - 0.3, t1 + 0.3, (X + 1.9, 1.4, 2.4), (X + 0.6, 1.4, 2.3)); tremer(aD, ttre - 0.1, t1 + 0.3, 8, 0.14, 0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
apontar(pxD, tpr - 0.2, 1.0, "D", 40); pensar(pxD, tcal - 0.2, 1.0); apontar(pxD, tbar - 0.2, 1.0, "D", 30); espanto(pxD, ttre - 0.2, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tcal - 0.2, (CX + 0.4, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: medidor de esforço x gotas de suor; balada (globo) e academia (haltere) (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tpc = T(4, "Peça"); tja = T(4, "Jason"); tco = T(4, "conforme"); tes = T(4, "esforço"); tda = T(4, "Dançou"); tac = T(4, "academia"); tma = T(4, "Mais")
tP4 = texto3d("tPeca4", "PEÇA 4: O SUOR", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
mE, bE, _ = barra("barraE", X + 2.3, 1.5, 0.3, 2.6, 0.5, LARANJA)
for o in (mE, bE): visivel(o, tco - 0.3); pop(o, tco - 0.3, 1.0)
encher(bE, tco, tes + 0.4, 0.15, 0.4); encher(bE, tda, tma, 0.4, 1.0)
lesf = texto3d("lEsforco", "ESFORÇO", (X + 2.3, 1.2, 0.1), 0.13, BRANCO, 0.04); visivel(lesf, tco - 0.3); pop(lesf, tco - 0.3, 1.0)
gE = globo("globoE", (X + 0.6, 1.5, 3.0), 0.8); visivel(gE, tda - 0.3, tac - 0.3); pop(gE, tda - 0.3, 0.8); girar_y(gE, tda - 0.3, tac, 0.6)
hE = haltere("haltE", (X + 1.1, 1.4, 1.2), 0.9); visivel(hE, tac - 0.3); pop(hE, tac - 0.3, 0.9)
key(hE, "location", tac, (X + 1.1, 1.4, 1.2)); key(hE, "location", tac + 0.4, (X + 1.1, 1.4, 2.0)); key(hE, "location", tac + 0.8, (X + 1.1, 1.4, 1.2)); key(hE, "location", tac + 1.2, (X + 1.1, 1.4, 2.0))
random.seed(404)
for k in range(9):
    tk = (tes - 0.2 + 0.15 * k) if k < 2 else (tda + 0.2 + 0.25 * k)
    gx = X + 0.4 + random.random() * 1.4; gz = 0.9 + random.random() * 1.7
    g = gota_suor(_id("suorE"), (gx, 1.3, gz), 1.6); visivel(g, tk, t1 + 0.3); pop(g, tk, 1.0)
    mover(g, tk, t1 + 0.3, (gx, 1.3, gz - 0.4), (gx, 1.3, gz))
lms = texto3d("lMaisSuor", "MAIS SUOR!", (X + 1.0, 1.2, 3.25), 0.22, CIANO, 0.06); visivel(lms, tma - 0.2, t1 + 0.3); pop(lms, tma - 0.2, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tco - 0.2, 1.0, "D", 30); comemorar(pxE, tda - 0.1, 1.2); apontar(pxE, tac - 0.2, 0.9, "D", 50); espanto(pxE, tma - 0.1, 0.9)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tda - 0.2, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — peça 5: geladeira da loja malcuidada (barulho, garrafa tremendo) x mercado chique (zumbido) (bloco 5)
#                    · fecho "o mundo reage" (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9; t6, t6f = S[6]
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tpc = T(5, "Peça"); tsg = T(5, "Segundo"); tgel = T(5, "geladeira"); tbu = T(5, "barulho"); tga = T(5, "garrafa"); tme = T(5, "mercado"); tzu = T(5, "zumbido")
tmu = T(6, "mundo"); tre = T(6, "reage"); tol = T(6, "olhando")
tP5 = texto3d("tPeca5", "PEÇA 5: O SOM", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP5, t0 - 0.3, t6 - 0.1); pop(tP5, tpc - 0.15, 1.0)
lrk = texto3d("lRockstar", "SEGUNDO A ROCKSTAR", (X + 1.0, 1.2, 3.45), 0.13, BRANCO, 0.04); visivel(lrk, tsg - 0.1, tgel + 1.0); pop(lrk, tsg - 0.1, 1.0)
g1, gs1 = geladeira("gelF1", (X + 0.4, 1.6, 0.0), 1.2, (0.78, 0.74, 0.62, 1), velha=True); visivel(g1, tgel - 0.3, t6 - 0.1); pop(g1, tgel - 0.3, 1.2)
tremer(g1, tbu - 0.2, tme, 3, 0.12, 1)
for g in gs1: tremer(g, tga - 0.1, tme, 14, 0.1, 1)
ondas_som("somF1", (X + 0.4, 1.2, 2.5), 3, tbu - 0.2, tme, VERMELHO, 0.35)
lb1 = texto3d("lBarulho", "BARULHO", (X + 0.4, 1.0, 2.45), 0.15, VERMELHO, 0.04); visivel(lb1, tbu - 0.2, t6 - 0.1); pop(lb1, tbu - 0.2, 1.0)
g2, gs2 = geladeira("gelF2", (X + 2.0, 1.6, 0.0), 1.2, BRANCO); visivel(g2, tme - 0.3, t6 - 0.1); pop(g2, tme - 0.3, 1.2)
ondas_som("somF2", (X + 2.0, 1.2, 2.5), 1, tzu - 0.2, t6 - 0.1, AZUL, 0.18)
lb2 = texto3d("lZumbido", "zzz...", (X + 2.0, 1.0, 2.45), 0.15, AZUL, 0.04); visivel(lb2, tzu - 0.2, t6 - 0.1); pop(lb2, tzu - 0.2, 1.0)
# bloco 6: o mundo reage — as 5 peças voltam e se encaixam num cubo
for k, c in enumerate(CORES_P):
    pc = peca_cubo(_id("pecaF"), (X + 0.3 + k * 0.42, 1.3, 1.6), c, 0.36); visivel(pc, t6 - 0.05 + 0.1 * k, t6f + 0.3); pop(pc, t6 - 0.05 + 0.1 * k, 1.0)
lmr = texto3d("lMundo", "O MUNDO REAGE", (X + 1.15, 1.2, 2.6), 0.22, AMARELO, 0.06); visivel(lmr, tre - 0.2, t6f + 0.3); pop(lmr, tre - 0.2, 1.0)
olF = olho("olhoF", (X + 1.15, 1.3, 3.3), 0.45); visivel(olF, tol - 0.4, t6f + 0.3); pop(olF, tol - 0.4, 0.45)
xF = xis("xF", (X + 1.15, 1.15, 3.3), 0.5); visivel(xF, tol - 0.2, t6f + 0.3); pop(xF, tol - 0.2, 0.8)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t6f + 0.3)
pensar(pxF, tsg - 0.1, 1.0); espanto(pxF, tbu - 0.2, 1.0); apontar(pxF, tme - 0.2, 1.0, "D", 30); comemorar(pxF, tre - 0.2, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tbu - 0.3, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t6 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35); plano(t6f - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t6f + 0.3)])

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


"""Série 2 — 'O GTA 6 te pune por ser violento?' (perfil criminoso; games A, estilo C cartoon, mascote Pixel,
visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, personagem ou arte da Rockstar; SEM armas, tiro ou sangue):
gancho 'PUNIDO?' + medidor · ficha do perfil com 2 bonecos genéricos e lupa ('ESTILO', não bom/mau) ·
régua de 4 cores com marcador que desce no 'caos' · último nível: placa que racha + grade 'SEM VOLTA' ·
final: troféu/estrela 'MELHOR FINAL' que fica trancado · reclamação: balões '!' de jogadores ·
resposta da Rockstar ao VGC: 'TUDO COMO ANTES' + 'OUTRAS OPÇÕES' · CTA INCOMODA x CURTI.
Base: cena_gta6_seis_estrelas.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_perfil_criminoso.py -- <pasta> [preview t1,t2 | range a,b]"""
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


# ---------------------------------------------------------------- modelos novos desta cena (genéricos, sem armas)
def balao(nome, loc, s=1.0, cor=BRANCO, txt="!", cor_txt=VERMELHO):
    """Balão de fala genérico com '!'."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("baB"), (0, 0, 0), (0.9, 0.12, 0.6), cor, unico="baB" + str(cor[0])); filho(v, b); liso(b)
    p = caixa(_id("baP"), (0, 0, 0), (0.2, 0.12, 0.2), cor, unico="baB" + str(cor[0])); filho(v, p); p.location = (-0.25, 0, -0.35); p.rotation_euler = (0, math.radians(45), 0)
    t = texto3d(_id("baT"), txt, (0, 0, 0), 0.45, cor_txt, 0.05); filho(v, t); t.location = (0, -0.1, 0)
    return v

def cadeado(nome, loc, s=1.0, cor=CINZA_E):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cdC"), (0, 0, 0), (0.7, 0.25, 0.55), OURO, unico="cdC"); filho(v, c); liso(c)
    a = anel(_id("cdA"), (0, 0, 0), 0.24, 0.06, cor, seg=24, unico="cdA"); filho(v, a); a.location = (0, 0, 0.3); a.rotation_euler = (math.radians(90), 0, 0)
    f_ = cilindro(_id("cdF"), (0, 0, 0), 0.07, 0.1, ESCURO, seg=12, unico="cdF"); filho(v, f_); f_.location = (0, -0.14, -0.02); f_.rotation_euler = (math.radians(90), 0, 0)
    return v

def trofeu(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("trB"), (0, 0, 0), (0.6, 0.4, 0.2), ESCURO, unico="trB"); filho(v, b); liso(b)
    h = cilindro(_id("trH"), (0, 0, 0), 0.08, 0.35, OURO, seg=10, unico="trO"); filho(v, h); h.location = (0, 0, 0.27)
    c = cilindro(_id("trC"), (0, 0, 0), 0.22, 0.45, OURO, seg=20, r2=0.36, unico="trO"); filho(v, c); c.location = (0, 0, 0.66); liso(c)
    for sx in (-1, 1):
        a = anel(_id("trA"), (0, 0, 0), 0.14, 0.035, OURO, seg=16, unico="trO"); filho(v, a); a.location = (sx * 0.38, 0, 0.7); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(OURO, "trO"))
    return v

def microfone(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    pe = cilindro(_id("miP"), (0, 0, 0), 0.04, 1.2, CINZA_B, seg=8, unico="miP"); filho(v, pe); pe.location = (0, 0, 0.6)
    ba = cilindro(_id("miB"), (0, 0, 0), 0.3, 0.05, ESCURO, seg=16, unico="miB"); filho(v, ba)
    ca = esfera(_id("miC"), (0, 0, 0), 0.16, CINZA_E, sub=2, unico="miC"); filho(v, ca); ca.location = (0, 0, 1.3); ca.scale = (1, 1, 1.35); liso(ca)
    return v

def ficha(nome, loc, s=1.0):
    """Prancheta/ficha genérica com linhas."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    p = caixa(_id("fiP"), (0, 0, 0), (1.3, 0.08, 1.6), (0.72, 0.52, 0.32, 1), unico="fiP"); filho(v, p); liso(p)
    f_ = caixa(_id("fiF"), (0, 0, 0), (1.1, 0.04, 1.35), BRANCO, unico="fiF"); filho(v, f_); f_.location = (0, -0.05, -0.05)
    for k in range(4):
        l = caixa(_id("fiL"), (0, 0, 0), (0.75 - 0.1 * (k % 2), 0.02, 0.06), CINZA_B, unico="fiL"); filho(v, l); l.location = (0.1, -0.08, 0.35 - k * 0.24)
    cl = caixa(_id("fiC"), (0, 0, 0), (0.5, 0.1, 0.15), CINZA_E, unico="fiC"); filho(v, cl); cl.location = (0, -0.05, 0.8)
    return v

REGUA = [VERDE, AMARELO, LARANJA, VERMELHO]
def regua(nome, x, y, z0, h=2.4, w=0.55):
    """Régua vertical de 4 faixas (verde no alto -> vermelho embaixo). Devolve (objs, z do centro de cada faixa)."""
    obs = [caixa(nome + "Mold", (x, y + 0.08, z0 + h / 2), (w + 0.2, 0.15, h + 0.2), ESCURO)]
    hz = h / 4; zs = []
    for k, c in enumerate(REGUA):
        zc = z0 + h - hz * (k + 0.5); zs.append(zc)
        o = caixa(_id(nome + "f"), (x, y - 0.02, zc), (w, 0.12, hz - 0.04), c, unico="regua" + str(k)); obs.append(o)
        BRILHO.append(mat(c, "regua" + str(k)))
    return obs, zs

def marcador(nome, loc, cor=BRANCO):
    """Seta lateral (aponta para a esquerda, para a régua)."""
    v = vazio(nome, loc)
    c = cilindro(_id("mkC"), (0, 0, 0), 0.22, 0.12, cor, seg=3, unico="mk"); filho(v, c); c.rotation_euler = (math.radians(90), 0, 0); liso(c)
    h = caixa(_id("mkH"), (0, 0, 0), (0.45, 0.1, 0.12), cor, unico="mk"); filho(v, h); h.location = (0.35, 0, 0)
    BRILHO.append(mat(cor, "mk"))
    return v

# =====================================================================
# ZONA A (x = 0) — gancho: 'PUNIDO?' + medidor que desce; CTA: INCOMODA x CURTI (bloco 7)
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tpu = T(0, "pune"); tvi = T(0, "violento"); tmg = T(0, "Muita"); tsim = T(0, "sim"); tsis = T(0, "sistema"); tfun = T(0, "funciona")
lpu = texto3d("lPunido", "PUNIDO?", (X + 1.1, 1.3, 3.45), 0.38, VERMELHO, 0.1); visivel(lpu, tpu - 0.1, t1 + 0.3); pop(lpu, tpu - 0.1, 1.0)
rgA, zsA = regua("rgA", X + 1.55, 1.6, 0.55, 2.3)
for o in rgA: visivel(o, 0.0, t1 + 0.3)
mkA = marcador("mkA", (X + 2.05, 1.4, zsA[0])); visivel(mkA, 0.0, t1 + 0.3)
key(mkA, "location", tvi - 0.1, (X + 2.05, 1.4, zsA[0])); key(mkA, "location", tvi + 0.6, (X + 2.05, 1.4, zsA[3]))
for k in range(3):
    b_ = balao(_id("baA"), (X + 0.35 + k * 0.05, 1.3, 1.4 + k * 0.62), 0.55); visivel(b_, tmg - 0.1 + 0.15 * k, tsis - 0.2); pop(b_, tmg - 0.1 + 0.15 * k, 0.55)
iqA = interroga("iqA", (X + 0.4, 1.2, 1.7), 0.4, AMARELO); visivel(iqA, tsis - 0.1, t1 + 0.3); pop(iqA, tsis - 0.1, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tinc = T(7, "incomoda"); tcu = T(7, "curtiu"); tcm1 = T(7, "Comenta"); tinc2 = T(7, "incomoda", 1); tcu2 = T(7, "curti")
pInc = caixa("placaInc", (X + 0.25, 1.4, 2.2), (1.05, 0.12, 0.75), VERMELHO); liso(pInc); visivel(pInc, tinc - 0.2); pop(pInc, tinc - 0.2, 1.0); BRILHO.append(pInc.data.materials[0])
xC = xis("xCTA", (X + 0.25, 1.25, 2.2), 0.55, BRANCO); visivel(xC, tinc - 0.1); pop(xC, tinc - 0.1, 0.9)
lInc = texto3d("lInc", "INCOMODA", (X + 0.25, 1.2, 3.25), 0.26, VERMELHO, 0.08); visivel(lInc, tinc2 - 0.4); pop(lInc, tinc2 - 0.4, 1.0)
pCu = caixa("placaCu", (X + 1.95, 1.4, 2.2), (1.05, 0.12, 0.75), VERDE); liso(pCu); visivel(pCu, tcu - 0.2); pop(pCu, tcu - 0.2, 1.0); BRILHO.append(pCu.data.materials[0])
cC = check("chkCTA", (X + 1.95, 1.25, 2.15), 0.75, BRANCO); visivel(cC, tcu - 0.1); pop(cC, tcu - 0.1, 0.75)
lCu = texto3d("lCurti", "CURTI", (X + 1.95, 1.2, 3.25), 0.3, VERDE, 0.08); visivel(lCu, tcu2 - 0.4); pop(lCu, tcu2 - 0.4, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
espanto(px, tpu - 0.1, 1.1); apontar(px, tvi, 1.0, "D", 40); pensar(px, tsis - 0.1, 1.3)
acenar(px, t7 + 0.1, 1.0); apontar(px, tinc - 0.2, 1.0, "D", 50); apontar(px, tcu - 0.2, 1.0, "D", 30)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tvi, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: ficha do perfil, 2 bonecos genéricos, lupa; 'ESTILO' (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.30, 0.45, 0.60, 1))
tpc = T(1, "Peça"); tpf = T(1, "perfil"); tob = T(1, "observa"); tja = T(1, "Jason"); tlu = T(1, "Lucia"); tna = T(1, "Não"); tes = T(1, "estilo")
tP1 = texto3d("tPeca1", "PEÇA 1: O PERFIL", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
fiB = ficha("fichaB", (X + 1.7, 1.5, 2.2), 1.0); visivel(fiB, tpf - 0.2); pop(fiB, tpf - 0.2, 1.0)
luB = lupa("lupaB", (X + 1.2, 1.2, 2.5), 0.6); visivel(luB, tob - 0.2, tna); pop(luB, tob - 0.2, 0.6)
key(luB, "location", tob + 0.2, (X + 1.2, 1.2, 2.5)); key(luB, "location", tja, (X + 0.6, 1.2, 1.3)); key(luB, "location", tlu + 0.4, (X + 1.15, 1.2, 1.3))
b1 = fa_("bonecoB1", (X + 0.55, 1.35, 0.0), AZUL, 0.8); visivel(b1, tja - 0.2); pop(b1, tja - 0.2, 0.8)
b2 = fa_("bonecoB2", (X + 1.1, 1.35, 0.0), ROSA, 0.8); visivel(b2, tlu - 0.2); pop(b2, tlu - 0.2, 0.8)
lbm = texto3d("lBomMau", "BOM / MAU", (X + 1.7, 1.3, 1.0), 0.18, BRANCO, 0.05); visivel(lbm, tna - 0.1, tes - 0.1); pop(lbm, tna - 0.1, 1.0)
xbm = xis("xBomMau", (X + 1.7, 1.15, 1.0), 0.5); visivel(xbm, tna + 0.3, tes - 0.1); pop(xbm, tna + 0.3, 0.9)
les = texto3d("lEstilo", "ESTILO", (X + 1.7, 1.3, 1.0), 0.24, VERDE, 0.06); visivel(les, tes - 0.1); pop(les, tes - 0.1, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, tpf - 0.2, 1.0, "D", 60); pensar(pxB, tob, 1.0); apontar(pxB, tja - 0.1, 1.2, "D", 20); comemorar(pxB, tes - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tja - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: régua de 4 cores; limpo = PROFISSIONAL; caos = marcador desce (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); trg = T(2, "régua"); tli = T(2, "limpo"); tpr = T(2, "Profissional"); tex = T(2, "Exagerou"); tca = T(2, "caos"); tde = T(2, "descendo")
tP2 = texto3d("tPeca2", "PEÇA 2: A RÉGUA", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
rgC, zsC = regua("rgC", X + 0.7, 1.6, 0.5, 2.6, 0.6)
for o in rgC: visivel(o, trg - 0.3); pop(o, trg - 0.3, 1.0)
mkC = marcador("mkC", (X + 1.25, 1.4, zsC[0])); visivel(mkC, tli - 0.2); pop(mkC, tli - 0.2, 1.0)
lpr = texto3d("lProf", "PROFISSIONAL", (X + 2.25, 1.3, zsC[0] + 0.05), 0.16, VERDE, 0.05); visivel(lpr, tpr - 0.2); pop(lpr, tpr - 0.2, 1.0)
chC = check("chkC", (X + 2.05, 1.3, zsC[0] - 0.45), 0.5); visivel(chC, tli); pop(chC, tli, 0.5)
for k in range(1, 4):
    key(mkC, "location", tca + 0.5 * (k - 1), (X + 1.25, 1.4, zsC[k - 1])); key(mkC, "location", tca + 0.5 * k, (X + 1.25, 1.4, zsC[k]))
for k in range(3):
    b_ = balao(_id("caosC"), (X + 2.0 + 0.3 * (k - 1), 1.3, 0.7 + 0.35 * k), 0.42, AMARELO, "!", VERMELHO); visivel(b_, tex + 0.15 * k); pop(b_, tex + 0.15 * k, 0.42)
lde = texto3d("lDesce", "DESCE", (X + 0.7, 1.2, 0.25), 0.2, VERMELHO, 0.06); visivel(lde, tde - 0.2); pop(lde, tde - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
apontar(pxC, trg - 0.2, 1.0, "D", 50); comemorar(pxC, tpr - 0.2, 1.0); espanto(pxC, tex - 0.1, 1.1); apontar(pxC, tde - 0.2, 1.0, "D", 10)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tex - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: o último nível — placa que racha; grade 'SEM VOLTA' (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.20, 0.22, 0.40, 1))
tpc = T(3, "Peça"); tfu = T(3, "fundo"); tul = T(3, "último"); tpe = T(3, "permanente"); tch = T(3, "Chegou"); tvo = T(3, "volta")
tP3 = texto3d("tPeca3", "PEÇA 3: O FUNDO", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
rgD, zsD = regua("rgD", X + 0.35, 1.6, 0.5, 2.6, 0.5)
for o in rgD: visivel(o, t0 - 0.3)
mkD = marcador("mkD", (X + 0.85, 1.4, zsD[2])); visivel(mkD, t0 - 0.3)
key(mkD, "location", tfu - 0.1, (X + 0.85, 1.4, zsD[2])); key(mkD, "location", tfu + 0.5, (X + 0.85, 1.4, 0.35))
# placa vermelha inteira que racha em duas metades no 'permanente'
plD = caixa("placaD", (X + 1.75, 1.45, 2.4), (1.2, 0.12, 1.2), VERMELHO); liso(plD); BRILHO.append(plD.data.materials[0])
visivel(plD, tul - 0.2, tpe); pop(plD, tul - 0.2, 1.0)
for sx in (-1, 1):
    m_ = caixa(_id("metD"), (X + 1.75 + sx * 0.3, 1.45, 2.4), (0.58, 0.12, 1.2), VERMELHO, unico="placaDm"); liso(m_)
    visivel(m_, tpe); key(m_, "location", tpe, (X + 1.75 + sx * 0.3, 1.45, 2.4)); key(m_, "location", tpe + 0.5, (X + 1.75 + sx * 0.6, 1.45, 2.2))
    key(m_, "rotation_euler", tpe, (0, 0, 0)); key(m_, "rotation_euler", tpe + 0.5, (0, math.radians(sx * 18), 0))
BRILHO.append(mat(VERMELHO, "placaDm"))
lul = texto3d("lUltimo", "ÚLTIMO NÍVEL", (X + 1.75, 1.3, 3.3), 0.18, BRANCO, 0.05); visivel(lul, tul - 0.2); pop(lul, tul - 0.2, 1.0)
grD = grade("gradeD", (X + 1.75, 1.3, 1.0), 1.0); visivel(grD, tch - 0.2); pop(grD, tch - 0.2, 1.0)
lsv = texto3d("lSemVolta", "SEM VOLTA", (X + 1.75, 1.2, 0.25), 0.22, VERMELHO, 0.06); visivel(lsv, tvo - 0.3); pop(lsv, tvo - 0.3, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
espanto(pxD, tfu - 0.1, 1.0); apontar(pxD, tul - 0.2, 1.0, "D", 50); espanto(pxD, tpe, 1.0); pensar(pxD, tvo - 0.3, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tpe - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: o final — troféu 'MELHOR FINAL' que fica trancado para quem espalha caos (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tpc = T(4, "Peça"); tfi = T(4, "final"); tim = T(4, "imprensa"); tca = T(4, "caos"); tch = T(4, "chega"); tme = T(4, "melhor"); thi = T(4, "história")
tP4 = texto3d("tPeca4", "PEÇA 4: O FINAL", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
pedE = caixa("pedestalE", (X + 1.6, 1.6, 0.6), (1.1, 0.9, 1.2), (0.55, 0.40, 0.30, 1)); liso(pedE)
trE = trofeu("trofeuE", (X + 1.6, 1.5, 1.2), 1.1); visivel(trE, tfi - 0.2); pop(trE, tfi - 0.2, 1.1)
eE = estrela("estE", (X + 1.6, 1.4, 2.75), 0.45, OURO); visivel(eE, tfi); pop(eE, tfi, 1.0)
lim = texto3d("lImprensa", "SEGUNDO A IMPRENSA", (X + 1.6, 1.2, 3.35), 0.14, BRANCO, 0.04); visivel(lim, tim - 0.2); pop(lim, tim - 0.2, 1.0)
for k in range(3):
    b_ = balao(_id("caosE"), (X + 0.25, 1.3, 0.8 + 0.6 * k), 0.45, AMARELO, "!", VERMELHO); visivel(b_, tca - 0.1 + 0.12 * k, thi + 0.3); pop(b_, tca - 0.1 + 0.12 * k, 0.45)
cdE = cadeado("cadeadoE", (X + 1.6, 1.15, 1.85), 0.9); visivel(cdE, tch - 0.1); pop(cdE, tch - 0.1, 0.9)
lmf = texto3d("lMelhor", "MELHOR FINAL?", (X + 1.6, 1.2, 0.2), 0.17, OURO, 0.05); visivel(lmf, tme - 0.2); pop(lmf, tme - 0.2, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tfi - 0.2, 1.0, "D", 50); pensar(pxE, tim, 1.0); espanto(pxE, tch - 0.1, 1.1); apontar(pxE, tme, 1.0, "D", 30)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tca - 0.2, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — reclamação: balões '!' de jogadores (bloco 5) · resposta da Rockstar ao VGC (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9; t6, t6f = S[6]
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tre = T(5, "reclamação"); tjo = T(5, "jogadores"); tpu5 = T(5, "punida"); tan = T(5, "antigos"); tcon = T(5, "consequência")
tro = T(6, "Rockstar"); tne = T(6, "Nelson"); tvg = T(6, "VGC"); trj = T(6, "rejeição"); tfa = T(6, "fazer"); tan6 = T(6, "antes"); top = T(6, "opções")
lre = texto3d("lRecl", "A RECLAMAÇÃO", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(lre, t0 - 0.3, t6 - 0.1); pop(lre, tre - 0.15, 1.0)
BON = []
for k, c in enumerate((AZUL, VERDE, ROXO)):
    b_ = fa_(_id("jogF"), (X + 0.55 + 0.75 * k, 1.5, 0.0), c, 0.75); visivel(b_, tjo - 0.2 + 0.1 * k, t6 - 0.1); pop(b_, tjo - 0.2 + 0.1 * k, 0.75)
    pular(b_, tpu5, tcon + 0.4, 0.18, 0.3)
    bl = balao(_id("blF"), (X + 0.75 + 0.75 * k, 1.3, 1.75 + 0.2 * (k % 2)), 0.5, BRANCO, "!", VERMELHO); visivel(bl, tpu5 - 0.1 + 0.12 * k, t6 - 0.1); pop(bl, tpu5 - 0.1 + 0.12 * k, 0.5)
lpn = texto3d("lPunido", "PUNIDO?!", (X + 1.3, 1.2, 2.85), 0.24, VERMELHO, 0.06); visivel(lpn, tpu5 - 0.1, tan); pop(lpn, tpu5 - 0.1, 1.0)
lga = texto3d("lAntigos", "COMO NOS GTAs ANTIGOS", (X + 1.3, 1.2, 2.85), 0.16, BRANCO, 0.05); visivel(lga, tan - 0.3, t6 - 0.1); pop(lga, tan - 0.3, 1.0)
# bloco 6
lrk = texto3d("lRock", "ROCKSTAR AO VGC", (X + 1.0, 1.3, ZT), 0.22, AMARELO, 0.08); visivel(lrk, t6 - 0.1); pop(lrk, tro - 0.15, 1.0)
miF = microfone("micF", (X + 0.45, 1.4, 0.0), 1.1); visivel(miF, tne - 0.3); pop(miF, tne - 0.3, 1.1)
lrj = texto3d("lRejeicao", "JÁ ESPERAVA REJEIÇÃO", (X + 1.4, 1.2, 3.2), 0.19, BRANCO, 0.05); visivel(lrj, trj - 0.3); pop(lrj, trj - 0.3, 1.0)
pA = caixa("placaAntes", (X + 1.55, 1.45, 2.35), (1.6, 0.12, 0.55), AZUL); liso(pA); visivel(pA, tfa - 0.2); pop(pA, tfa - 0.2, 1.0)
lA = texto3d("lAntes", "TUDO COMO ANTES", (X + 1.55, 1.35, 2.35), 0.15, BRANCO, 0.04); visivel(lA, tfa - 0.2); pop(lA, tfa - 0.2, 1.0)
pO = caixa("placaOpc", (X + 1.55, 1.45, 1.6), (1.6, 0.12, 0.55), VERDE); liso(pO); visivel(pO, top - 0.5); pop(pO, top - 0.5, 1.0)
lO = texto3d("lOpcoes", "+ OUTRAS OPÇÕES", (X + 1.55, 1.35, 1.6), 0.15, BRANCO, 0.04); visivel(lO, top - 0.5); pop(lO, top - 0.5, 1.0)
BRILHO.append(pA.data.materials[0]); BRILHO.append(pO.data.materials[0])
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t6f + 0.3)
pensar(pxF, tre - 0.1, 1.0); espanto(pxF, tpu5 - 0.1, 1.1); apontar(pxF, tan - 0.2, 1.0, "D", 40)
apontar(pxF, tne - 0.3, 1.0, "D", 20); pensar(pxF, trj - 0.2, 1.1); apontar(pxF, tfa - 0.2, 1.0, "D", 50); comemorar(pxF, top - 0.4, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tpu5 - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t6 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t6f - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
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



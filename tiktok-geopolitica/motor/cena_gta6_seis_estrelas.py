"""Série 2 — 'Como funcionam as 6 estrelas de procurado no GTA 6?' (30/11, games B; estilo C cartoon, mascote Pixel,
visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, brasão, uniforme ou personagem da Rockstar; sem armas): painel de 6 estrelas ·
olho (testemunha) + celular, sino (alarme), câmera de poste; sem ninguém olhando = estrela apagada · 3 placas vermelhas
ROSTO / ROUPA / CARRO; troca de roupa e carro repintado apagam a pista · 4 estrelas grandes: vazada, branca, piscando,
vermelha · subida: 1 estrela = 1 viatura; estrelas altas = 3 viaturas + helicóptero com holofote; tapete de pregos ·
6ª estrela: mapa em miniatura que fica todo vermelho · radar vazio (policiais fora do radar), zona vermelha que volta,
retrato montado peça por peça · CTA FUGI x PRESO. Viaturas = carrinhos genéricos com giroflex, sem texto.
Base: cena_gta6_billboard.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_seis_estrelas.py -- <pasta> [preview t1,t2 | range a,b]"""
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

# =====================================================================
# ZONA A (x = 0) — gancho: painel com 6 estrelas apagadas; "CRIME?" não acende nada; as 6 acendem; '?'. CTA: FUGI x PRESO
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tcr = T(0, "crime"); tba = T(0, "basta"); tsei = T(0, "seis", 1); tes = T(0, "estrelas"); tpr = T(0, "procurado"); tco = T(0, "Como")
pnA, posA = painel_estrelas("pnA", X + 1.0, 2.55, s=0.27)
for o in pnA: visivel(o, 0.0, t1 + 0.3)
lcr = texto3d("lCrime", "SÓ CRIME?", (X + 1.0, 1.3, 3.45), 0.3, BRANCO, 0.08); visivel(lcr, tcr - 0.1, tsei - 0.1); pop(lcr, tcr - 0.1, 1.0)
xA = xis("xA", (X + 1.0, 1.2, 1.55), 0.7); visivel(xA, tba - 0.1, tsei - 0.1); pop(xA, tba - 0.1, 0.9)
for k, p_ in enumerate(posA):
    acender(p_, tsei + 0.08 * k, 0.27, OURO, t1 + 0.3)
l6 = texto3d("l6", "6 ESTRELAS", (X + 1.0, 1.3, 3.45), 0.32, AMARELO, 0.1); visivel(l6, tsei - 0.1, t1 + 0.3); pop(l6, tsei - 0.1, 1.0)
vA = carrinho("viatA", (X + 1.6, 1.4, 0.0), BRANCO, 0.55, giroflex=True); visivel(vA, tpr - 0.2, t1 + 0.3); pop(vA, tpr - 0.2, 0.55)
mover(vA, tpr - 0.2, tco, (X + 1.2, 1.4, 0.0), (X + 2.6, 1.4, 0.0))
iqA = interroga("iqA", (X + 0.25, 1.2, 1.5), 0.35, AMARELO); visivel(iqA, tco - 0.1, t1 + 0.3); pop(iqA, tco - 0.1, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tfo = T(7, "Foge"); ten = T(7, "entrega"); tfu = T(7, "fugi"); tps = T(7, "preso")
teC = tenis("tenisCTA", (X + 0.35, 1.3, 1.6), 0.9); visivel(teC, tfo - 0.2); pop(teC, tfo - 0.2, 0.9)
mover(teC, tfu - 0.2, tfu + 0.6, (X + 0.35, 1.3, 1.6), (X + 0.35, 1.3, 1.6))
sC = seta3d("setaCTA", 0.7, VERDE); sC.location = (X + 0.35, 1.2, 2.2); visivel(sC, tfu - 0.3); pop(sC, tfu - 0.3, 0.5)
lfC = texto3d("lFugi", "FUGI", (X + 0.35, 1.2, 3.55), 0.36, VERDE, 0.1); visivel(lfC, tfu - 0.3); pop(lfC, tfu - 0.3, 1.0)
grC = grade("gradeCTA", (X + 1.95, 1.3, 2.0), 1.0); visivel(grC, ten - 0.2); pop(grC, ten - 0.2, 1.0)
lpC = texto3d("lPreso", "PRESO", (X + 1.95, 1.2, 3.55), 0.36, LARANJA, 0.1); visivel(lpC, tps - 0.4); pop(lpC, tps - 0.4, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
pensar(px, tcr - 0.1, 1.2); espanto(px, tsei - 0.1, 1.2); apontar(px, tpr - 0.2, 1.1, "D", 30); pensar(px, tco - 0.1, 1.1)
acenar(px, t7 + 0.1, 1.0); apontar(px, tfu - 0.2, 1.0, "D", 50); apontar(px, tps - 0.4, 1.0, "D", 30)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tsei - 0.2, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: olho (testemunha) + celular, sino (alarme), câmera; sem ninguém olhando = estrela apagada (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.30, 0.45, 0.60, 1))
tpc = T(1, "Peça"); tve = T(1, "ver"); tch = T(1, "chega"); tte = T(1, "testemunha"); tal = T(1, "alarme"); tca = T(1, "câmera"); tsm = T(1, "Sem"); tet = T(1, "estrela")
tP1 = texto3d("tPeca1", "PEÇA 1: ALGUÉM VIU?", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
olB = olho("olhoB", (X + 0.25, 1.4, 2.75), 0.8); visivel(olB, tte - 0.2, tsm); pop(olB, tte - 0.2, 0.8)
ceB = celular("celB", (X + 0.25, 1.3, 1.55), 0.9); visivel(ceB, tte, tsm); pop(ceB, tte, 0.9); pular(ceB, tte + 0.3, tal, 0.06, 0.2)
siB = sino("sinoB", (X + 1.15, 1.4, 2.0), 0.9); visivel(siB, tal - 0.2, tsm); pop(siB, tal - 0.2, 0.9)
for k in range(6):
    key(siB, "rotation_euler", tal + 0.12 * k, (0, math.radians(12 if k % 2 else -12), 0))
key(siB, "rotation_euler", tal + 0.8, (0, 0, 0))
cpB = camera_poste("camB", (X + 2.2, 1.5, 0.0), 0.9); visivel(cpB, tca - 0.25, tsm); pop(cpB, tca - 0.25, 0.9)
for o in (olB, siB, cpB): sumir(o, tsm - 0.05, 0.3)
eB = estrela("estB", (X + 1.15, 1.4, 2.2), 0.7, CINZA_E, emite=False); visivel(eB, tsm); pop(eB, tsm, 1.0)
xB = xis("xB", (X + 1.15, 1.2, 2.2), 0.9); visivel(xB, tet - 0.2); pop(xB, tet - 0.2, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tve - 0.2, 1.0); apontar(pxB, tte - 0.1, 1.0, "D", 50); apontar(pxB, tal - 0.1, 1.0, "D", 30); apontar(pxB, tca - 0.1, 1.0, "D", 60); espanto(pxB, tet - 0.2, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tal - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: 3 placas vermelhas ROSTO / ROUPA / CARRO; troca de roupa e carro repintado apagam (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tic = T(2, "ícones"); tro = T(2, "rosto"); tru = T(2, "roupa"); tcar = T(2, "carro"); ttq = T(2, "Troque"); tpi = T(2, "pinte"); tsu = T(2, "sumir")
tP2 = texto3d("tPeca2", "PEÇA 2: O QUE SABEM", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
pnC, posC = painel_estrelas("pnC", X + 1.0, 3.35, s=0.18)
for o in pnC: visivel(o, t0 - 0.3)
for k in range(2): acender(posC[k], tic - 0.3, 0.18, OURO)
PLC = []
for k, (tx, tt) in enumerate((("ROSTO", tro), ("ROUPA", tru), ("CARRO", tcar))):
    v_, p_ = placa_icone(_id("plC"), (X + 0.5 + k * 0.82, 1.5, 2.55), tx, 1.0)
    if k == 0: simbolo_rosto(v_)
    elif k == 1: simbolo_roupa(v_)
    else:
        mc = carrinho(_id("mcC"), (0, 0, 0), AMARELO, 0.18); filho(v_, mc); mc.location = (0, -0.1, -0.17)
    visivel(v_, tt - 0.2); pop(v_, tt - 0.2, 1.0); PLC.append(v_)
# troca de roupa: o boneco troca a camisa (amarela -> roxa); o carro repintado (amarelo -> azul)
bnA = fa_("bonecoC1", (X + 1.05, 1.35, 0.95), AMARELO, 0.75); visivel(bnA, tru - 0.2, ttq + 0.4); pop(bnA, tru - 0.2, 0.75)
bnB = fa_("bonecoC2", (X + 1.05, 1.35, 0.95), ROXO, 0.75); visivel(bnB, ttq + 0.4); pop(bnB, ttq + 0.4, 0.75)
caA = carrinho("carroC1", (X + 2.05, 1.45, 0.95), AMARELO, 0.42); visivel(caA, tcar - 0.2, tpi + 0.4); pop(caA, tcar - 0.2, 0.42)
caB = carrinho("carroC2", (X + 2.05, 1.45, 0.95), AZUL, 0.42); visivel(caB, tpi + 0.4); pop(caB, tpi + 0.4, 0.42)
sumir(PLC[1], ttq + 0.5, 0.3); sumir(PLC[2], tpi + 0.5, 0.3)
lsu = texto3d("lSumiu", "PISTA SOME", (X + 1.55, 1.1, 0.4), 0.22, VERDE, 0.06); visivel(lsu, tsu - 0.3); pop(lsu, tsu - 0.3, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, tpc, 1.0); apontar(pxC, tro - 0.2, 1.0, "D", 60); apontar(pxC, tcar - 0.2, 1.0, "D", 40); comemorar(pxC, tsu - 0.3, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tro - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: 4 estrelas grandes — vazada, branca, piscando, vermelha (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.20, 0.22, 0.40, 1))
tpc = T(3, "Peça"); tvz = T(3, "Vazada"); tbr = T(3, "Branca"); tpis = T(3, "Piscando"); tvm = T(3, "Vermelha"); tar = T(3, "área")
tP3 = texto3d("tPeca3", "PEÇA 3: A COR", (X + 1.0, 1.3, ZT), 0.27, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
XS = [X + 0.1, X + 0.8, X + 1.5, X + 2.2]; ZS = 2.45
e1 = estrela_vazada("estVaz", (XS[0], 1.4, ZS), 0.38); visivel(e1, tvz - 0.2); pop(e1, tvz - 0.2, 1.0)
iq1 = interroga("iqD", (XS[0], 1.3, 1.5), 0.25, BRANCO); visivel(iq1, tvz); pop(iq1, tvz, 1.0)
e2 = estrela("estBra", (XS[1], 1.4, ZS), 0.38, BRANCO); visivel(e2, tbr - 0.2); pop(e2, tbr - 0.2, 1.0)
o2 = olho("olhoD", (XS[1], 1.3, 1.55), 0.45); visivel(o2, tbr); pop(o2, tbr, 0.45)
e3 = estrela("estPis", (XS[2], 1.4, ZS), 0.38, BRANCO); piscar(e3, tpis - 0.2, t1 + 0.3, 0.45)
e4 = estrela("estVer", (XS[3], 1.4, ZS), 0.38, VERMELHO); visivel(e4, tvm - 0.2); pop(e4, tvm - 0.2, 1.0)
lu4 = lupa("lupaD", (XS[3], 1.3, 1.5), 0.45); visivel(lu4, tvm + 0.2); pop(lu4, tvm + 0.2, 0.45)
key(lu4, "location", tar - 0.4, (XS[3] - 0.15, 1.3, 1.5)); key(lu4, "location", tar + 0.3, (XS[3] + 0.15, 1.3, 1.6))
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tvz - 0.2, 1.0); apontar(pxD, tbr - 0.2, 1.0, "D", 40); espanto(pxD, tpis - 0.1, 1.0); apontar(pxD, tvm - 0.2, 1.1, "D", 60)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tbr - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: 1 estrela = 1 viatura; estrelas altas = 3 viaturas + helicóptero; tapete de pregos (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tpc = T(4, "Peça"); tsb = T(4, "subida"); tum = T(4, "uma"); tpo = T(4, "policiais"); tat = T(4, "altas"); thl = T(4, "helicópteros"); tsg = T(4, "Segundo"); tpg = T(4, "pregos")
tP4 = texto3d("tPeca4", "PEÇA 4: A SUBIDA", (X + 1.0, 1.3, ZT), 0.25, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
pnE, posE = painel_estrelas("pnE", X + 1.0, 3.4, s=0.18)
for o in pnE: visivel(o, t0 - 0.3)
acender(posE[0], tum - 0.1, 0.18, OURO)
for k in range(1, 4): acender(posE[k], tat - 0.1 + 0.1 * k, 0.18, OURO)
caminho_ = caixa("ruaE", (X + 1.1, 1.6, 0.03), (3.6, 1.2, 0.04), (0.30, 0.31, 0.36, 1))
for k in range(4): caixa(_id("faixaE"), (X - 0.4 + k * 1.0, 1.0, 0.06), (0.5, 0.08, 0.02), BRANCO, unico="faixaE")
v1 = carrinho("viatE1", (X + 0.6, 1.6, 0.05), BRANCO, 0.5, giroflex=True); visivel(v1, tum - 0.2); pop(v1, tum - 0.2, 0.5)
for k in range(2):
    vk = carrinho(_id("viatE"), (X + 1.4 + k * 0.85, 1.75 + 0.15 * k, 0.05), BRANCO, 0.45, giroflex=True)
    visivel(vk, tat + 0.1 * k); pop(vk, tat + 0.1 * k, 0.45)
heE, roE = helicoptero("heliE", (X + 1.6, 1.6, 2.4), 0.42); visivel(heE, thl - 0.4)
mover(heE, thl - 0.4, thl + 0.4, (X + 1.6, 1.6, 2.4), (X + 3.6, 1.6, 2.9)); girar_y(roE, thl - 0.4, t1 + 0.3, 3.0)
tpE = tapete_pregos("pregosE", (X + 1.4, 1.1, 0.06), 1.8); visivel(tpE, tsg); pop(tpE, tsg, 1.0)
lpg = texto3d("lPregos", "SEGUNDO JOGADORES", (X + 1.4, 1.2, 0.5), 0.13, BRANCO, 0.04); visivel(lpg, tsg); pop(lpg, tsg, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tum - 0.2, 1.0, "D", 30); espanto(pxE, tat - 0.1, 1.0); apontar(pxE, thl - 0.2, 1.1, "D", 70); pensar(pxE, tsg, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tat - 0.2, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — 6ª estrela: mapa em miniatura que fica vermelho (bloco 5) · radar vazio, zona que volta, retrato (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9; t6, t6f = S[6]
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tsx = T(5, "sexta"); tmi = T(5, "militar"); tesp = T(5, "espalha"); tin = T(5, "inteiro"); tfg = T(5, "Fugir")
trd = T(6, "radar"); tvo = T(6, "Volte"); trc = T(6, "recomeça"); tpp = T(6, "Peça"); tre = T(6, "retrato")
mesaF = caixa("mesaF", (X + 1.0, 1.7, 0.55), (3.2, 1.6, 1.1), (0.55, 0.40, 0.30, 1)); liso(mesaF)
for o in mapa_mini("mapaF", X + 1.0, 1.7, 1.15): visivel(o, t0 - 0.3, t6f + 0.3)
pnF, posF = painel_estrelas("pnF", X + 1.0, 3.35, s=0.2)
for o in pnF: visivel(o, t0 - 0.3, t6 - 0.1)
for k in range(6): acender(posF[k], tsx - 0.2 + 0.08 * k, 0.2, OURO, t6 - 0.1)
l6a = texto3d("l6a", "6ª ESTRELA", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(l6a, tsx - 0.3, t6 - 0.1); pop(l6a, tsx - 0.3, 1.0)
zv = zona_vermelha("zonaF", (X + 1.0, 1.7, 1.28), 0.3); visivel(zv, tesp - 0.2, t6 - 0.1)
zv.scale = (0.3, 0.6, 1); zv.keyframe_insert("scale", frame=f(tesp - 0.2)); zv.scale = (4.6, 2.2, 1); zv.keyframe_insert("scale", frame=f(tin + 0.4))
for k in range(3):
    vk = carrinho(_id("viatF"), (X + 0.2 + k * 0.8, 1.2, 1.25), BRANCO, 0.22, giroflex=True); visivel(vk, tmi - 0.1 + 0.1 * k, t6 - 0.1); pop(vk, tmi - 0.1 + 0.1 * k, 0.22)
heF, roF = helicoptero("heliF", (X + 1.6, 1.5, 2.55), 0.3); visivel(heF, tmi, t6 - 0.1); pop(heF, tmi, 0.3); girar_y(roF, tmi, t6, 3.0)
# bloco 6
rdF, pvF = radar_disco("radarF", (X + 0.35, 1.3, 2.6), 0.9); visivel(rdF, trd - 0.4, t6f + 0.3); pop(rdF, trd - 0.4, 0.9); girar_plano(pvF, trd - 0.4, t6f + 0.3, 0.6)
xF = xis("xF", (X + 0.35, 1.1, 2.6), 0.55); visivel(xF, trd + 0.1, tvo); pop(xF, trd + 0.1, 0.8)
zv2 = zona_vermelha("zonaF2", (X + 1.5, 1.7, 1.28), 0.45); piscar(zv2, tvo, trc + 0.8, 0.4)
bF = fa_("bonecoF", (X + 1.5, 1.6, 1.3), AMARELO, 0.5); visivel(bF, tvo - 0.1, tpp); pop(bF, tvo - 0.1, 0.5)
lrc = texto3d("lRecomeca", "RECOMEÇA", (X + 1.5, 1.2, 2.0), 0.2, VERMELHO, 0.05); visivel(lrc, trc - 0.2, tpp); pop(lrc, trc - 0.2, 1.0)
# retrato montado peça por peça (4 peças voam até o quadro)
qF = caixa("quadroF", (X + 1.65, 1.5, 2.75), (1.2, 0.08, 1.2), BRANCO); liso(qF); visivel(qF, tpp - 0.3); pop(qF, tpp - 0.3, 1.0)
for k, (dx, dz) in enumerate(((-0.27, 0.27), (0.27, 0.27), (-0.27, -0.27), (0.27, -0.27))):
    pc_ = caixa(_id("pecaF"), (0, 0, 0), (0.5, 0.06, 0.5), [PELE, AMARELO, ESCURO, LARANJA][k], unico=f"pecaF{k}")
    tt = tpp + 0.25 * k; visivel(pc_, tt)
    mover(pc_, tt, tt + 0.5, (X + 1.65 + dx, 1.42, 2.75 + dz), (X + 2.6, 1.2, 1.0 + k * 0.3))
rtF = esfera("rostoF", (X + 1.65, 1.36, 2.8), 0.28, PELE, sub=3); liso(rtF); visivel(rtF, tre - 0.1); pop(rtF, tre - 0.1, 1.0)
cbF = esfera("cabeloF", (X + 1.65, 1.32, 2.98), 0.29, ESCURO, sub=2); cbF.scale = (1, 1, 0.55); visivel(cbF, tre - 0.1); pop(cbF, tre - 0.1, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t6f + 0.3)
espanto(pxF, tsx - 0.2, 1.1); apontar(pxF, tesp - 0.2, 1.2, "D", 40); pensar(pxF, tfg - 0.1, 1.2)
apontar(pxF, trd - 0.3, 1.0, "D", 60); apontar(pxF, tvo - 0.1, 1.0, "D", 30); comemorar(pxF, tre - 0.2, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tesp - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t6 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t6f - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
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



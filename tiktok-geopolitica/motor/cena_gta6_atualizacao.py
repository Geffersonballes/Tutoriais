"""Série 2 — 'O que mudou na nova atualização do GTA 6?' (06/12, games A notícia, post 15:30 Cuiabá; estilo C cartoon,
mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem logo, personagem ou arte da Rockstar; SEM armas, tiro ou polícia):
"117 CORREÇÕES" + caixa de atualização · calendário 30/11, 2 consoles genéricos recebendo a caixa, "SEM CONTEÚDO NOVO",
chave inglesa "SÓ CONSERTO" · nuvem com chuva travada, sol/nuvem trocando rápido, relógio parado "CAPÍTULO 2" que volta a
girar · mapa com marcadores de missão, tela travada -> check, aviso de salvar -> check · peixe flutuando que cai na água,
bonequinhos que reagem, painel de estrelas genéricas · medidor "60 FPS" -> "30 FPS" com cadeado (segundo a Pure Xbox) ·
pilha de dinheiro que continua crescendo, chave inglesa passa reto, "AINDA FUNCIONA" · CTA: insetos (bugs) + balão "COMENTA".
Base: cena_gta6_cheats.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_atualizacao.py -- <pasta> [preview t1,t2 | range a,b]"""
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
def estrela(nome, loc, s=1.0, cor=OURO, emite=True):
    e = cilindro(nome, loc, 0.6 * s, 0.18 * s, cor, seg=10, unico="estrela" + str(cor[:3]))
    e.rotation_euler = (math.radians(90), 0, 0)
    bm = bmesh.new(); bm.from_mesh(e.data)
    for v in bm.verts:
        ang = math.atan2(v.co.y, v.co.x); k = round((ang + math.pi) / (2 * math.pi / 10))
        if k % 2: v.co.x *= 0.45; v.co.y *= 0.45
    bm.to_mesh(e.data); bm.free()
    if emite: BRILHO.append(e.data.materials[0])
    return e

def cadeado(nome, loc, s=1.0, cor=OURO):
    """Cadeado genérico: corpo + alça (anel em pé). Devolve (raiz, alça)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cdC"), (0, 0, 0), (0.8, 0.3, 0.65), cor, unico="cdC" + str(cor[0])); filho(v, c); liso(c)
    fu = cilindro(_id("cdF"), (0, 0, 0), 0.08, 0.1, ESCURO, seg=12, unico="cdF"); filho(v, fu); fu.location = (0, -0.16, 0.05); fu.rotation_euler = (math.radians(90), 0, 0)
    al = anel(_id("cdA"), (0, 0, 0), 0.28, 0.07, PRATA, seg=24, unico="cdA"); filho(v, al); al.location = (0, 0, 0.35); al.rotation_euler = (math.radians(90), 0, 0)
    return v, al

def chave(nome, loc, s=1.0, cor=OURO):
    """Chave genérica deitada (cabeça em anel à esquerda, dentes à direita)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("chA"), (0, 0, 0), 0.25, 0.08, cor, seg=24, unico="chA"); filho(v, a); a.location = (-0.55, 0, 0); a.rotation_euler = (math.radians(90), 0, 0)
    h = caixa(_id("chH"), (0, 0, 0), (0.9, 0.1, 0.12), cor, unico="chA"); filho(v, h); h.location = (0.15, 0, 0)
    for k in range(2):
        d = caixa(_id("chD"), (0, 0, 0), (0.1, 0.1, 0.22), cor, unico="chA"); filho(v, d); d.location = (0.4 + k * 0.18, 0, -0.14)
    BRILHO.append(mat(cor, "chA"))
    return v

def controle(nome, loc, s=1.0, cor=(0.18, 0.20, 0.26, 1)):
    """Controle genérico (sem marca): corpo, 2 pegadores, direcional em cruz, 4 botões e 2 botões de ombro.
    Devolve (raiz, [cima, direita, baixo, esquerda], [ombro esq, ombro dir])."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("ctC"), (0, 0, 0), (1.9, 0.4, 0.8), cor, unico="ctC"); filho(v, c); liso(c)
    for sx in (-1, 1):
        g = esfera(_id("ctG"), (0, 0, 0), 0.42, cor, sub=2, unico="ctC"); filho(v, g); g.location = (sx * 0.75, 0, -0.35); g.scale = (1, 0.9, 1.2); liso(g)
    dp = []
    for dx, dz in ((0, 0.17), (0.17, 0), (0, -0.17), (-0.17, 0)):
        b = caixa(_id("ctD"), (0, 0, 0), (0.16, 0.08, 0.16), PRATA, unico=_id("ctDm")); filho(v, b); b.location = (-0.5 + dx, -0.22, 0.05 + dz); dp.append(b)
    for k, cc in enumerate((VERDE, VERMELHO, AZUL, ROSA)):
        bt = esfera(_id("ctB"), (0, 0, 0), 0.08, cc, sub=1, unico="ctB" + str(k)); filho(v, bt)
        bt.location = (0.5 + (0.15 if k == 1 else -0.15 if k == 3 else 0), -0.22, 0.05 + (0.15 if k == 0 else -0.15 if k == 2 else 0))
    om = []
    for sx in (-1, 1):
        o = caixa(_id("ctO"), (0, 0, 0), (0.5, 0.3, 0.14), CINZA_B, unico=_id("ctOm")); filho(v, o); o.location = (sx * 0.62, 0, 0.47); liso(o); om.append(o)
    return v, dp, om

def acende_mat(ob, t, cor_on, cor_off=PRATA, dur=0.5):
    """Botão que acende (troca de cor) em t e apaga depois de dur."""
    m = ob.data.materials[0]
    cor_key(m, t - 0.05, cor_off); cor_key(m, t, cor_on); cor_key(m, t + dur, cor_on); cor_key(m, t + dur + 0.05, cor_off)

def rampa(nome, loc, s=1.0, cor=LARANJA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    r = caixa(_id("rpR"), (0, 0, 0), (1.6, 1.0, 0.12), cor, unico="rpR"); filho(v, r); r.rotation_euler = (0, math.radians(-22), 0); r.location = (0, 0, 0.3)
    b = caixa(_id("rpB"), (0, 0, 0), (0.12, 1.0, 0.65), ESCURO, unico="rpB"); filho(v, b); b.location = (0.72, 0, 0.32)
    return v

def peixe(nome, loc, s=1.0, cor=CIANO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("pxC"), (0, 0, 0), 0.4, cor, sub=3, unico="pxC"); filho(v, c); c.scale = (1.4, 0.5, 0.8); liso(c)
    cd = cilindro(_id("pxT"), (0, 0, 0), 0.32, 0.1, cor, seg=3, unico="pxC"); filho(v, cd); cd.location = (-0.62, 0, 0); cd.rotation_euler = (math.radians(90), 0, math.radians(0))
    o = esfera(_id("pxO"), (0, 0, 0), 0.08, ESCURO, sub=1, unico="pxO"); filho(v, o); o.location = (0.35, -0.18, 0.1)
    return v

def chama(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = cilindro(_id("chm"), (0, 0, 0), 0.22, 0.7, LARANJA, seg=10, r2=0.0, unico="chm"); filho(v, a); a.rotation_euler = (0, math.radians(-90), 0)
    b = cilindro(_id("chm2"), (0, 0, 0), 0.12, 0.45, AMARELO, seg=10, r2=0.0, unico="chm2"); filho(v, b); b.rotation_euler = (0, math.radians(-90), 0); b.location = (0.05, -0.05, 0)
    BRILHO.append(mat(LARANJA, "chm")); BRILHO.append(mat(AMARELO, "chm2"))
    return v

def lente(nome, loc, s=1.0):
    """Lente 'olho de peixe' (disco de vidro abaulado com aro)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("leA"), (0, 0, 0), 0.5, 0.08, ESCURO, seg=32, unico="leA"); filho(v, a); a.rotation_euler = (math.radians(90), 0, 0)
    g = esfera(_id("leG"), (0, 0, 0), 0.5, (0.65, 0.88, 1.0, 1), sub=3, unico="leG"); filho(v, g); g.scale = (1, 0.35, 1); liso(g)
    return v

def notas(nome, loc, s=1.0):
    """Pilha de notas verdes genéricas (sem desenho de moeda real)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(5):
        n = caixa(_id("ntN"), (0, 0, 0), (1.0, 0.5, 0.08), (0.35, 0.75, 0.40, 1), unico="ntN"); filho(v, n); n.location = (0.02 * (k % 2), 0, k * 0.1); n.rotation_euler = (0, 0, math.radians(4 * (k % 3 - 1)))
        fx = caixa(_id("ntF"), (0, 0, 0), (0.25, 0.52, 0.09), (0.85, 0.95, 0.80, 1), unico="ntF"); filho(v, fx); fx.location = (0, 0, k * 0.1)
    return v

def sol(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("solC"), (0, 0, 0), 0.4, AMARELO, sub=3, unico="solC"); filho(v, c); liso(c); BRILHO.append(mat(AMARELO, "solC"))
    for k in range(8):
        r = caixa(_id("solR"), (0, 0, 0), (0.18, 0.08, 0.08), LARANJA, unico="solR"); filho(v, r)
        a = k * math.pi / 4; r.location = (0.58 * math.cos(a), 0, 0.58 * math.sin(a)); r.rotation_euler = (0, -a, 0)
    return v

def nuvem_c(nome, loc, s=1.0, cor=BRANCO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx, dz, r in ((-0.35, 0, 0.3), (0, 0.12, 0.38), (0.38, 0, 0.3)):
        b = esfera(_id("nvB"), (0, 0, 0), r, cor, sub=2, unico="nvB" + str(cor[0])); filho(v, b); b.location = (dx, 0, dz); liso(b)
    return v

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

def casinha(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("csC"), (0, 0, 0), (0.7, 0.5, 0.5), ROSA, unico="csC"); filho(v, c)
    t = cilindro(_id("csT"), (0, 0, 0), 0.55, 0.55, VERMELHO, seg=4, r2=0.0, unico="csT"); filho(v, t); t.location = (0, 0, 0.4); t.rotation_euler = (0, 0, math.radians(45)); t.scale = (1, 0.75, 0.6)
    return v

def trofeu(nome, loc, s=1.0, cor=OURO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("trB"), (0, 0, 0), (0.6, 0.4, 0.18), ESCURO, unico="trB"); filho(v, b); b.location = (0, 0, -0.55)
    h = cilindro(_id("trH"), (0, 0, 0), 0.08, 0.35, cor, seg=10, unico="trM" + str(cor[0])); filho(v, h); h.location = (0, 0, -0.3)
    c = cilindro(_id("trC"), (0, 0, 0), 0.18, 0.55, cor, seg=20, r2=0.42, unico="trM" + str(cor[0])); filho(v, c); c.location = (0, 0, 0.05); liso(c)
    for sx in (-1, 1):
        a = anel(_id("trA"), (0, 0, 0), 0.16, 0.04, cor, seg=16, unico="trM" + str(cor[0])); filho(v, a); a.location = (sx * 0.45, 0, 0.12); a.rotation_euler = (math.radians(90), 0, 0)
    if cor == OURO: BRILHO.append(mat(cor, "trM" + str(cor[0])))
    return v

def disquete(nome, loc, s=1.0, cor=AZUL):
    """Ícone de salvar (disquete genérico)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("dsC"), (0, 0, 0), (0.9, 0.12, 0.9), cor, unico="dsC" + str(cor[:3])); filho(v, c); liso(c)
    m = caixa(_id("dsM"), (0, 0, 0), (0.45, 0.04, 0.25), PRATA, unico="dsM"); filho(v, m); m.location = (0.05, -0.07, 0.3)
    e = caixa(_id("dsE"), (0, 0, 0), (0.6, 0.04, 0.35), BRANCO, unico="dsE"); filho(v, e); e.location = (0, -0.07, -0.2)
    return v

def interruptor(nome, loc, s=1.0):
    """Chave liga/desliga. Devolve (raiz, alavanca)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    p = caixa(_id("itP"), (0, 0, 0), (0.6, 0.12, 0.9), BRANCO, unico="itP"); filho(v, p); liso(p)
    pv = vazio(_id("itV")); filho(v, pv); pv.location = (0, -0.08, 0)
    a = caixa(_id("itA"), (0, 0, 0), (0.18, 0.14, 0.4), VERDE, unico="itA"); filho(pv, a); a.location = (0, 0, 0.15)
    return v, pv

def seta_dir(nome, loc, direcao, cor=AMARELO, s=0.45):
    """Seta do direcional: 'C'ima, 'D'ireita, 'B'aixo, 'E'squerda."""
    a = seta3d(nome, 0.7, cor); a.location = loc
    a.rotation_euler = (0, math.radians({"C": 0, "D": 90, "B": 180, "E": -90}[direcao]), 0)
    BRILHO.append(a.data.materials[0])
    return a


# ---------------------------------------------------------------- modelos novos desta cena (genéricos, sem marca)
def caixa_att(nome, loc, s=1.0, cor=ROXO):
    """Caixa de atualização genérica (pacote) com seta para baixo."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("caC"), (0, 0, 0), (1.0, 0.7, 0.8), cor, unico="caC" + str(cor[0])); filho(v, c); liso(c)
    f_ = caixa(_id("caF"), (0, 0, 0), (0.18, 0.72, 0.82), AMARELO, unico="caF"); filho(v, f_)
    a = seta3d(_id("caS"), 0.55, BRANCO); filho(v, a); a.location = (0, -0.38, 0.05); a.rotation_euler = (0, math.radians(180), 0)
    a.scale = (0.8, 0.8, 0.8); BRILHO.append(a.data.materials[0])
    return v

def console_gen(nome, loc, s=1.0, cor=BRANCO, cor2=ESCURO):
    """Console genérico (torre sem marca, luz azul)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cgC"), (0, 0, 0), (0.55, 0.5, 1.3), cor, unico="cgC" + str(cor[0])); filho(v, c); liso(c)
    m = caixa(_id("cgM"), (0, 0, 0), (0.2, 0.52, 1.32), cor2, unico="cgM" + str(cor2[0])); filho(v, m)
    l = caixa(_id("cgL"), (0, 0, 0), (0.06, 0.05, 0.5), CIANO, unico="cgL"); filho(v, l); l.location = (0.18, -0.27, 0.2)
    BRILHO.append(mat(CIANO, "cgL"))
    return v

def calendario(nome, loc, texto, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("clB"), (0, 0, 0), (1.0, 0.1, 0.9), BRANCO, unico="clB"); filho(v, b); liso(b)
    t = caixa(_id("clT"), (0, 0, 0), (1.02, 0.12, 0.22), VERMELHO, unico="clT"); filho(v, t); t.location = (0, -0.01, 0.4)
    tx = texto3d(_id("clX"), texto, (0, 0, 0), 0.3, ESCURO, 0.04); filho(v, tx); tx.location = (0, -0.08, -0.08)
    return v

def chave_inglesa(nome, loc, s=1.0, cor=PRATA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    h = caixa(_id("ciH"), (0, 0, 0), (0.2, 0.1, 1.1), cor, unico="ciH"); filho(v, h); liso(h)
    a = anel(_id("ciA"), (0, 0, 0), 0.22, 0.08, cor, seg=20, unico="ciH"); filho(v, a); a.location = (0, 0, 0.65); a.rotation_euler = (math.radians(90), 0, 0)
    g = caixa(_id("ciG"), (0, 0, 0), (0.24, 0.11, 0.5), LARANJA, unico="ciG"); filho(v, g); g.location = (0, 0, -0.3)
    return v

def inseto(nome, loc, s=1.0, cor=VERDE):
    """Bug genérico (besourinho de desenho)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = esfera(_id("inC"), (0, 0, 0), 0.3, cor, sub=3, unico="inC" + str(cor[0])); filho(v, c); c.scale = (1.2, 0.8, 0.7); liso(c)
    h = esfera(_id("inH"), (0, 0, 0), 0.16, ESCURO, sub=2, unico="inH"); filho(v, h); h.location = (0.36, 0, 0.02)
    for sx in (-1, 0, 1):
        p = caixa(_id("inP"), (0, 0, 0), (0.04, 0.7, 0.04), ESCURO, unico="inP"); filho(v, p); p.location = (sx * 0.15, 0, -0.12)
    for sy in (-1, 1):
        o = esfera(_id("inO"), (0, 0, 0), 0.05, BRANCO, sub=1, unico="inO"); filho(v, o); o.location = (0.46, sy * 0.07, 0.08)
    return v

def balao(nome, loc, texto, s=1.0, cor=BRANCO, cor_txt=ESCURO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("baB"), (0, 0, 0), (1.9, 0.12, 0.7), cor, unico="baB" + str(cor[0])); filho(v, b); liso(b)
    p = cilindro(_id("baP"), (0, 0, 0), 0.18, 0.12, cor, seg=3, unico="baB" + str(cor[0])); filho(v, p); p.location = (-0.6, 0, -0.42); p.rotation_euler = (math.radians(90), 0, 0)
    t = texto3d(_id("baT"), texto, (0, 0, 0), 0.22, cor_txt, 0.04); filho(v, t); t.location = (0, -0.09, 0)
    return v

def tela_gen(nome, loc, s=1.0, cor=TELA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    m = caixa(_id("tgM"), (0, 0, 0), (1.5, 0.12, 1.0), ESCURO, unico="tgM"); filho(v, m); liso(m)
    t = caixa(_id("tgT"), (0, 0, 0), (1.34, 0.04, 0.84), cor, unico="tgT" + str(cor[:3])); filho(v, t); t.location = (0, -0.07, 0)
    BRILHO.append(mat(cor, "tgT" + str(cor[:3])))
    return v

# =====================================================================
# ZONA A (x = 0) — gancho: "117 CORREÇÕES" + caixa de atualização + "1 FICOU DE FORA" + '?'. CTA (bloco 7): insetos + balão
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.25, 0.30, 0.55, 1))
tce = T(0, "Cento"); tco = T(0, "correções"); tma = T(0, "Mas"); tfi = T(0, "ficou"); tmu = T(0, "mudou")
l117 = texto3d("l117", "117 CORREÇÕES", (X + 1.0, 1.3, 3.35), 0.36, AMARELO, 0.12); visivel(l117, 0.0, t1 + 0.3); pop(l117, 0.2, 1.0)
caA = caixa_att("caixaA", (X + 1.0, 1.4, 1.75), 1.15); visivel(caA, 0.0, t1 + 0.3); pop(caA, 0.05, 1.15)
pular(caA, 0.4, tma, 0.12, 0.6)
for k in range(5):
    ck = check(_id("ckA"), (X + 0.1 + k * 0.45, 1.2, 2.75), 0.45); visivel(ck, tco + 0.1 * k, tma); pop(ck, tco + 0.1 * k, 0.45)
lfA = texto3d("lFora", "1 FICOU DE FORA", (X + 1.0, 1.1, 2.75), 0.31, VERMELHO, 0.06); visivel(lfA, tfi - 0.2, t1 + 0.3); pop(lfA, tfi - 0.2, 1.0)
iqA = interroga("iqA", (X + 2.3, 1.2, 1.6), 0.35, AMARELO); visivel(iqA, tmu - 0.3, t1 + 0.3); pop(iqA, tmu - 0.3, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tqu = T(7, "Qual"); ter = T(7, "erro"); tpe = T(7, "persegue"); tcm = T(7, "Comenta")
lqA = texto3d("lQual", "QUAL ERRO AINDA TE PERSEGUE?", (X + 1.0, 1.2, 3.35), 0.2, AMARELO, 0.06); visivel(lqA, tqu - 0.2); pop(lqA, tqu - 0.2, 1.0)
for k, cc in enumerate((VERDE, ROSA, CIANO)):
    bg = inseto(_id("bugA"), (X + 0.2 + k * 0.9, 1.3, 0.5), 1.05, cc); visivel(bg, ter - 0.2 + 0.1 * k); pop(bg, ter - 0.2 + 0.1 * k, 1.05)
    mover(bg, tpe - 0.3, tpe + 1.2, (X + 0.6 + k * 0.9, 1.3, 0.5), (X + 0.2 + k * 0.9, 1.3, 0.5))
    pular(bg, ter, FIM, 0.08, 0.3 + 0.05 * k)
baA = balao("balaoA", (X + 1.2, 1.3, 2.1), "COMENTA!", 1.0, BRANCO, ESCURO); visivel(baA, tcm - 0.2); pop(baA, tcm - 0.2, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
acenar(px, 0.05, 1.0); espanto(px, tco - 0.1, 1.1); apontar(px, tfi - 0.15, 1.1, "D", 30); pensar(px, tmu - 0.2, 1.1)
pensar(px, tqu - 0.1, 1.0); apontar(px, tcm - 0.2, 1.0, "D", 40)
acenar(px, LEG[-1]["e"] + 0.4, 1.4); comemorar(px, LEG[-1]["e"] + 2.2, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tco, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — peça 1: o pacote. Calendário 30/11, 2 consoles genéricos recebem a caixa; SEM CONTEÚDO NOVO; SÓ CONSERTO (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.30, 0.45, 0.60, 1))
tpc = T(1, "Peça"); tsa = T(1, "Saiu"); ttr = T(1, "trinta"); tps = T(1, "PlayStation"); txb = T(1, "Xbox"); tse = T(1, "Sem"); tcs = T(1, "conserto")
tP1 = texto3d("tPeca1", "PEÇA 1: O PACOTE", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
caB = calendario("calB", (X + 1.0, 1.3, 3.1), "30/11", 1.0); visivel(caB, ttr - 0.3, tse - 0.1); pop(caB, ttr - 0.3, 1.0)
c1 = console_gen("consB1", (X + 0.4, 1.5, 0.65), 0.9, BRANCO, ESCURO); visivel(c1, tps - 0.25); pop(c1, tps - 0.25, 0.9)
c2 = console_gen("consB2", (X + 2.1, 1.5, 0.65), 0.9, ESCURO, VERDE); visivel(c2, txb - 0.25); pop(c2, txb - 0.25, 0.9)
for k, (cx_, tt) in enumerate(((X + 0.4, tps), (X + 2.1, txb))):
    cb = caixa_att(_id("caB"), (cx_, 1.3, 3.0), 0.5); visivel(cb, tt + 0.1, tt + 1.0)
    mover(cb, tt + 0.1, tt + 0.8, (cx_, 1.3, 1.6), (cx_, 1.3, 3.0))
    ck = check(_id("ckB"), (cx_, 1.1, 1.8), 0.6); visivel(ck, tt + 0.9); pop(ck, tt + 0.9, 0.6)
lsB = texto3d("lSemNovo", "SEM CONTEÚDO NOVO", (X + 1.25, 1.2, 3.1), 0.22, VERMELHO, 0.06); visivel(lsB, tse - 0.1, tcs - 0.3); pop(lsB, tse - 0.1, 1.0)
xB = xis("xB", (X + 1.25, 1.05, 2.4), 0.7); visivel(xB, tse + 0.2, tcs - 0.3); pop(xB, tse + 0.2, 1.0)
ciB = chave_inglesa("chaveB", (X + 1.25, 1.3, 1.95), 0.9); visivel(ciB, tcs - 0.4); pop(ciB, tcs - 0.4, 0.9)
key(ciB, "rotation_euler", tcs - 0.2, (0, math.radians(-25), 0)); key(ciB, "rotation_euler", tcs + 0.2, (0, math.radians(25), 0)); key(ciB, "rotation_euler", tcs + 0.6, (0, math.radians(-15), 0))
lcB = texto3d("lConserto", "SÓ CONSERTO", (X + 1.25, 1.2, 3.25), 0.28, VERDE, 0.07); visivel(lcB, tcs - 0.3); pop(lcB, tcs - 0.3, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, ttr - 0.2, 1.0, "D", 50); apontar(pxB, tps - 0.1, 1.0, "D", 20); apontar(pxB, txb - 0.1, 1.0, "D", 30); pensar(pxB, tse, 1.0); comemorar(pxB, tcs - 0.2, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tps - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 2: o clima. Nuvem com chuva travada; sol/nuvem trocando rápido; relógio do CAPÍTULO 2 parado -> volta (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tch = T(2, "chuva"); ttv = T(2, "travava"); ttc = T(2, "trocava"); tcp = T(2, "capítulo"); trl = T(2, "relógio"); tpr = T(2, "parava"); tcr = T(2, "corrigidos")
tP2 = texto3d("tPeca2", "PEÇA 2: O CLIMA", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
nvC = nuvem_c("nuvemC", (X + 0.7, 1.3, 2.7), 1.0, (0.62, 0.66, 0.76, 1)); visivel(nvC, tch - 0.3, tcp - 0.1); pop(nvC, tch - 0.3, 1.0)
for k in range(4):   # gotas paradas no ar (chuva "travada")
    gt = esfera(_id("gotaC"), (X + 0.4 + 0.2 * k, 1.3, 2.1 - 0.15 * (k % 2)), 0.07, AZUL, sub=1, unico="gotaC"); visivel(gt, ttv - 0.1, ttc - 0.1)
ltC = texto3d("lTrav", "TRAVADA", (X + 0.7, 1.2, 1.55), 0.28, VERMELHO, 0.05); visivel(ltC, ttv - 0.1, ttc - 0.1); pop(ltC, ttv - 0.1, 1.0)
soC = sol("solC", (X + 2.0, 1.3, 2.7), 0.8); nvC2 = nuvem_c("nuvemC2", (X + 2.0, 1.25, 2.7), 0.85, (0.62, 0.66, 0.76, 1))
jan_s = []; jan_n = []; t = ttc - 0.1
while t < tcp - 0.2:
    jan_s.append((t, t + 0.18)); jan_n.append((t + 0.18, t + 0.36)); t += 0.36
visivel_janelas(soC, jan_s); visivel_janelas(nvC2, jan_n)
lrC = texto3d("lRapido", "RÁPIDO DEMAIS", (X + 1.9, 1.2, 1.75), 0.24, VERMELHO, 0.05); visivel(lrC, ttc, tcp - 0.1); pop(lrC, ttc, 1.0)
lcC = texto3d("lCap2", "CAPÍTULO 2", (X + 1.2, 1.2, 3.2), 0.28, CIANO, 0.07); visivel(lcC, tcp - 0.2); pop(lcC, tcp - 0.2, 1.0)
rlC, pvC = relogio("relogioC", (X + 1.2, 1.4, 1.9), 1.2); visivel(rlC, trl - 0.25); pop(rlC, trl - 0.25, 1.2)
key(pvC, "rotation_euler", trl - 0.25, (0, math.radians(60), 0)); key(pvC, "rotation_euler", tcr - 0.05, (0, math.radians(60), 0))
key(pvC, "rotation_euler", t1 + 0.3, (0, math.radians(60 + 720), 0))
lpC = texto3d("lParou", "PAROU", (X + 2.4, 1.2, 1.9), 0.28, VERMELHO, 0.05); visivel(lpC, tpr - 0.1, tcr - 0.05); pop(lpC, tpr - 0.1, 1.0)
ckC = check("ckC", (X + 2.35, 1.1, 2.0), 1.0); visivel(ckC, tcr); pop(ckC, tcr, 1.0)
soC2 = sol("solC2", (X + 0.4, 1.3, 2.7), 0.7); visivel(soC2, tcr); pop(soC2, tcr, 0.7)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
apontar(pxC, tch - 0.2, 1.0, "D", 50); espanto(pxC, ttc - 0.1, 1.0); apontar(pxC, trl - 0.2, 1.0, "D", 30); comemorar(pxC, tcr - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tcp - 0.2, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 3: a história. Mapa com marcadores de missão que voltam; tela travada -> check; aviso de salvar -> check (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.20, 0.22, 0.40, 1))
tpc = T(3, "Peça"); tmi = T(3, "Missões"); tvo = T(3, "voltaram"); ttr = T(3, "travamentos"); tsu = T(3, "sumiram"); tav = T(3, "aviso"); tsl = T(3, "salvou"); ttb = T(3, "também")
tP3 = texto3d("tPeca3", "PEÇA 3: A HISTÓRIA", (X + 1.0, 1.3, ZT), 0.25, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
mpD = mapa_mini("mapaD", X + 1.1, y=1.7, z=0.9)
for o in mpD: visivel(o, tmi - 0.3, ttr - 0.1)
for k, (dx, dy) in enumerate(((-0.8, -0.2), (0.1, 0.1), (0.9, -0.1))):
    mk = cilindro(_id("mkD"), (X + 1.1 + dx, 1.6 + dy, 1.5), 0.16, 0.5, AMARELO, seg=12, r2=0.0, unico="mkD"); mk.rotation_euler = (math.radians(180), 0, 0)
    visivel(mk, tvo - 0.1 + 0.15 * k, ttr - 0.1); pop(mk, tvo - 0.1 + 0.15 * k, 1.0); pular(mk, tvo + 0.3, ttr - 0.1, 0.15, 0.5)
BRILHO.append(mat(AMARELO, "mkD"))
lmD = texto3d("lMissoes", "MISSÕES VOLTARAM", (X + 1.1, 1.2, 3.1), 0.22, VERDE, 0.06); visivel(lmD, tvo - 0.2, ttr - 0.1); pop(lmD, tvo - 0.2, 1.0)
tvD = tela_gen("telaD", (X + 0.6, 1.4, 1.9), 1.0, (0.08, 0.08, 0.10, 1)); visivel(tvD, ttr - 0.2, tsu); pop(tvD, ttr - 0.2, 1.0)
xD = xis("xD", (X + 0.6, 1.25, 1.9), 0.7); visivel(xD, ttr, tsu); pop(xD, ttr, 1.0)
tvD2 = tela_gen("telaD2", (X + 0.6, 1.4, 1.9), 1.0, (0.15, 0.65, 0.35, 1)); visivel(tvD2, tsu); pop(tvD2, tsu, 1.0)
ltD = texto3d("lTravam", "MENOS TRAVAMENTOS", (X + 1.1, 1.2, 3.1), 0.2, CIANO, 0.06); visivel(ltD, ttr - 0.1); pop(ltD, ttr - 0.1, 1.0)
dsD = disquete("disqD", (X + 2.1, 1.4, 1.9), 0.9, AZUL); visivel(dsD, tav - 0.25); pop(dsD, tav - 0.25, 0.9)
exD = texto3d("lExcl", "!", (X + 2.55, 1.15, 2.4), 0.5, VERMELHO, 0.08); visivel(exD, tav - 0.1, ttb - 0.1); pop(exD, tav - 0.1, 1.0)
ckD = check("ckD", (X + 2.55, 1.15, 2.4), 0.8); visivel(ckD, ttb - 0.1); pop(ckD, ttb - 0.1, 0.8)
ckD2 = check("ckD2", (X + 0.6, 1.2, 1.9), 0.8); visivel(ckD2, tsu + 0.1); pop(ckD2, tsu + 0.1, 0.8)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
apontar(pxD, tmi - 0.1, 1.0, "D", 30); comemorar(pxD, tvo - 0.1, 1.0); apontar(pxD, ttr - 0.1, 1.0, "D", 20); apontar(pxD, tav - 0.2, 1.0, "D", 50); comemorar(pxD, ttb - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(ttr - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 4: o mundo. Peixe flutuando cai na água; bonequinhos reagem; painel de estrelas genéricas acerta (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tpc = T(4, "Peça"); tpx = T(4, "Peixe"); tfl = T(4, "flutuando"); tcg = T(4, "Corrigido"); tpd = T(4, "Pedestre"); trg = T(4, "reagia"); tnv = T(4, "nível"); tpr = T(4, "procurado"); ttb = T(4, "também")
tP4 = texto3d("tPeca4", "PEÇA 4: O MUNDO", (X + 1.0, 1.3, ZT), 0.26, AMARELO, 0.08); visivel(tP4, t0 - 0.3); pop(tP4, tpc - 0.15, 1.0)
agE = caixa("aguaE", (X + 1.1, 1.6, 0.25), (3.0, 1.2, 0.5), (0.25, 0.60, 0.90, 1)); visivel(agE, tpx - 0.3, tpd - 0.1); pop(agE, tpx - 0.3, 1.0)
pxE_ = peixe("peixeE", (X + 1.2, 1.3, 2.0), 0.9, CIANO); visivel(pxE_, tpx - 0.2, tpd - 0.1); pop(pxE_, tpx - 0.2, 0.9)
pular(pxE_, tpx + 0.2, tcg - 0.2, 0.12, 0.6)
key(pxE_, "location", tcg - 0.15, (X + 1.2, 1.3, 2.0)); key(pxE_, "location", tcg + 0.3, (X + 1.2, 1.3, 0.55))
lfE = texto3d("lFlut", "FLUTUANDO?", (X + 1.2, 1.2, 3.1), 0.24, VERMELHO, 0.06); visivel(lfE, tfl - 0.1, tcg - 0.1); pop(lfE, tfl - 0.1, 1.0)
lcE = texto3d("lCorr", "CORRIGIDO!", (X + 1.2, 1.2, 3.1), 0.26, VERDE, 0.07); visivel(lcE, tcg - 0.1, tpd - 0.1); pop(lcE, tcg - 0.1, 1.0)
for k, cc in enumerate((AZUL, ROSA, LARANJA)):
    fa = fa_(_id("pedE"), (X + 0.3 + k * 0.6, 1.5, 0.0), cc, 0.9); visivel(fa, tpd - 0.2 + 0.1 * k, tnv - 0.1); pop(fa, tpd - 0.2 + 0.1 * k, 0.9)
    pular(fa, trg, tnv - 0.1, 0.25, 0.35 + 0.05 * k)
irE = interroga("irE", (X + 0.9, 1.2, 2.6), 0.25, BRANCO); visivel(irE, tpd, trg + 0.1); pop(irE, tpd, 1.0)
lrE = texto3d("lReage", "AGORA REAGEM", (X + 0.9, 1.2, 3.1), 0.22, CIANO, 0.06); visivel(lrE, trg - 0.1, tnv - 0.1); pop(lrE, trg - 0.1, 1.0)
obsE, posE = painel_estrelas("painelE", X + 1.6, 2.4, y=1.5, s=0.3, n=5)
for o in obsE: visivel(o, tnv - 0.2); pop(o, tnv - 0.2, 1.0)
for k, p in enumerate(posE): acender(p, tpr + 0.12 * k, 0.3)
lnE = texto3d("lNivel", "NÍVEL DE PROCURADO", (X + 1.6, 1.2, 3.25), 0.2, AMARELO, 0.06); visivel(lnE, tnv - 0.2); pop(lnE, tnv - 0.2, 1.0)
ckE = check("ckE", (X + 1.6, 1.1, 1.6), 0.9); visivel(ckE, ttb - 0.1); pop(ckE, ttb - 0.1, 0.9)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
espanto(pxE, tfl - 0.1, 1.0); comemorar(pxE, tcg - 0.1, 1.0); apontar(pxE, tpd - 0.1, 1.0, "D", 30); apontar(pxE, tnv - 0.2, 1.0, "D", 50); comemorar(pxE, ttb - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tpd - 0.2, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — Xbox: medidor 60 FPS -> 30 FPS com cadeado, "SEGUNDO A PURE XBOX" (bloco 5)
#                    o que ficou de fora: pilha de dinheiro segue crescendo; chave inglesa passa reto; AINDA FUNCIONA (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9; t6, t6f = S[6]
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tsg = T(5, "Segundo"); ttq = T(5, "truque"); tps = T(5, "passava"); ttr = T(5, "trinta"); tac = T(5, "acabou")
tgl = T(6, "glitch"); tdi = T(6, "dinheiro"); tsg6 = T(6, "Segundo"); tct = T(6, "continua"); tfu = T(6, "funcionando")
lxF = texto3d("lXbox", "NO XBOX", (X + 1.0, 1.3, ZT), 0.28, VERDE, 0.08); visivel(lxF, t0 - 0.3, t6 - 0.1); pop(lxF, t0, 1.0)
lsF = texto3d("lPure", "SEGUNDO A PURE XBOX", (X + 1.25, 1.1, 3.4), 0.19, BRANCO, 0.04); visivel(lsF, tsg - 0.1, t6 - 0.1); pop(lsF, tsg - 0.1, 1.0)
mF, bF, mmF = barra("fpsF", X + 1.2, 1.5, 0.6, 2.2, w=0.8, cor=VERDE)
visivel(mF, ttq - 0.3, t6 - 0.1); visivel(bF, ttq - 0.3, t6 - 0.1); pop(mF, ttq - 0.3, 1.0)
encher(bF, ttq - 0.2, tps + 0.3, 0.5, 1.0); encher(bF, tac - 0.1, tac + 0.4, 1.0, 0.5)
cor_key(mmF, tac - 0.1, VERDE); cor_key(mmF, tac + 0.3, AMARELO)
l60 = texto3d("l60", "60 FPS", (X + 2.3, 1.2, 2.6), 0.26, VERDE, 0.06); visivel(l60, tps - 0.1, tac - 0.1); pop(l60, tps - 0.1, 1.0)
l30 = texto3d("l30", "30 FPS", (X + 2.3, 1.2, 1.6), 0.26, AMARELO, 0.06); visivel(l30, ttr - 0.1, t6 - 0.1); pop(l30, ttr - 0.1, 1.0)
xF = xis("xF", (X + 2.3, 1.05, 2.6), 0.8); visivel(xF, tac - 0.1, t6 - 0.1); pop(xF, tac - 0.1, 1.0)
cdF, alF = cadeado("cadF", (X + 0.3, 1.3, 2.2), 0.7, VERMELHO); visivel(cdF, tac, t6 - 0.1); pop(cdF, tac, 0.7)
# bloco 6
ldF = texto3d("lFicou", "O QUE FICOU DE FORA", (X + 1.0, 1.3, ZT), 0.24, VERMELHO, 0.08); visivel(ldF, t6 - 0.1); pop(ldF, t6, 1.0)
iqF = interroga("iqF", (X + 1.2, 1.2, 2.2), 0.4, AMARELO); visivel(iqF, t6 - 0.1, tgl - 0.1); pop(iqF, t6, 1.0)
for k in range(5):
    nt = notas(_id("notasF"), (X + 0.5 + (k % 3) * 0.75, 1.4, 0.3 + (k // 3) * 0.55), 0.7); visivel(nt, tdi - 0.2 + 0.25 * k); pop(nt, tdi - 0.2 + 0.25 * k, 0.7)
for k in range(3):
    nt = notas(_id("notasF2"), (X + 0.5 + k * 0.75, 1.4, 1.4), 0.7); visivel(nt, tct + 0.2 * k); pop(nt, tct + 0.2 * k, 0.7)
lgF = texto3d("lGlitch", "GLITCH DO DINHEIRO", (X + 1.25, 1.2, 3.35), 0.2, AMARELO, 0.06); visivel(lgF, tgl - 0.1); pop(lgF, tgl - 0.1, 1.0)
ciF = chave_inglesa("chaveF", (X - 0.5, 1.2, 2.5), 0.9); visivel(ciF, tsg6 - 0.2, tct + 0.2)
mover(ciF, tsg6 - 0.2, tct + 0.2, (X + 3.2, 1.2, 2.5), (X - 0.5, 1.2, 2.5)); girar_plano(ciF, tsg6 - 0.2, tct + 0.2, 0.8)
laF = texto3d("lAinda", "AINDA FUNCIONA", (X + 1.25, 1.1, 2.65), 0.32, VERMELHO, 0.07); visivel(laF, tfu - 0.2); pop(laF, tfu - 0.2, 1.0)
liF = texto3d("lImprensa", "SEGUNDO TESTES DA IMPRENSA", (X + 1.25, 1.1, 2.2), 0.17, BRANCO, 0.03); visivel(liF, tsg6 - 0.1); pop(liF, tsg6 - 0.1, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t6f + 0.3)
pensar(pxF, t0, 1.0); apontar(pxF, ttq - 0.2, 1.0, "D", 40); espanto(pxF, tac - 0.1, 1.0)
pensar(pxF, t6, 1.0); espanto(pxF, tdi - 0.1, 1.1); apontar(pxF, tfu - 0.2, 1.1, "D", 40)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(ttq - 0.2, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t6 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t6f - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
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



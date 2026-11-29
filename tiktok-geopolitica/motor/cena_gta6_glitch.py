"""Série 2 — 'Como o GTA 6 duplica dinheiro sozinho?' (29/11, games A notícia; estilo C cartoon, mascote Pixel, visual nível 2).
Mecanismo em objetos genéricos: bolsa cinza lisa (sem logo), dois placares BOLSO e CHÃO, bug-inseto, chave de fenda 'PATCH'.
Sem logo, arte, mapa ou personagem da Rockstar. Não ensina o passo a passo (nenhum botão/sequência).
Blocos: gancho (bolsa cai e volta, $10 MIL -> $20 MIL, seta) · relatos (Vice/ComicBook, +1 MILHÃO, relógio, DINHEIRO DO JOGO) ·
dois lugares (placares BOLSO/CHÃO, código trancado, DUPE) · o certo (-10 MIL / +10 MIL, seta TRANSFERÊNCIA) ·
o bug (o -10 é pulado, bolso fica, volta somado = $20 MIL) · repete (seta sobe, moedas do nada, SEM MISSÃO) ·
por que corrigem (balança desequilibra, etiquetas $1, chave de fenda PATCH fecha a rachadura, balão '...') · CTA BUG x LIMPO.
Base: cena_jogo_do_ano.py (zonas + corte seco). Uso: blender -b --factory-startup -P cena_gta6_glitch.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(2911)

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


def calendario(nome, loc, s=1.0, cor=VERMELHO):
    x, y, z = loc
    b = caixa(nome, (x, y, z), (1.2 * s, 0.12 * s, 1.3 * s), BRANCO); liso(b)
    caixa(_id("topoCal"), (x, y - 0.02, z + 0.55 * s), (1.22 * s, 0.14 * s, 0.3 * s), cor)
    for i in range(3):
        for j in range(3):
            caixa(_id("diaCal"), (x + (i - 1) * 0.32 * s, y - 0.07 * s, z + (0.12 - j * 0.28) * s), (0.2 * s, 0.01 * s, 0.16 * s), (0.75, 0.77, 0.82, 1), unico="diaCal")
    return b


# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca)
TOKEN_CORES = [(0.20, 0.55, 1.0, 1), (0.95, 0.30, 0.25, 1), (0.25, 0.80, 0.45, 1), (1.0, 0.75, 0.15, 1),
               (0.65, 0.40, 0.95, 1), (1.0, 0.50, 0.75, 1), (0.25, 0.85, 0.90, 1), (1.0, 0.55, 0.20, 1)]
def escurecer(c, k=0.6): return (c[0] * k, c[1] * k, c[2] * k, 1)

def ficha(nome, loc, cor, s=1.0, listras=False):
    """'Time' genérico: disco em pé virado para a câmera, aro branco e miolo mais escuro (sem logo)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("disco"), (0, 0, 0), 0.5, 0.18, cor, seg=28); filho(v, d); d.location = (0, 0, 0); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("aro"), (0, 0, 0), 0.5, 0.05, BRANCO, seg=28, unico="aroFicha"); filho(v, a); a.location = (0, -0.02, 0); a.rotation_euler = (math.radians(90), 0, 0)
    m = cilindro(_id("miolo"), (0, 0, 0), 0.24, 0.08, escurecer(cor) if not listras else BRANCO, seg=20); filho(v, m); m.location = (0, -0.1, 0); m.rotation_euler = (math.radians(90), 0, 0)
    if listras:
        for k, dz in enumerate((-0.3, -0.1, 0.1, 0.3)):
            l = caixa(_id("listraZ"), (0, 0, 0), (0.9 - abs(dz) * 1.2, 0.02, 0.08), ESCURO, unico="listraZebra"); filho(v, l); l.location = (0, -0.11, dz)
    return v

def mover(ob, t0, t1, p1, p0=None):
    if p0 is not None: key(ob, "location", t0, p0)
    else: ob.keyframe_insert("location", frame=f(t0))
    key(ob, "location", t1, p1)

def luz(nome, loc, cor_off, r=0.17):
    e = esfera(nome, loc, r, cor_off, sub=2, unico=nome); liso(e)
    m = e.data.materials[0]; cor_key(m, 0, cor_off, "CONSTANT")
    return e, m

def osso(nome, a, b, r, cor, unico):
    a = Vector(a); b = Vector(b); d = b - a
    c = cilindro(nome, tuple((a + b) / 2), r, d.length, cor, seg=8, unico=unico)
    c.rotation_mode = "QUATERNION"; c.rotation_quaternion = d.to_track_quat("Z", "Y")
    return c

def trofeu(nome, loc, s=1.0):
    x, y, z = loc
    b = caixa(nome, (x, y, z), (0.7, 0.5, 0.25), (0.30, 0.20, 0.12, 1)); liso(b); b.scale = (s, s, s)
    h = cilindro(_id("haste"), (0, 0, 0), 0.08, 0.45, OURO, seg=12); filho(b, h); h.location = (0, 0, 0.35 / 1)
    c = cilindro(_id("taca"), (0, 0, 0), 0.18, 0.6, OURO, seg=20, r2=0.45); filho(b, c); c.location = (0, 0, 0.85); liso(c)
    for sx in (-1, 1):
        a = anel(_id("alcaT"), (0, 0, 0), 0.17, 0.04, OURO, seg=16, unico="alcaT"); filho(b, a); a.location = (sx * 0.45, 0, 0.9); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(OURO))
    return b

def tile_mapa(nome, loc, s=1.0, cores=((0.45, 0.75, 0.35, 1), (0.95, 0.82, 0.55, 1))):
    """Quadro de 'mapa' genérico: moldura escura com blocos coloridos (nada de mapa real de jogo)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    fr = caixa(_id("molduraM"), (0, 0, 0), (1.5, 0.1, 1.5), ESCURO); filho(v, fr); fr.location = (0, 0, 0)
    for i in range(3):
        for j in range(3):
            c = caixa(_id("blocoM"), (0, 0, 0), (0.42, 0.06, 0.42), cores[(i + j) % 2], unico=f"blocoM{(i + j) % 2}"); filho(v, c); c.location = ((i - 1) * 0.45, -0.06, (j - 1) * 0.45)
    return v

def degrau(nome, x, y, topo, larg=1.3, cor=AZUL):
    d = caixa(nome, (x, y, topo / 2), (larg, 1.2, topo), cor); liso(d); return d


# ---------------------------------------------------------------- modelos desta cena (genéricos)
def caixa_jogo(nome, loc, cor, s=1.0):
    """Estojo de jogo genérico: caixa fina colorida com faixa branca e '?' (sem capa/arte real)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("estojo"), (0, 0, 0), (0.75, 0.12, 1.0), cor); filho(v, b); b.location = (0, 0, 0); liso(b)
    fx = caixa(_id("faixaJ"), (0, 0, 0), (0.77, 0.13, 0.16), BRANCO, unico="faixaJ"); filho(v, fx); fx.location = (0, -0.005, 0.36)
    q = texto3d(_id("qJ"), "?", (0, 0, 0), 0.5, BRANCO, 0.04); filho(v, q); q.location = (0, -0.09, -0.08)
    return v

def cal(nome, loc, dia, mes, s=1.0, cor=VERMELHO):
    """Calendário de mesa com o dia escrito (texto 3D)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("calB"), (0, 0, 0), (1.2, 0.12, 1.3), BRANCO); filho(v, b); b.location = (0, 0, 0); liso(b)
    t = caixa(_id("calT"), (0, 0, 0), (1.22, 0.14, 0.34), cor); filho(v, t); t.location = (0, -0.02, 0.5)
    m = texto3d(_id("calM"), mes, (0, 0, 0), 0.26, BRANCO, 0.03); filho(v, m); m.location = (0, -0.12, 0.5)
    d = texto3d(_id("calD"), dia, (0, 0, 0), 0.62, ESCURO, 0.05); filho(v, d); d.location = (0, -0.1, -0.12)
    return v

def taca(nome, loc, s=1.0):
    """Taça genérica com estrela no topo (não é a estatueta de nenhum prêmio real)."""
    v = trofeu(nome, loc, s)
    st = esfera(_id("estrelaT"), (0, 0, 0), 0.16, AMARELO, sub=1); filho(v, st); st.location = (0, 0, 1.45); BRILHO.append(st.data.materials[0])
    return v

def medalha(nome, loc, s=1.0, cor=OURO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    fita = caixa(_id("fitaM"), (0, 0, 0), (0.22, 0.04, 0.4), AZUL, unico="fitaM"); filho(v, fita); fita.location = (0, 0.04, 0.32)
    d = cilindro(_id("discoM"), (0, 0, 0), 0.25, 0.07, cor, seg=24); filho(v, d); d.location = (0, 0, 0); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    BRILHO.append(d.data.materials[0])
    return v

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

# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca)
CINZA_B = (0.46, 0.48, 0.52, 1); CINZA_E = (0.28, 0.29, 0.33, 1); TELA = (0.10, 0.16, 0.30, 1)
def bolsa(nome, loc, s=1.0):
    """Bolsa de lona cinza genérica com '$' branco (sem marca)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("bolsaC"), (0, 0, 0), (0.95, 0.55, 0.55), CINZA_B, unico="bolsaC"); filho(v, c); c.location = (0, 0, 0); liso(c)
    z = caixa(_id("ziper"), (0, 0, 0), (0.97, 0.10, 0.05), CINZA_E, unico="ziper"); filho(v, z); z.location = (0, 0, 0.29)
    for sx in (-0.2, 0.2):
        a = anel(_id("alca"), (0, 0, 0), 0.16, 0.04, CINZA_E, seg=16, unico="alca"); filho(v, a); a.location = (sx, 0, 0.36); a.rotation_euler = (math.radians(90), 0, math.radians(90))
    d = texto3d(_id("cifrao"), "$", (0, 0, 0), 0.42, BRANCO, 0.04); filho(v, d); d.location = (0, -0.3, -0.02)
    return v

def painel(nome, x, z, rotulo, cor_rot=BRANCO, y=1.85, w=1.5):
    p = caixa(nome, (x, y, z), (w, 0.12, 1.0), ESCURO); liso(p)
    tl = caixa(_id("tela"), (0, 0, 0), (w - 0.12, 0.02, 0.86), TELA, unico="telaP"); filho(p, tl); tl.location = (0, -0.07, 0)
    r = texto3d(_id("rot"), rotulo, (x, y - 0.1, z + 0.72), 0.28, cor_rot, 0.08)
    return p, r

def valores(x, z, seq, y=1.7, s=0.34):
    """seq: [(t_ini, t_fim|None, texto, cor)] — um texto 3D por janela, nasce com pop."""
    obs = []
    for ti, tf, tx, cor in seq:
        o = texto3d(_id("val"), tx, (x, y, z - 0.08), s, cor, 0.06); visivel(o, ti, tf); pop(o, ti, 1.0); obs.append(o)
    return obs

def inseto(nome, loc, s=1.0):
    """'Bug' de desenho: besouro verde genérico."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("bugC"), (0, 0, 0), 0.32, (0.25, 0.75, 0.30, 1), sub=3, unico="bugC"); filho(v, b); b.location = (0, 0, 0); b.scale = (1.0, 0.7, 1.25); liso(b)
    h = esfera(_id("bugH"), (0, 0, 0), 0.17, ESCURO, sub=2, unico="bugH"); filho(v, h); h.location = (0, -0.05, 0.43); liso(h)
    for sx in (-1, 1):
        for k, dz in enumerate((-0.2, 0.0, 0.2)):
            p = osso(_id("bugP"), (0, 0, 0), (sx * 0.28, 0, -0.1 - abs(dz) * 0.3), 0.03, ESCURO, "bugP"); filho(v, p); p.location = (sx * 0.3, 0, dz) 
        an = osso(_id("bugA"), (0, 0, 0), (sx * 0.12, 0, 0.28), 0.025, ESCURO, "bugP"); filho(v, an); an.location = (sx * 0.1, -0.05, 0.62)
    for sx in (-0.08, 0.08):
        o = esfera(_id("bugO"), (0, 0, 0), 0.05, BRANCO, sub=1, unico="bugO"); filho(v, o); o.location = (sx, -0.18, 0.47)
    return v

def chave_fenda(nome, loc, s=1.0):
    """Chave de fenda gigante, ponta para baixo, com 'PATCH' no cabo."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    g = vazio(_id("giro")); filho(v, g); g.location = (0, 0, 0)      # só a ferramenta gira; o texto fica de frente
    cb = cilindro(_id("cabo"), (0, 0, 0), 0.24, 0.95, VERMELHO, seg=16); filho(g, cb); cb.location = (0, 0, 0.9); liso(cb)
    an = cilindro(_id("caboA"), (0, 0, 0), 0.255, 0.12, AMARELO, seg=16); filho(g, an); an.location = (0, 0, 0.55)
    hs = cilindro(_id("haste"), (0, 0, 0), 0.07, 1.2, PRATA, seg=12); filho(g, hs); hs.location = (0, 0, -0.15)
    pt = caixa(_id("ponta"), (0, 0, 0), (0.22, 0.05, 0.22), PRATA); filho(g, pt); pt.location = (0, 0, -0.8)
    tx = texto3d(_id("patch"), "PATCH", (0, 0, 0), 0.2, AMARELO, 0.04); filho(v, tx); tx.location = (0, -0.32, 0.95)
    return v, g

def rachadura(nome, x, z, y=1.68):
    v = vazio(nome, (x, y, z))
    pts = [(-0.55, 0.3), (-0.2, 0.05), (0.05, 0.25), (0.3, -0.1), (0.6, 0.1)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        o = osso(_id("rach"), (a, 0, b), (c, 0, d), 0.04, VERMELHO, "rach"); filho(v, o); o.location = ((a + c) / 2, 0, (b + d) / 2)
    BRILHO.append(mat(VERMELHO, "rach"))
    return v

def moeda(nome, loc, s=1.0):
    m = cilindro(nome, loc, 0.2 * s, 0.06 * s, OURO, seg=20, unico="moeda"); m.rotation_euler = (math.radians(90), 0, 0); liso(m)
    return m

def relogio(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("relD"), (0, 0, 0), 0.5, 0.1, BRANCO, seg=28); filho(v, d); d.location = (0, 0, 0); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("relA"), (0, 0, 0), 0.5, 0.05, VERMELHO, seg=28); filho(v, a); a.location = (0, -0.03, 0); a.rotation_euler = (math.radians(90), 0, 0)
    pv = vazio(_id("relPv")); filho(v, pv); pv.location = (0, -0.08, 0)
    p1 = caixa(_id("relP"), (0, 0, 0), (0.05, 0.03, 0.38), ESCURO); filho(pv, p1); p1.location = (0, 0, 0.17)
    p2 = caixa(_id("relP2"), (0, 0, 0), (0.06, 0.03, 0.25), ESCURO); filho(v, p2); p2.location = (0.1, -0.08, 0.0); p2.rotation_euler = (0, math.radians(70), 0)
    return v, pv

def balao(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("balB"), (0, 0, 0), (1.4, 0.15, 0.8), BRANCO); filho(v, b); b.location = (0, 0, 0); liso(b)
    r = caixa(_id("balR"), (0, 0, 0), (0.25, 0.14, 0.25), BRANCO); filho(v, r); r.location = (-0.35, 0, -0.42); r.rotation_euler = (0, math.radians(45), 0)
    for k in range(3):
        p = esfera(_id("balP"), (0, 0, 0), 0.09, ESCURO, sub=2, unico="balP"); filho(v, p); p.location = (-0.35 + 0.35 * k, -0.1, 0)
    return v

import cartoon as _ct
from cartoon import PELE
_ct.PLANOS["geral"] = (7.4, 1.2, 0.3)
cam, alvo, cam_key, plano = camera_cartoon(24)
PX = 0.85
CAPA = 1.3
MAO = lambda X: (X - 0.05, 0.6, 1.15)      # bolsa 'na mão' do Pixel
CHAO = lambda X: (X + 1.0, 0.9, 0.3)       # bolsa no chão

# =====================================================================
# ZONA A (x = 0) — gancho: bolsa cai e volta; placar $10 MIL -> $20 MIL + seta; '?'. CTA (bloco 7): BUG x LIMPO
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.30, 0.32, 0.55, 1), (0.22, 0.24, 0.44, 1), (0.55, 0.38, 0.85, 1))
tso = T(0, "soltar"); tpe = T(0, "pegar"); tsu = T(0, "subir"); tre = T(0, "repetição"); tco = T(0, "Como")
bA = bolsa("bolsaA", MAO(X), 1.0)
mover(bA, max(CAPA, tso) - 0.05, max(CAPA, tso) + 0.35, CHAO(X), MAO(X))
mover(bA, max(tpe, CAPA + 0.6) - 0.05, max(tpe, CAPA + 0.6) + 0.35, MAO(X))
mover(bA, tsu - 0.3, tsu, CHAO(X)); mover(bA, tre - 0.4, tre - 0.1, MAO(X))
pA, rA = painel("painelA", X + 1.1, 3.4, "BOLSA")
for o in (pA, rA): visivel(o, CAPA, t1 + 0.3); pop(o, CAPA, 1.0)
valores(X + 1.1, 3.4, [(CAPA, tsu, "$10 MIL", BRANCO), (tsu, t1 + 0.3, "$20 MIL", VERDE)])
sA = seta3d("setaA", 1.2, VERDE); sA.location = (X + 2.15, 1.6, 3.0); visivel(sA, tre - 0.1, t1 + 0.3); pop(sA, tre - 0.1, 0.5)
iqA = interroga("iqA", (X + 1.1, 1.3, 4.5), 0.45, AMARELO); visivel(iqA, tco - 0.1, t1 + 0.3); pop(iqA, tco - 0.1, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tbu = T(7, "bug", 1); tli = T(7, "limpo")
iqC = interroga("iqC", (X + 1.1, 1.3, 4.2), 0.5, AMARELO); visivel(iqC, t7 - 0.3, tbu - 0.3); pop(iqC, t7 - 0.1, 1.0)
inC = inseto("bugCTA", (X + 0.4, 1.2, 3.6), 1.1); visivel(inC, tbu - 0.3); pop(inC, tbu - 0.3, 1.1)
lbC = texto3d("lBug", "BUG", (X + 0.4, 1.2, 4.5), 0.4, VERDE, 0.1); visivel(lbC, tbu - 0.3); pop(lbC, tbu - 0.3, 1.0)
ckC = check("ckCTA", (X + 1.9, 1.1, 3.6), 1.0); visivel(ckC, tli - 0.3); pop(ckC, tli - 0.3, 1.0)
llC = texto3d("lLimpo", "LIMPO", (X + 1.9, 1.2, 4.5), 0.4, CIANO, 0.1); visivel(llC, tli - 0.3); pop(llC, tli - 0.3, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
espanto(px, tsu - 0.1, 1.3); pensar(px, tco, 1.5)
acenar(px, t7 + 0.1, 1.2); apontar(px, tbu - 0.2, 1.1, "D", 70); apontar(px, tli - 0.2, 1.1, "D", 40)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tsu - 0.2, (CX + 0.05, 1.8), "geral", altura=2.35); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.3)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — relatos: cartões VICE / COMICBOOK; +1 MILHÃO; moedas; relógio gira; DINHEIRO DO JOGO (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.25, 0.30, 0.55, 1))
tvi = T(1, "Vice"); tcb = T(1, "ComicBook"); tmi = T(1, "milhão"); tpo = T(1, "poucos"); tmn = T(1, "minutos"); tdj = T(1, "Dinheiro"); tna = T(1, "não"); tve = T(1, "verdade")
for k, (nm, tt) in enumerate((("VICE", tvi), ("COMICBOOK", tcb))):
    cx = X + 0.45 + 1.3 * k
    c = caixa(_id("cartao"), (cx, 1.8, 3.9), (1.2, 0.08, 0.75), BRANCO); liso(c)
    for j in range(2): filho(c, caixa(_id("linhaC"), (0, -0.05, -0.12 - 0.18 * j), (0.9, 0.02, 0.06), CINZA, unico="linhaC")); 
    for ch in c.children: ch.location = (0, -0.05, ch.location.z)
    tx = texto3d(_id("site"), nm, (cx, 1.7, 4.1), 0.2 if k else 0.26, VERMELHO if k == 0 else AZUL, 0.05)
    for o in (c, tx): visivel(o, t0 - 0.3, tmi - 0.1); pop(o, tt - 0.15, 1.0)
t1m = texto3d("t1mi", "+1 MILHÃO", (X + 1.1, 1.3, 4.25), 0.5, AMARELO, 0.14); visivel(t1m, tmi - 0.15, tdj - 0.1); pop(t1m, tmi - 0.15, 1.0)
for k in range(9):
    mo = moeda(_id("moB"), (X + 0.3 + 0.18 * (k % 3), 1.5, 1.45 + 0.14 * (k // 3) + 0.0), 1.2)
    visivel(mo, tmi - 0.1 + 0.05 * k, tdj - 0.1); pop(mo, tmi - 0.1 + 0.05 * k, 1.0)
rl, pv = relogio("relB", (X + 1.85, 1.6, 2.2), 1.1); visivel(rl, tpo - 0.2, tdj - 0.1); pop(rl, tpo - 0.2, 1.1)
key(pv, "rotation_euler", tpo, (0, 0, 0)); key(pv, "rotation_euler", tmn + 0.6, (0, math.radians(720), 0))
tdjo = texto3d("tDJ", "DINHEIRO DO JOGO", (X + 1.1, 1.3, 4.25), 0.34, VERDE, 0.1); visivel(tdjo, tdj - 0.1, t1 + 0.3); pop(tdjo, tdj - 0.1, 1.0)
bB = bolsa("bolsaB", (X + 1.1, 1.4, 2.6), 1.3); visivel(bB, tdj - 0.1, t1 + 0.3); pop(bB, tdj - 0.1, 1.3)
nota = caixa("notaReal", (X + 1.1, 1.3, 1.5), (0.9, 0.05, 0.45), (0.55, 0.80, 0.55, 1)); visivel(nota, tna - 0.15, t1 + 0.3); pop(nota, tna - 0.15, 1.0)
xn = xis("xNota", (X + 1.1, 1.2, 1.5), 0.8); visivel(xn, tve - 0.2, t1 + 0.3); pop(xn, tve - 0.2, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, tvi - 0.2, 1.3, "D", 60); espanto(pxB, tmi - 0.1, 1.2); pensar(pxB, tpo, 1.3); apontar(pxB, tna - 0.2, 1.2, "D", 30)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(tmi - 0.15, (CX + 0.05, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — dois lugares: placares BOLSO e CHÃO; código trancado com '?'; DUPE (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tan = T(2, "anota"); tdo = T(2, "dois"); tbo = T(2, "bolso"); tch = T(2, "chão"); tni = T(2, "Ninguém"); tcd = T(2, "código"); tdu = T(2, "dupe"); tas = T(2, "assim")
p1, r1 = painel("pBolsoC", X + 0.35, 3.45, "BOLSO", AMARELO); p2, r2 = painel("pChaoC", X + 1.95, 3.45, "CHÃO", CIANO)
for o in (p1, r1): visivel(o, t0 - 0.3); pop(o, tbo - 0.15, 1.0)
for o in (p2, r2): visivel(o, t0 - 0.3); pop(o, tch - 0.15, 1.0)
valores(X + 0.35, 3.45, [(tbo, None, "$10 MIL", BRANCO)]); valores(X + 1.95, 3.45, [(tch, None, "$0", BRANCO)])
t2l = texto3d("t2lug", "2 LUGARES", (X + 1.15, 1.3, 4.55), 0.32, AMARELO, 0.1); visivel(t2l, tdo - 0.15, tdu - 0.2); pop(t2l, tdo - 0.15, 1.0)
bC = bolsa("bolsaC", (X + 1.15, 1.2, 1.7), 1.0); visivel(bC, t0 - 0.3); pop(bC, tan - 0.1, 1.0)
cofre = caixa("cofreC", (X + 1.15, 1.6, 2.4), (1.0, 0.6, 0.7), CINZA); liso(cofre); visivel(cofre, tni - 0.2); pop(cofre, tni - 0.2, 1.0)
key(bC, "location", tni - 0.25, (X + 1.15, 1.2, 1.7)); key(bC, "location", tni + 0.1, (X + 2.4, 0.9, 0.3))
tcod = texto3d("tCod", "</>", (X + 1.15, 1.25, 2.45), 0.32, VERDE, 0.06); visivel(tcod, tni - 0.2); pop(tcod, tni - 0.2, 1.0)
cadC = caixa("cadC", (X + 1.6, 1.2, 2.05), (0.36, 0.12, 0.3), OURO); liso(cadC); visivel(cadC, tcd - 0.15); pop(cadC, tcd - 0.15, 1.0)
iqC2 = interroga("iqC2", (X + 0.65, 1.2, 2.3), 0.35, AMARELO); visivel(iqC2, tcd); pop(iqC2, tcd, 1.0)
tDu = texto3d("tDupe", "DUPE", (X + 1.15, 1.3, 4.55), 0.42, VERMELHO, 0.12); visivel(tDu, tdu - 0.15); pop(tDu, tdu - 0.15, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
pensar(pxC, t0 + 0.05, 1.3); apontar(pxC, tbo - 0.2, 1.0, "D", 70); apontar(pxC, tch - 0.2, 1.0, "D", 50); espanto(pxC, tcd - 0.1, 1.2); apontar(pxC, tdu - 0.2, 1.2, "D", 80)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tni - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — o certo: soltar = -10 MIL no BOLSO e +10 MIL no CHÃO; seta TRANSFERÊNCIA (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.30, 0.36, 0.72, 1))
tsl = T(3, "solta"); tdu2 = T(3, "duas"); tti = T(3, "Tirar"); tcl = T(3, "colocar"); ttr = T(3, "transferência")
p1, r1 = painel("pBolsoD", X + 0.35, 3.45, "BOLSO", AMARELO); p2, r2 = painel("pChaoD", X + 1.95, 3.45, "CHÃO", CIANO)
valores(X + 0.35, 3.45, [(t0 - 0.3, tti + 0.3, "$10 MIL", BRANCO), (tti + 0.3, None, "$0", BRANCO)])
valores(X + 1.95, 3.45, [(t0 - 0.3, tcl + 0.3, "$0", BRANCO), (tcl + 0.3, None, "$10 MIL", BRANCO)])
m1 = texto3d("menosD", "-10 MIL", (X + 0.35, 1.5, 2.55), 0.32, VERMELHO, 0.1); visivel(m1, tti - 0.1); pop(m1, tti - 0.1, 1.0)
m2 = texto3d("maisD", "+10 MIL", (X + 1.95, 1.5, 2.55), 0.32, VERDE, 0.1); visivel(m2, tcl - 0.1); pop(m2, tcl - 0.1, 1.0)
sD = seta3d("setaD", 1.0, AMARELO); sD.location = (X + 0.85, 1.6, 3.45); sD.rotation_euler = (0, math.radians(90), 0); visivel(sD, ttr - 0.2); pop(sD, ttr - 0.2, 0.45)
tTr = texto3d("tTransf", "TRANSFERÊNCIA", (X + 1.15, 1.3, 4.55), 0.3, AMARELO, 0.1); visivel(tTr, ttr - 0.15); pop(tTr, ttr - 0.15, 1.0)
t2c = texto3d("t2contas", "2 CONTAS", (X + 1.15, 1.3, 4.55), 0.32, BRANCO, 0.1); visivel(t2c, tdu2 - 0.15, ttr - 0.15); pop(t2c, tdu2 - 0.15, 1.0)
bD = bolsa("bolsaD", MAO(X), 1.0); mover(bD, tsl - 0.05, tsl + 0.4, CHAO(X), MAO(X))
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
pensar(pxD, tdu2 - 0.2, 1.2); apontar(pxD, tti - 0.2, 1.0, "D", 70); apontar(pxD, tcl - 0.2, 1.0, "D", 45); comemorar(pxD, ttr, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tti - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — o bug: inseto aparece, o '-10 MIL' leva um X; chão ganha; ao pegar, soma: $20 MIL (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tbg = T(4, "bug"); tpu = T(4, "pula"); tga = T(4, "ganha"); tpd = T(4, "perde"); tpg = T(4, "pega"); tsm = T(4, "somado"); tdz = T(4, "dez"); tvt = T(4, "vinte")
p1, r1 = painel("pBolsoE", X + 0.35, 3.45, "BOLSO", AMARELO); p2, r2 = painel("pChaoE", X + 1.95, 3.45, "CHÃO", CIANO)
valores(X + 0.35, 3.45, [(t0 - 0.3, tsm, "$10 MIL", BRANCO), (tsm, None, "$20 MIL", AMARELO)])
valores(X + 1.95, 3.45, [(t0 - 0.3, tga, "$0", BRANCO), (tga, tsm, "$10 MIL", BRANCO), (tsm, None, "$0", BRANCO)])
inE = inseto("bugE", (X + 1.15, 1.2, 4.45), 0.8); visivel(inE, tbg - 0.15, tga - 0.1); pop(inE, tbg - 0.15, 0.8)
m1 = texto3d("menosE", "-10 MIL", (X + 0.35, 1.5, 2.55), 0.32, VERMELHO, 0.1); visivel(m1, t0 - 0.3, tsm - 0.2); pop(m1, t0, 1.0)
xE = xis("xMenos", (X + 0.35, 1.35, 2.55), 1.1); visivel(xE, tpu - 0.05, tsm - 0.2); pop(xE, tpu - 0.05, 1.0)
m2 = texto3d("maisE", "+10 MIL", (X + 1.95, 1.5, 2.55), 0.32, VERDE, 0.1); visivel(m2, tga - 0.1, tsm - 0.2); pop(m2, tga - 0.1, 1.0)
tnp = texto3d("tNaoPerde", "NÃO PERDE!", (X + 1.15, 1.3, 4.55), 0.34, VERMELHO, 0.1); visivel(tnp, tpd - 0.15, tsm - 0.2); pop(tnp, tpd - 0.15, 1.0)
sE = seta3d("setaE", 1.0, VERDE); sE.location = (X + 1.6, 1.6, 3.45); sE.rotation_euler = (0, math.radians(-90), 0); visivel(sE, tsm - 0.2, tdz); pop(sE, tsm - 0.2, 0.45)
t20 = texto3d("t20", "10 + 10 = 20 MIL", (X + 1.15, 1.3, 4.55), 0.3, AMARELO, 0.1); visivel(t20, tdz - 0.15); pop(t20, tdz - 0.15, 1.0)
bE = bolsa("bolsaE", MAO(X), 1.0); mover(bE, tga - 0.3, tga + 0.1, CHAO(X), MAO(X)); mover(bE, tpg - 0.05, tpg + 0.35, MAO(X))
for k in range(6):
    mo = moeda(_id("moE"), (X + 0.0 + 0.28 * k, 1.4, 2.0 + 0.15 * (k % 2)), 1.1); visivel(mo, tvt - 0.1 + 0.05 * k); pop(mo, tvt - 0.1 + 0.05 * k, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
espanto(pxE, tbg - 0.05, 1.2); apontar(pxE, tpu - 0.2, 1.1, "D", 50); pensar(pxE, tpd, 1.2); comemorar(pxE, tvt - 0.1, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tpg - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — repete: bolsa sobe e desce, seta cresce, moedas surgem do nada; SEM MISSÃO (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.95, 0.75, 0.40, 1))
trp = T(5, "Repete"); tsb = T(5, "sobe"); tcr = T(5, "criado"); tnd = T(5, "nada"); tms = T(5, "missão")
pF, rF = painel("pBolsoF", X + 0.35, 3.45, "BOLSO", AMARELO)
valores(X + 0.35, 3.45, [(t0 - 0.3, tsb, "$20 MIL", AMARELO), (tsb, None, "$$$", VERDE)])
sF = seta3d("setaF", 1.6, VERDE); sF.location = (X + 1.55, 1.7, 2.3); visivel(sF, tsb - 0.2)
sF.scale = (0.3, 0.3, 0.05); sF.keyframe_insert("scale", frame=f(tsb - 0.2)); sF.scale = (0.45, 0.45, 0.8); sF.keyframe_insert("scale", frame=f(tsb + 0.6))
bF = bolsa("bolsaF", MAO(X), 1.0)
tt = t0
while tt < tsb + 0.2:
    mover(bF, tt, tt + 0.2, CHAO(X)); mover(bF, tt + 0.25, tt + 0.45, MAO(X)); tt += 0.55
for k in range(10):
    mo = moeda(_id("moF"), (X + 0.9 + 0.3 * (k % 5), 1.3, 1.6 + 0.35 * (k // 5)), 1.1)
    visivel(mo, tcr - 0.1 + 0.06 * k); pop(mo, tcr - 0.1 + 0.06 * k, 1.0)
tDn = texto3d("tDoNada", "DO NADA", (X + 1.15, 1.3, 4.55), 0.38, AMARELO, 0.1); visivel(tDn, tnd - 0.15, tms - 0.15); pop(tDn, tnd - 0.15, 1.0)
tSm = texto3d("tSemMissao", "SEM MISSÃO", (X + 1.15, 1.3, 4.55), 0.36, VERMELHO, 0.1); visivel(tSm, tms - 0.15); pop(tSm, tms - 0.15, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
comemorar(pxF, tsb - 0.1, 1.2); espanto(pxF, tcr, 1.1); apontar(pxF, tms - 0.2, 1.0, "D", 60)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA G (x = 240) — por que corrigem: balança da economia pende; etiquetas $1 (tudo barato);
# chave de fenda PATCH fecha a rachadura do placar; balão '...' (Rockstar não comentou) (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[6]; X = 240; CX = X + 0.9
sala("G", X, (0.40, 0.42, 0.62, 1), (0.28, 0.30, 0.48, 1), (0.85, 0.35, 0.45, 1))
tcg = T(6, "corrigir"); tin = T(6, "infinito"); tde = T(6, "desequilibra"); tec = T(6, "economia"); tba = T(6, "barato"); tgr = T(6, "graça"); tsme = T(6, "some")
tat = T(6, "Até"); tro = T(6, "Rockstar"); tcm = T(6, "comentou")
pG, rG = painel("pBolsoG", X + 1.85, 3.45, "BOLSO", AMARELO)
valores(X + 1.85, 3.45, [(t0 - 0.3, None, "$$$", VERDE)])
rc = rachadura("rachG", X + 1.85, 3.3); visivel(rc, t0 - 0.3, tsme + 0.1); pop(rc, t0, 1.0)
ckG = check("ckG", (X + 2.45, 1.6, 2.75), 0.6); visivel(ckG, tsme + 0.1); pop(ckG, tsme + 0.1, 0.6)
# balança
base = cilindro("baseBal", (X + 0.3, 1.6, 1.0), 0.3, 2.0, CINZA, seg=12, r2=0.08); liso(base)
piv = vazio("pivBal", (X + 0.3, 1.6, 2.05))
viga = caixa("vigaBal", (0, 0, 0), (2.0, 0.12, 0.1), PRATA); filho(piv, viga); viga.location = (0, 0, 0)
for sx in (-1, 1):
    pr = caixa(_id("prato"), (0, 0, 0), (0.7, 0.45, 0.12), OURO if sx < 0 else PRATA, unico=f"prato{sx}"); filho(piv, pr); pr.location = (sx * 0.9, 0, -0.35)
    fi = caixa(_id("fio"), (0, 0, 0), (0.03, 0.03, 0.35), ESCURO, unico="fio"); filho(piv, fi); fi.location = (sx * 0.9, 0, -0.17)
mos = []
for k in range(5):
    mo = moeda(_id("moG"), (0, 0, 0), 1.0); filho(piv, mo); mo.location = (-0.9 + 0.12 * (k % 3) - 0.12, -0.05, -0.22 + 0.12 * (k // 3)); mos.append(mo)
    visivel(mo, tin - 0.1 + 0.05 * k, tat - 0.2)
key(piv, "rotation_euler", tde - 0.1, (0, 0, 0)); key(piv, "rotation_euler", tde + 0.4, (0, math.radians(-22), 0))
for o in [base, piv] + list(piv.children): visivel(o, t0 - 0.3, tat - 0.2)
tEc = texto3d("tEcon", "ECONOMIA", (X + 0.3, 1.3, 3.0), 0.26, BRANCO, 0.08); visivel(tEc, tec - 0.15, tat - 0.2); pop(tEc, tec - 0.15, 1.0)
for k in range(3):
    et = caixa(_id("etiq"), (X - 0.05 + 0.45 * k, 1.3, 3.55), (0.38, 0.05, 0.26), AMARELO, unico="etiq")
    tx = texto3d(_id("p1"), "$1", (X - 0.05 + 0.45 * k, 1.25, 3.55), 0.17, ESCURO, 0.03)
    for o in (et, tx): visivel(o, tba - 0.15 + 0.08 * k, tat - 0.2); pop(o, tba - 0.15 + 0.08 * k, 1.0)
cf, cfg = chave_fenda("chaveG", (X + 1.85, 1.45, 5.6), 1.0); visivel(cf, tgr - 0.5)
mover(cf, tgr - 0.5, tgr + 0.1, (X + 1.85, 1.45, 4.35), (X + 1.85, 1.45, 5.6))
key(cfg, "rotation_euler", tgr + 0.1, (0, 0, 0)); key(cfg, "rotation_euler", tsme + 0.1, (0, 0, math.radians(540)))
mover(cf, tsme + 0.1, tsme + 0.6, (X + 1.85, 1.45, 6.0)); key(cf, "location", tat - 0.2, (X + 1.85, 1.45, 6.0))
tCo = texto3d("tCorr", "CORRIGIR?", (X + 0.6, 1.3, 4.55), 0.34, AMARELO, 0.1); visivel(tCo, tcg - 0.15, tgr - 0.6); pop(tCo, tcg - 0.15, 1.0)
blG = balao("balaoG", (X + 0.4, 1.3, 2.9), 1.1); visivel(blG, tro - 0.2); pop(blG, tro - 0.2, 1.1)
tSc = texto3d("tSemCom", "SEM COMENTÁRIO", (X + 0.6, 1.3, 4.55), 0.3, BRANCO, 0.1); visivel(tSc, tcm - 0.15); pop(tSc, tcm - 0.15, 1.0)
pxG = pixel("pixelG", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxG["raiz"], 16); respirar(pxG, t0 - 0.3, t1 + 0.3)
pensar(pxG, t0 + 0.05, 1.3); espanto(pxG, tde - 0.1, 1.1); apontar(pxG, tgr - 0.2, 1.3, "D", 70); pensar(pxG, tro - 0.1, 1.4)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(tgr - 0.3, (CX + 0.1, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.1, 1.8), "geral", altura=2.4)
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
    scn.render.filepath = os.path.join(saida, "f_")
    scn.render.use_overwrite = False   # retomada: quadros já prontos são pulados
    bpy.ops.render.render(animation=True)
else:
    print("FRAMES", scn.frame_end)


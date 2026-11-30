"""Série 2 — 'Como um jogo chegou ao nº 1 da Billboard?' (trilha do GTA 6, 1ª trilha de game no topo da Billboard 200:
165 mil unidades = 85 mil vendas + 78 mil de streaming + 2 mil de faixas; 30/11, games A; estilo C cartoon, mascote
Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem capa, logo ou personagem da Rockstar; discos SEM arte): pódio com disco Nº 1 e
placa 26º · balança + caixas VENDA / STREAM / FAIXA = ÁLBUM · registradora + pilha de vinis 85 MIL / 57 MIL VINIL ·
funil de PLAYs que vira disco (80 MI -> 78 MIL, +1.000 = 1) · barras 85 + 78 + 2 = TOTAL 165 MIL · rádio de carro
genérico + console com notas (INÉDITAS, MESMA SEMANA) · jogador vai do console ao fone/celular · CTA JÁ OUVI x NA FILA.
Base: cena_rdr2_recorde.py (helpers, zonas + corte seco; cartoon.py não foi editado).
Uso: blender -b --factory-startup -P cena_gta6_billboard.py -- <pasta> [preview t1,t2 | range a,b]"""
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


def calendario(nome, loc, s=1.0, cor=VERMELHO):
    x, y, z = loc
    b = caixa(nome, (x, y, z), (1.2 * s, 0.12 * s, 1.3 * s), BRANCO); liso(b)
    caixa(_id("topoCal"), (x, y - 0.02, z + 0.55 * s), (1.22 * s, 0.14 * s, 0.3 * s), cor)
    for i in range(3):
        for j in range(3):
            caixa(_id("diaCal"), (x + (i - 1) * 0.32 * s, y - 0.07 * s, z + (0.12 - j * 0.28) * s), (0.2 * s, 0.01 * s, 0.16 * s), (0.75, 0.77, 0.82, 1), unico="diaCal")
    return b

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
def trofeu(nome, loc, s=1.0):
    x, y, z = loc
    b = caixa(nome, (x, y, z), (0.7, 0.5, 0.25), (0.30, 0.20, 0.12, 1)); liso(b); b.scale = (s, s, s)
    h = cilindro(_id("haste"), (0, 0, 0), 0.08, 0.45, OURO, seg=12); filho(b, h); h.location = (0, 0, 0.35 / 1)
    c = cilindro(_id("taca"), (0, 0, 0), 0.18, 0.6, OURO, seg=20, r2=0.45); filho(b, c); c.location = (0, 0, 0.85); liso(c)
    for sx in (-1, 1):
        a = anel(_id("alcaT"), (0, 0, 0), 0.17, 0.04, OURO, seg=16, unico="alcaT"); filho(b, a); a.location = (sx * 0.45, 0, 0.9); a.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(OURO))
    return b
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
from cartoon import PELE
def mover(ob, t0, t1, p1, p0=None):
    if p0 is not None: key(ob, "location", t0, p0)
    else: ob.keyframe_insert("location", frame=f(t0))
    key(ob, "location", t1, p1)


# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca)
PAPELAO = (0.78, 0.58, 0.36, 1); FITA = (0.92, 0.80, 0.55, 1)
def console(nome, loc, s=1.0):
    """Console GENÉRICO (sem marca): torre branca arredondada com faixa azul e base escura."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("consC"), (0, 0, 0), (0.55, 0.5, 1.3), BRANCO, unico="consC"); filho(v, c); c.location = (0, 0, 0); liso(c)
    fx = caixa(_id("consF"), (0, 0, 0), (0.12, 0.52, 1.1), AZUL, unico="consF"); filho(v, fx); fx.location = (0, -0.02, 0)
    b = caixa(_id("consB"), (0, 0, 0), (0.75, 0.6, 0.08), ESCURO, unico="consB"); filho(v, b); b.location = (0, 0, -0.68)
    BRILHO.append(mat(AZUL, "consF"))
    return v

def caixote(nome, loc, s=1.0, cor=PAPELAO):
    """Caixa de papelão com fita e um console desenhado em blocos (sem marca)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cxP"), (0, 0, 0), (0.8, 0.6, 0.8), cor, unico="cxP" + str(cor[0])); filho(v, c); c.location = (0, 0, 0); liso(c)
    f1 = caixa(_id("cxF"), (0, 0, 0), (0.82, 0.62, 0.12), FITA, unico="cxF"); filho(v, f1); f1.location = (0, 0, 0.2)
    d = caixa(_id("cxD"), (0, 0, 0), (0.22, 0.02, 0.4), BRANCO, unico="cxD"); filho(v, d); d.location = (0, -0.31, -0.1)
    d2 = caixa(_id("cxD2"), (0, 0, 0), (0.05, 0.02, 0.36), AZUL, unico="cxD2"); filho(v, d2); d2.location = (0, -0.32, -0.1)
    return v

def pessoa(nome, loc, cor, s=1.0): return fa_(nome, loc, cor, s)

def caminhao_entrega(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    ba = caixa(_id("bau"), (0, 0, 0), (1.6, 0.8, 0.9), BRANCO, unico="bau"); filho(v, ba); ba.location = (-0.3, 0, 0.75); liso(ba)
    fx = caixa(_id("bauF"), (0, 0, 0), (1.62, 0.82, 0.15), AZUL, unico="bauF"); filho(v, fx); fx.location = (-0.3, 0, 0.55)
    cb = caixa(_id("cab"), (0, 0, 0), (0.6, 0.78, 0.7), VERMELHO, unico="cab"); filho(v, cb); cb.location = (0.8, 0, 0.62); liso(cb)
    jn = caixa(_id("jan"), (0, 0, 0), (0.3, 0.8, 0.25), (0.7, 0.9, 1.0, 1), unico="jan"); filho(v, jn); jn.location = (0.92, 0, 0.82)
    for dx in (-0.75, 0.7):
        r = cilindro(_id("roda"), (0, 0, 0), 0.2, 0.84, ESCURO, seg=16, unico="roda"); filho(v, r); r.location = (dx, 0, 0.22); r.rotation_euler = (math.radians(90), 0, 0)
    return v

def predio_rotulo(nome, x, z, w, h, cor, teto, rotulo, cor_rot=BRANCO, y=1.9):
    c = caixa(nome, (x, y, z + h / 2), (w, 0.8, h), cor); liso(c)
    t = caixa(_id("teto"), (x, y - 0.1, z + h + 0.1), (w + 0.25, 1.0, 0.2), teto)
    p = caixa(_id("porta"), (x, y - 0.42, z + 0.45), (0.5, 0.05, 0.9), ESCURO)
    r = texto3d(_id("rotP"), rotulo, (x, y - 0.5, z + h - 0.3), 0.2, cor_rot, 0.06)
    return [c, t, p, r]

def toldo(x, z, w, y=1.4):
    obs = []
    n = 6
    for k in range(n):
        obs.append(caixa(_id("toldo"), (x - w / 2 + w / n * (k + 0.5), y, z), (w / n, 0.5, 0.12), VERMELHO if k % 2 else BRANCO, unico=f"toldo{k % 2}"))
    return obs

def prateleira(nome, x, y, z0, w=2.2, niveis=3, dz=0.85):
    obs = []
    for k in range(niveis):
        obs.append(caixa(_id("prtl"), (x, y, z0 + k * dz), (w, 0.6, 0.08), (0.85, 0.70, 0.45, 1), unico="prtl"))
    for sx in (-1, 1):
        obs.append(caixa(_id("prtlL"), (x + sx * w / 2, y, (z0 + dz * (niveis - 1)) / 2), (0.08, 0.6, z0 + dz * (niveis - 1) + 0.1), (0.55, 0.40, 0.25, 1), unico="prtlL"))
    return obs

def registradora(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = caixa(_id("regB"), (0, 0, 0), (1.0, 0.7, 0.45), CINZA, unico="regB"); filho(v, b); b.location = (0, 0, 0); liso(b)
    tl = caixa(_id("regT"), (0, 0, 0), (0.7, 0.1, 0.45), ESCURO, unico="regT"); filho(v, tl); tl.location = (0, 0.1, 0.5); tl.rotation_euler = (math.radians(-15), 0, 0)
    sc = caixa(_id("regS"), (0, 0, 0), (0.6, 0.02, 0.35), VERDE, unico="regS"); filho(v, sc); sc.location = (0, 0.03, 0.5); sc.rotation_euler = (math.radians(-15), 0, 0)
    BRILHO.append(mat(VERDE, "regS"))
    for i in range(3):
        for j in range(2):
            k = caixa(_id("regK"), (0, 0, 0), (0.16, 0.16, 0.05), BRANCO, unico="regK"); filho(v, k); k.location = (-0.25 + 0.25 * i, -0.15 - 0.15 * j, 0.24)
    return v

def lupa(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    a = anel(_id("lupaA"), (0, 0, 0), 0.45, 0.07, ESCURO, seg=28, unico="lupaA"); filho(v, a); a.location = (0, 0, 0); a.rotation_euler = (math.radians(90), 0, 0)
    vd = cilindro(_id("lupaV"), (0, 0, 0), 0.42, 0.03, (0.75, 0.92, 1.0, 1), seg=28, unico="lupaV"); filho(v, vd); vd.location = (0, 0, 0); vd.rotation_euler = (math.radians(90), 0, 0)
    c = cilindro(_id("lupaC"), (0, 0, 0), 0.07, 0.6, LARANJA, seg=10, unico="lupaC"); filho(v, c); c.location = (0.45, 0, -0.45); c.rotation_euler = (0, math.radians(45), 0)
    return v

def ampulheta(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dz in (-0.45, 0.45):
        p = caixa(_id("ampP"), (0, 0, 0), (0.6, 0.4, 0.08), (0.55, 0.40, 0.25, 1), unico="ampP"); filho(v, p); p.location = (0, 0, dz)
    for sz in (-1, 1):
        cn = cilindro(_id("ampC"), (0, 0, 0), 0.24, 0.4, (0.75, 0.92, 1.0, 1), seg=16, r2=0.04, unico="ampC"); filho(v, cn); cn.location = (0, 0, sz * 0.2)
        if sz > 0: cn.rotation_euler = (math.radians(180), 0, 0)
    ar = cilindro(_id("ampA"), (0, 0, 0), 0.16, 0.1, OURO, seg=12, unico="ampA"); filho(v, ar); ar.location = (0, 0, -0.33)
    return v

# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca)
VERDE_CACTO = (0.25, 0.62, 0.30, 1); TERRA = (0.85, 0.50, 0.28, 1); TERRA2 = (0.70, 0.38, 0.22, 1)
def pc(nome, loc, s=1.0, tela=CIANO):
    """Computador GENÉRICO: monitor + gabinete com faixa de luz (sem marca)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    m = caixa(_id("pcM"), (0, 0, 0), (1.3, 0.1, 0.82), ESCURO, unico="pcM"); filho(v, m); m.location = (0, 0, 0.75); liso(m)
    tl = caixa(_id("pcT"), (0, 0, 0), (1.18, 0.02, 0.7), tela, unico="pcT" + str(tela[0])); filho(v, tl); tl.location = (0, -0.06, 0.75)
    BRILHO.append(mat(tela, "pcT" + str(tela[0])))
    p = caixa(_id("pcP"), (0, 0, 0), (0.12, 0.1, 0.35), CINZA, unico="pcP"); filho(v, p); p.location = (0, 0.02, 0.2)
    b = caixa(_id("pcB"), (0, 0, 0), (0.6, 0.35, 0.05), CINZA, unico="pcP"); filho(v, b); b.location = (0, 0, 0.03)
    g = caixa(_id("pcG"), (0, 0, 0), (0.38, 0.6, 0.85), (0.18, 0.19, 0.24, 1), unico="pcG"); filho(v, g); g.location = (0.95, 0, 0.43); liso(g)
    fl = caixa(_id("pcF"), (0, 0, 0), (0.05, 0.02, 0.7), VERDE, unico="pcF"); filho(v, fl); fl.location = (0.95, -0.31, 0.43)
    BRILHO.append(mat(VERDE, "pcF"))
    return v

def console_preto(nome, loc, s=1.0):
    """Segundo console GENÉRICO: caixa preta com faixa verde-clara (sem logo)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cpC"), (0, 0, 0), (0.6, 0.55, 1.2), (0.12, 0.12, 0.14, 1), unico="cpC"); filho(v, c); liso(c)
    t = cilindro(_id("cpT"), (0, 0, 0), 0.2, 0.05, (0.55, 0.95, 0.45, 1), seg=20, unico="cpT"); filho(v, t); t.location = (0, 0, 0.61)
    BRILHO.append(mat((0.55, 0.95, 0.45, 1), "cpT"))
    return v

def cadeado(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cadC"), (0, 0, 0), (0.55, 0.25, 0.45), OURO, unico="cadC"); filho(v, c); liso(c)
    a = anel(_id("cadA"), (0, 0, 0), 0.18, 0.05, PRATA, seg=20, unico="cadA"); filho(v, a); a.location = (0, 0, 0.25); a.rotation_euler = (math.radians(90), 0, 0)
    k = caixa(_id("cadK"), (0, 0, 0), (0.08, 0.02, 0.16), ESCURO, unico="cadK"); filho(v, k); k.location = (0, -0.13, -0.02)
    return v

def cacto(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    tr_ = cilindro(_id("ctT"), (0, 0, 0), 0.16, 1.3, VERDE_CACTO, seg=10, unico="cacto"); filho(v, tr_); tr_.location = (0, 0, 0.65); liso(tr_)
    for sx, z, h in ((-1, 0.6, 0.45), (1, 0.8, 0.35)):
        b1 = cilindro(_id("ctB"), (0, 0, 0), 0.09, 0.3, VERDE_CACTO, seg=8, unico="cacto"); filho(v, b1); b1.location = (sx * 0.25, 0, z); b1.rotation_euler = (0, math.radians(90), 0)
        b2 = cilindro(_id("ctC"), (0, 0, 0), 0.09, h, VERDE_CACTO, seg=8, unico="cacto"); filho(v, b2); b2.location = (sx * 0.38, 0, z + h / 2); liso(b2)
    return v

def morro(nome, loc, r=1.0, cor=TERRA):
    m = esfera(nome, loc, r, cor, sub=2, unico="morro" + str(cor[0])); m.scale = (1.4, 0.8, 0.7); liso(m)
    return m

def etiqueta(nome, loc, texto, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    e = caixa(_id("etq"), (0, 0, 0), (1.5, 0.1, 0.85), AMARELO, unico="etq"); filho(v, e); liso(e)
    p = caixa(_id("etqP"), (0, 0, 0), (0.35, 0.1, 0.35), AMARELO, unico="etq"); filho(v, p); p.location = (-0.78, 0, 0); p.rotation_euler = (0, math.radians(45), 0)
    fu = cilindro(_id("etqF"), (0, 0, 0), 0.07, 0.12, ESCURO, seg=12, unico="etqF"); filho(v, fu); fu.location = (-0.72, -0.01, 0); fu.rotation_euler = (math.radians(90), 0, 0)
    t = texto3d(_id("etqT"), texto, (0, 0, 0), 0.42, VERMELHO, 0.06); filho(v, t); t.location = (0.1, -0.09, 0)
    return v

def texto_ano(nome, ano, loc, s=0.5, cor=BRANCO):
    """Calendário com o ANO escrito (em vez do dia)."""
    v = vazio(nome, loc)
    b = caixa(_id("anoB"), (0, 0, 0), (1.3, 0.12, 0.95), BRANCO); filho(v, b); liso(b)
    t = caixa(_id("anoT"), (0, 0, 0), (1.32, 0.14, 0.26), VERMELHO); filho(v, t); t.location = (0, -0.02, 0.4)
    d = texto3d(_id("anoD"), ano, (0, 0, 0), s, ESCURO, 0.05); filho(v, d); d.location = (0, -0.1, -0.08)
    return v

import cartoon as _ct
_ct.PLANOS["geral"] = (7.4, 1.2, 0.3)
cam, alvo, cam_key, plano = camera_cartoon(24)
PX = 0.85
CAPA = 1.3
ZT = 4.05          # texto 3D do topo abaixo das pílulas (backlog 29/11)
CORES_P = [AZUL, VERMELHO, VERDE, ROXO, LARANJA]

# ---------------------------------------------------------------- modelos desta cena (genéricos, sem marca, discos sem arte)
PRETO_V = (0.06, 0.06, 0.08, 1)
def disco(nome, loc, s=1.0, rotulo=VERMELHO, texto=None, cor_txt=BRANCO):
    """Disco de vinil genérico de frente para a câmera (sem arte), com selo colorido e texto opcional."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("dsD"), (0, 0, 0), 0.5, 0.05, PRETO_V, seg=32, unico="dsD"); filho(v, d); d.location = (0, 0, 0); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    a = anel(_id("dsA"), (0, 0, 0), 0.36, 0.012, (0.25, 0.25, 0.30, 1), seg=32, unico="dsA"); filho(v, a); a.location = (0, -0.035, 0); a.rotation_euler = (math.radians(90), 0, 0)
    r = cilindro(_id("dsR"), (0, 0, 0), 0.18, 0.06, rotulo, seg=24, unico="dsR" + str(rotulo[0])); filho(v, r); r.location = (0, -0.01, 0); r.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(rotulo, "dsR" + str(rotulo[0])))
    if texto:
        t = texto3d(_id("dsT"), texto, (0, 0, 0), 0.12, cor_txt, 0.02); filho(v, t); t.location = (0, -0.06, 0)
    return v

def disco_deitado(nome, loc, s=1.0, rotulo=VERMELHO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    d = cilindro(_id("ddD"), (0, 0, 0), 0.5, 0.06, PRETO_V, seg=32, unico="dsD"); filho(v, d); liso(d)
    r = cilindro(_id("ddR"), (0, 0, 0), 0.18, 0.07, rotulo, seg=24, unico="dsR" + str(rotulo[0])); filho(v, r)
    BRILHO.append(mat(rotulo, "dsR" + str(rotulo[0])))
    return v

def podio(nome, x, y=1.6):
    obs = []
    for dx, h, cor, n in ((-0.95, 0.9, PRATA, "2"), (0.0, 1.4, OURO, "1"), (0.95, 0.6, (0.80, 0.50, 0.25, 1), "3")):
        c = caixa(_id(nome), (x + dx, y, h / 2), (0.9, 0.9, h), cor); liso(c); obs.append(c)
        obs.append(texto3d(_id(nome + "n"), n, (x + dx, y - 0.48, h - 0.3), 0.34, ESCURO, 0.05))
    return obs

def caixa_rotulo(nome, loc, texto, cor, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("crC"), (0, 0, 0), (0.95, 0.7, 0.62), cor, unico="crC" + str(cor[0])); filho(v, c); liso(c)
    t = texto3d(_id("crT"), texto, (0, 0, 0), 0.2, BRANCO, 0.04); filho(v, t); t.location = (0, -0.37, 0)
    return v

def balanca(nome, x, y=1.6):
    """Balança genérica: coluna + travessão + 2 pratos."""
    obs = [caixa(_id(nome + "b"), (x, y, 0.08), (1.2, 0.8, 0.16), CINZA_E)]
    obs.append(cilindro(_id(nome + "c"), (x, y, 1.0), 0.08, 1.8, PRATA, seg=12))
    obs.append(caixa(_id(nome + "t"), (x, y, 1.9), (2.6, 0.12, 0.12), PRATA))
    pr = []
    for sx in (-1, 1):
        obs.append(cilindro(_id(nome + "f"), (x + sx * 1.2, y, 1.6), 0.02, 0.6, ESCURO, seg=6))
        p = cilindro(_id(nome + "p"), (x + sx * 1.2, y, 1.28), 0.55, 0.06, OURO, seg=24); liso(p); obs.append(p); pr.append(p)
    return obs, pr

def nota_musical(nome, loc, s=1.0, cor=AMARELO):
    v = vazio(nome, loc); v.scale = (s, s, s)
    b = esfera(_id("nmB"), (0, 0, 0), 0.16, cor, sub=2, unico="nm" + str(cor[0])); filho(v, b); b.scale = (1.25, 0.8, 0.9); liso(b)
    h = caixa(_id("nmH"), (0, 0, 0), (0.05, 0.05, 0.55), cor, unico="nm" + str(cor[0])); filho(v, h); h.location = (0.16, 0, 0.27)
    fl = caixa(_id("nmF"), (0, 0, 0), (0.22, 0.05, 0.08), cor, unico="nm" + str(cor[0])); filho(v, fl); fl.location = (0.26, 0, 0.5); fl.rotation_euler = (0, math.radians(-30), 0)
    BRILHO.append(mat(cor, "nm" + str(cor[0])))
    return v

def play_icone(nome, loc, s=1.0, cor=VERDE):
    """Botão de 'play' genérico: círculo com triângulo."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = cilindro(_id("plC"), (0, 0, 0), 0.3, 0.06, cor, seg=24, unico="plC" + str(cor[0])); filho(v, c); c.rotation_euler = (math.radians(90), 0, 0); liso(c)
    tri = cilindro(_id("plT"), (0, 0, 0), 0.15, 0.04, BRANCO, seg=3, unico="plT"); filho(v, tri); tri.location = (0.03, -0.05, 0); tri.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(cor, "plC" + str(cor[0])))
    return v

def funil(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    f_ = cilindro(_id("fnC"), (0, 0, 0), 0.12, 1.0, LARANJA, seg=24, r2=0.75, unico="fnC"); filho(v, f_); liso(f_)
    b = cilindro(_id("fnB"), (0, 0, 0), 0.12, 0.4, LARANJA, seg=16, unico="fnC"); filho(v, b); b.location = (0, 0, -0.65)
    return v

def radio_carro(nome, loc, s=1.0):
    """Rádio de carro GENÉRICO: caixa preta, visor ciano, dois botões giratórios e teclas."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("rcC"), (0, 0, 0), (1.8, 0.5, 0.6), (0.14, 0.14, 0.18, 1), unico="rcC"); filho(v, c); liso(c)
    vs = caixa(_id("rcV"), (0, 0, 0), (0.9, 0.02, 0.28), CIANO, unico="rcV"); filho(v, vs); vs.location = (0, -0.26, 0.06)
    BRILHO.append(mat(CIANO, "rcV"))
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
        c = cilindro(_id("foC"), (0, 0, 0), 0.17, 0.14, cor, seg=20, unico="foC" + str(cor[0])); filho(v, c); c.location = (sx * 0.42, 0, -0.12); c.rotation_euler = (0, math.radians(90), 0); liso(c)
    return v

def celular(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("ceC"), (0, 0, 0), (0.42, 0.06, 0.8), ESCURO, unico="ceC"); filho(v, c); liso(c)
    t = caixa(_id("ceT"), (0, 0, 0), (0.36, 0.02, 0.68), (0.95, 0.45, 0.70, 1), unico="ceT"); filho(v, t); t.location = (0, -0.04, 0)
    BRILHO.append(mat((0.95, 0.45, 0.70, 1), "ceT"))
    return v

# =====================================================================
# ZONA A (x = 0) — gancho: pódio com disco Nº 1 + placa 26º + '?'. CTA (bloco 7): JÁ OUVI x NA FILA
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.55, 0.38, 0.85, 1))
tn1 = T(0, "número"); tpr = T(0, "primeira"); ttp = T(0, "topo"); tan = T(0, "Antes"); t26 = T(0, "vigésimo"); tco = T(0, "Como")
pdA = podio("podA", X + 1.0)
for o in pdA: visivel(o, 0.0, t1 + 0.3)
dA = disco("discoA", (X + 1.0, 1.5, 2.35), 1.35, OURO); visivel(dA, CAPA, t1 + 0.3); pop(dA, tn1 - 0.1, 1.35)
key(dA, "rotation_euler", tn1, (0, 0, 0)); key(dA, "rotation_euler", ttp + 0.6, (0, math.radians(360), 0))
lA = texto3d("lN1", "Nº 1", (X + 1.0, 1.3, 3.45), 0.42, AMARELO, 0.1); visivel(lA, CAPA, t1 + 0.3); pop(lA, tn1 - 0.1, 1.0)
lA2 = texto3d("lGame", "1º GAME NO TOPO", (X + 1.0, 1.3, ZT), 0.22, BRANCO, 0.06); visivel(lA2, tpr - 0.1, tan - 0.1); pop(lA2, tpr - 0.1, 1.0)
pl26 = caixa("placa26", (X + 2.0, 1.2, 0.55), (0.8, 0.08, 0.5), VERMELHO); liso(pl26); visivel(pl26, tan - 0.1, t1 + 0.3); pop(pl26, tan - 0.1, 1.0)
l26 = texto3d("l26", "26º", (X + 2.0, 1.1, 0.55), 0.3, BRANCO, 0.05); visivel(l26, tan - 0.1, t1 + 0.3); pop(l26, tan - 0.1, 1.0)
sA = seta3d("setaA", 0.9, VERDE); sA.location = (X + 2.0, 1.2, 1.25); sA.rotation_euler = (0, math.radians(-90), 0); visivel(sA, t26 + 0.3, t1 + 0.3); pop(sA, t26 + 0.3, 0.5)
iqA = interroga("iqA", (X + 2.05, 1.2, 2.4), 0.35, AMARELO); visivel(iqA, tco - 0.1, t1 + 0.3); pop(iqA, tco - 0.1, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tjo = T(7, "ouvi"); tfi = T(7, "fila")
foC = fone("foneCTA", (X + 0.4, 1.3, 2.0), 1.0); visivel(foC, t7 - 0.3); pop(foC, t7 - 0.3, 1.0)
ckC = check("ckCTA", (X + 0.4, 1.1, 2.8), 0.8); visivel(ckC, tjo - 0.3); pop(ckC, tjo - 0.3, 0.8)
ltC = texto3d("lJaOuvi", "JÁ OUVI", (X + 0.4, 1.2, 3.55), 0.34, VERDE, 0.1); visivel(ltC, tjo - 0.3); pop(ltC, tjo - 0.3, 1.0)
amC = ampulheta("ampCTA", (X + 1.9, 1.2, 2.2), 1.0); visivel(amC, tfi - 0.6); pop(amC, tfi - 0.6, 1.0)
key(amC, "rotation_euler", tfi - 0.3, (0, 0, 0)); key(amC, "rotation_euler", tfi + 0.5, (0, math.radians(180), 0))
lfC = texto3d("lFila", "NA FILA", (X + 1.9, 1.2, 3.55), 0.34, CIANO, 0.1); visivel(lfC, tfi - 0.6); pop(lfC, tfi - 0.6, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
espanto(px, tn1 - 0.1, 1.2); apontar(px, tpr - 0.1, 1.3, "D", 60); apontar(px, t26 - 0.2, 1.2, "D", 20); pensar(px, tco - 0.1, 1.2)
acenar(px, t7 + 0.1, 1.2); apontar(px, tjo - 0.2, 1.0, "D", 50); apontar(px, tfi - 0.3, 1.0, "D", 30)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tan - 0.2, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — como conta: balança + caixas VENDA / STREAM / FAIXA caindo nos pratos; = ÁLBUM (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.25, 0.30, 0.55, 1))
tdv = T(1, "disco"); tun = T(1, "unidades"); tve = T(1, "venda"); tst = T(1, "streaming"); tfx = T(1, "faixas"); tcv = T(1, "convertido"); tal = T(1, "álbum")
obB, prB = balanca("balB", X + 1.35)
for o in obB: visivel(o, t0 - 0.3)
dB = disco("discoB", (X + 1.0, 1.4, 3.2), 0.6, VERMELHO); visivel(dB, t0 - 0.3, tun); pop(dB, t0 + 0.1, 0.6)
lvB = texto3d("lSoDisco", "SÓ DISCO?", (X + 1.0, 1.3, ZT - 0.1), 0.26, BRANCO, 0.06); visivel(lvB, tdv - 0.2, tun); pop(lvB, tdv - 0.2, 1.0)
for k, (tx, cor, tt, xx) in enumerate((("VENDA", AZUL, tve, X + 0.15), ("STREAM", VERDE, tst, X + 2.55), ("FAIXA", ROXO, tfx, X + 0.15))):
    zz = 1.65 + (0.62 if k == 2 else 0)
    cb = caixa_rotulo(_id("cxB"), (xx, 1.4, zz), tx, cor, 0.85); visivel(cb, tt - 0.25)
    mover(cb, tt - 0.25, tt + 0.25, (xx, 1.4, zz), (xx, 1.4, zz + 2.2))
lal = texto3d("lAlbum", "= ÁLBUM", (X + 1.0, 1.3, ZT - 0.1), 0.3, AMARELO, 0.08); visivel(lal, tal - 0.2); pop(lal, tal - 0.2, 1.0)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
pensar(pxB, tdv - 0.2, 1.0); apontar(pxB, tve - 0.1, 1.0, "D", 30); apontar(pxB, tst - 0.1, 1.0, "D", 50); comemorar(pxB, tal - 0.2, 1.0)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(tve - 0.2, (CX + 0.05, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — peça 1: registradora + vinis empilhando; painel 85 MIL; 57 MIL VINIL (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpc = T(2, "Peça"); tve = T(2, "venda"); t85 = T(2, "oitenta"); tvd = T(2, "vendidos"); t57 = T(2, "Cinquenta"); tvi = T(2, "vinil")
tP1 = texto3d("tPeca1", "PEÇA 1: VENDA", (X + 1.0, 1.3, ZT), 0.27, AMARELO, 0.08); visivel(tP1, t0 - 0.3); pop(tP1, tpc - 0.15, 1.0)
mesaC = caixa("mesaC", (X + 1.0, 1.7, 0.55), (2.8, 0.9, 1.1), (0.55, 0.40, 0.30, 1)); liso(mesaC)
rgC = registradora("regC", (X + 0.1, 1.5, 1.35), 1.0); visivel(rgC, t0 - 0.3)
for k in range(6):
    dd = disco_deitado(_id("vinC"), (X + 1.55, 1.6, 1.15 + 0.08 * k), 0.9, [VERMELHO, AZUL, VERDE, ROSA, LARANJA, ROXO][k])
    visivel(dd, tvd - 0.2 + 0.1 * k); pop(dd, tvd - 0.2 + 0.1 * k, 0.9)
pC, rC = painel("painelC", X + 1.0, 2.6, "VENDIDOS", AMARELO, w=1.5)
for o in (pC, rC): visivel(o, t85 - 0.2); pop(o, t85 - 0.2, 1.0)
valores(X + 1.0, 2.6, [(t85 - 0.1, t57 - 0.1, "85 MIL", VERDE), (t57 - 0.1, None, "57 MIL VINIL", CIANO)], s=0.26)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
apontar(pxC, tve - 0.1, 1.0, "D", 30); comemorar(pxC, t85 + 0.1, 1.2); apontar(pxC, tvi - 0.3, 1.0, "D", 40)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(t85 - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 2: PLAYs caem no funil e sai 1 disco; 80 MI PLAYS -> 78 MIL ÁLBUNS; +1.000 = 1 (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.30, 0.36, 0.72, 1))
tpc = T(3, "Peça"); t80 = T(3, "oitenta"); tvr = T(3, "viraram"); t78 = T(3, "setenta"); tml = T(3, "mil", 1); tvl = T(3, "valer")
tP2 = texto3d("tPeca2", "PEÇA 2: STREAMING", (X + 1.0, 1.3, ZT), 0.25, AMARELO, 0.08); visivel(tP2, t0 - 0.3); pop(tP2, tpc - 0.15, 1.0)
fnD = funil("funilD", (X + 1.0, 1.6, 2.2), 1.0); visivel(fnD, t0 - 0.3)
for k in range(11):
    xx = X + 0.55 + 0.09 * k; t_ = t80 - 0.2 + 0.45 * k
    pl = play_icone(_id("plD"), (xx, 1.45, 3.6), 0.55, [VERDE, CIANO, ROSA, LARANJA][k % 4]); visivel(pl, t_, t_ + 0.75)
    mover(pl, t_, t_ + 0.7, (X + 1.0, 1.45, 2.4), (xx, 1.45, 3.6))
dD = disco("discoD", (X + 1.0, 1.4, 0.75), 0.75, AMARELO, "1", ESCURO); visivel(dD, tvr - 0.1); pop(dD, tvr - 0.1, 0.75)
lD = texto3d("l80", "80 MI PLAYS", (X + 2.05, 1.3, 3.0), 0.2, BRANCO, 0.05); visivel(lD, t80 - 0.1); pop(lD, t80 - 0.1, 1.0)
lD2 = texto3d("l78", "78 MIL", (X + 2.05, 1.3, 1.0), 0.24, VERDE, 0.06); visivel(lD2, t78 - 0.1); pop(lD2, t78 - 0.1, 1.0)
lD3 = texto3d("l1000", "+1.000 = 1", (X + 2.05, 1.3, 1.55), 0.2, AMARELO, 0.06); visivel(lD3, tml - 0.2); pop(lD3, tml - 0.2, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
apontar(pxD, t80 - 0.2, 1.1, "D", 60); espanto(pxD, tvr - 0.1, 1.0); apontar(pxD, t78 - 0.1, 1.0, "D", 20); pensar(pxD, tvl - 0.3, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tvr - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — peça 3: faixas soltas (2 MIL); três barras 85 + 78 + 2 = TOTAL 165 MIL (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tpc = T(4, "Peça"); tfx = T(4, "faixas"); tsm = T(4, "somaram"); tto = T(4, "Total"); t165 = T(4, "cento"); tun = T(4, "unidades")
tP3 = texto3d("tPeca3", "PEÇA 3: FAIXAS", (X + 1.0, 1.3, ZT), 0.27, AMARELO, 0.08); visivel(tP3, t0 - 0.3); pop(tP3, tpc - 0.15, 1.0)
# escala: 1 m = 50 mil
BAR = [("VENDA", 85, AZUL, t0 + 0.2, X + 0.25), ("STREAM", 78, VERDE, t0 + 0.5, X + 0.95), ("FAIXAS", 2, ROXO, tsm - 0.1, X + 1.65)]
for nm, val, cor, tt, x_ in BAR:
    h = max(0.06, val / 50.0)
    mR, bR, _ = barra(_id("bE"), x_, 1.7, 0.6, h, 0.5, cor); visivel(mR, t0 - 0.3); visivel(bR, t0 - 0.3)
    encher(bR, tt, tt + 0.6, 0.02, 1.0)
    lb = texto3d(_id("bEL"), nm, (x_, 1.5, 0.38), 0.14, BRANCO, 0.04); visivel(lb, t0 - 0.3)
    lv = texto3d(_id("bEV"), f"{val} MIL", (x_, 1.5, 0.6 + h + 0.25), 0.15, BRANCO, 0.04); visivel(lv, tt + 0.4); pop(lv, tt + 0.4, 1.0)
for k in range(3):
    dd = disco(_id("fxE"), (X + 1.65 + 0.0, 1.4, 1.2 + 0.0), 0.32, ROSA); visivel(dd, tfx - 0.2 + 0.1 * k, tto); pop(dd, tfx - 0.2 + 0.1 * k, 0.32)
    mover(dd, tfx + 0.1 * k, tsm, (X + 1.65 + (k - 1) * 0.3, 1.4, 1.3), (X + 1.65 + (k - 1) * 0.3, 1.4, 2.4))
pE, rE = painel("painelE", X + 1.85, 2.85, "TOTAL", AMARELO, w=1.3)
for o in (pE, rE): visivel(o, tto - 0.2); pop(o, tto - 0.2, 1.0)
valores(X + 1.85, 2.85, [(t165 - 0.1, None, "165 MIL", OURO)], s=0.3)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tfx - 0.2, 1.1, "D", 40); pensar(pxE, tsm - 0.1, 1.0); comemorar(pxE, t165 - 0.1, 1.3)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tto - 0.2, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — por quê: rádio de carro genérico + console com notas (bloco 5) · jogador vai do console ao fone/celular, disco Nº 1 (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9; t6, t6f = S[6]
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tgm = T(5, "game"); tin = T(5, "inéditas"); trd = T(5, "rádios"); tdj = T(5, "dentro"); tal = T(5, "álbum"); tsm = T(5, "semana")
tjg = T(6, "joga"); tes = T(6, "escuta"); tpq = T(6, "procurar"); tfo = T(6, "fora"); tpp = T(6, "Peça"); ttp = T(6, "topo")
mesaF = caixa("mesaF", (X + 1.0, 1.7, 0.55), (2.8, 0.9, 1.1), (0.55, 0.40, 0.30, 1)); liso(mesaF)
lq = texto3d("lPorque", "POR QUE UM GAME?", (X + 1.0, 1.3, ZT), 0.24, AMARELO, 0.08); visivel(lq, t0 - 0.3, t6 - 0.1); pop(lq, tgm - 0.3, 1.0)
rcF = radio_carro("radioF", (X + 0.45, 1.5, 1.45), 0.75); visivel(rcF, t0 - 0.3, t6f + 0.3)
csF = console("consF", (X + 1.85, 1.6, 1.75), 0.75); visivel(csF, t0 - 0.3, t6f + 0.3)
lin = texto3d("lIneditas", "INÉDITAS", (X + 0.45, 1.3, 2.3), 0.22, VERDE, 0.06); visivel(lin, tin - 0.2, t6 - 0.1); pop(lin, tin - 0.2, 1.0)
for k in range(4):
    t_ = trd - 0.1 + 0.25 * k
    nm_ = nota_musical(_id("nmF"), (X + 0.3 + 0.35 * k, 1.3, 2.7), 0.8, [AMARELO, ROSA, CIANO, VERDE][k]); visivel(nm_, t_, t6f + 0.3); pop(nm_, t_, 0.8)
    pular(nm_, t_ + 0.3, t6f, 0.12, 0.5)
lsm = texto3d("lSemana", "MESMA SEMANA", (X + 1.85, 1.3, 3.0), 0.18, BRANCO, 0.05); visivel(lsm, tsm - 0.3, t6 - 0.1); pop(lsm, tsm - 0.3, 1.0)
gF = pessoa("gF", (X + 1.85, 1.1, 1.1), ROXO, 0.6); visivel(gF, tjg - 0.2); pop(gF, tjg - 0.2, 0.6)
mover(gF, tpq - 0.1, tfo + 0.4, (X + 0.9, 1.1, 1.1), (X + 1.85, 1.1, 1.1))
foF = fone("foneF", (X + 0.9, 1.0, 1.95), 0.55, CIANO); visivel(foF, tes - 0.1); pop(foF, tes - 0.1, 0.55)
ceF = celular("celF", (X + 1.35, 1.2, 1.45), 0.6); visivel(ceF, tpq - 0.2); pop(ceF, tpq - 0.2, 0.6)
dF = disco("discoF", (X + 1.0, 1.4, 3.2), 0.75, OURO, "Nº 1", ESCURO); visivel(dF, tpp - 0.2); pop(dF, tpp - 0.2, 0.75)
key(dF, "rotation_euler", ttp - 0.3, (0, 0, 0)); key(dF, "rotation_euler", ttp + 0.6, (0, math.radians(360), 0))
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t6f + 0.3)
pensar(pxF, tgm - 0.2, 1.0); apontar(pxF, tin - 0.2, 1.0, "D", 40); apontar(pxF, trd - 0.1, 1.2, "D", 60)
apontar(pxF, tjg - 0.2, 1.0, "D", 30); apontar(pxF, tpq - 0.2, 1.0, "D", 50); comemorar(pxF, ttp - 0.2, 1.3)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(trd - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t6 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t6f - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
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



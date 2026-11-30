"""Série 2 — 'Por que um jogo de 2018 bateu recorde agora?' (Red Dead Redemption 2: 105 mil simultâneos na Steam, 30/11,
games C; estilo C cartoon, mascote Pixel, visual nível 2; formato TELA DIVIDIDA: só a faixa central 630–1590 aparece).
Mecanismo em objetos GENÉRICOS (sem arte/logo/personagem da Rockstar): calendário 2018 + taça (RECORDE) + painel
AO MESMO TEMPO 105 MIL · caixa VENDA (X) x telas com jogadores (JOGO ABERTO) + relógio · barras 2025 ~100 MIL x 29/11
105 MIL + faixa DIA NORMAL 40–60 MIL · PEÇA 1: 19 NOV, dois consoles genéricos com check, PC com cadeado e '?' ·
jogadores saem do PC para a maquete de MUNDO ABERTO (morros, cactos, cerca) + gráfico SUBIU · PEÇA 2: etiqueta -75%,
BLACK FRIDAY, 7 DEZ, moedas · pilha de caixas + painel CÓPIAS 89 MI+ · CTA ZEREI x NA FILA.
Backlog aplicado (QC matchmaking 26/11 e mocap 28/11): objetos de cada zona já no corte da câmera (nada aparece
'vazio' no início do bloco), nada nasce durante a capa (1,3 s), texto 3D com x <= alvo+1,2 e z <= 4,15.
Base: cena_ps5_100mi.py (zonas + corte seco). Uso: blender -b --factory-startup -P cena_rdr2_recorde.py -- <pasta> [preview t1,t2 | range a,b]"""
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
random.seed(3011)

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

# =====================================================================
# ZONA A (x = 0) — gancho: calendário 2018 -> RECORDE (taça) + painel AO MESMO TEMPO 105 MIL; '?'. CTA (bloco 7): ZEREI x NA FILA
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.85, 0.55, 0.32, 1), (0.70, 0.42, 0.24, 1), (0.55, 0.38, 0.85, 1))
tre = T(0, "recorde"); trd = T(0, "Red"); t105 = T(0, "cento"); tst = T(0, "Steam"); tpq = T(0, "Por")
an = texto_ano("anoA", "2018", (X + 0.35, 1.5, 2.85)); visivel(an, CAPA, tre + 0.2); pop(an, CAPA, 1.0)
pcA = pc("pcA", (X + 0.55, 1.6, 1.1), 1.0); visivel(pcA, CAPA, t1 + 0.3); pop(pcA, CAPA, 1.0)
mesaA = caixa("mesaA", (X + 1.0, 1.7, 0.55), (2.6, 0.9, 1.1), (0.55, 0.40, 0.30, 1)); liso(mesaA)
tcA = taca("tacaA", (X + 0.15, 1.5, 2.55), 0.6); visivel(tcA, tre + 0.2, t1 + 0.3); pop(tcA, tre + 0.2, 0.6)
lrA = texto3d("lRecA", "RECORDE", (X + 0.15, 1.3, 3.75), 0.26, OURO, 0.08); visivel(lrA, tre + 0.2, t1 + 0.3); pop(lrA, tre + 0.2, 1.0)
pA, rA = painel("painelA", X + 2.0, 3.0, "AGORA", AMARELO, w=1.5)
for o in (pA, rA): visivel(o, trd - 0.1, t1 + 0.3); pop(o, trd - 0.1, 1.0)
valores(X + 2.0, 3.0, [(t105 - 0.1, t1 + 0.3, "105 MIL", VERDE)])
iqA = interroga("iqA", (X + 1.85, 1.2, 1.9), 0.35, AMARELO); visivel(iqA, tpq - 0.1, t1 + 0.3); pop(iqA, tpq - 0.1, 1.0)
# CTA (bloco 7)
t7 = S[7][0]; tze = T(7, "zerei"); tfi = T(7, "fila")
ctC = cacto("cactoCTA", (X + 0.4, 1.4, 1.1), 0.9); visivel(ctC, t7 - 0.3); pop(ctC, t7 - 0.3, 0.9)
ckC = check("ckCTA", (X + 0.4, 1.1, 2.75), 0.9); visivel(ckC, tze - 0.3); pop(ckC, tze - 0.3, 0.9)
ltC = texto3d("lZerei", "ZEREI", (X + 0.4, 1.2, 3.55), 0.36, VERDE, 0.1); visivel(ltC, tze - 0.3); pop(ltC, tze - 0.3, 1.0)
amC = ampulheta("ampCTA", (X + 1.85, 1.2, 2.2), 1.0); visivel(amC, tfi - 0.6); pop(amC, tfi - 0.6, 1.0)
key(amC, "rotation_euler", tfi - 0.3, (0, 0, 0)); key(amC, "rotation_euler", tfi + 0.5, (0, math.radians(180), 0))
lfC = texto3d("lFila", "NA FILA", (X + 1.85, 1.2, 3.55), 0.36, CIANO, 0.1); visivel(lfC, tfi - 0.6); pop(lfC, tfi - 0.6, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t7 - 0.3, FIM)
espanto(px, tre - 0.1, 1.2); apontar(px, t105 - 0.1, 1.3, "D", 60); pensar(px, tpq - 0.1, 1.2)
acenar(px, t7 + 0.1, 1.2); apontar(px, tze - 0.2, 1.0, "D", 50); apontar(px, tfi - 0.3, 1.0, "D", 30)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(t105 - 0.2, (CX + 0.05, 1.8), "geral", altura=2.3); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t7, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t7 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — o que mede: caixa de VENDA com X; telas acendendo com jogadores ABERTO AGORA + relógio (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.25, 0.30, 0.55, 1))
tvd = T(1, "venda"); tstB = T(1, "Steam"); tqm = T(1, "quem"); tab = T(1, "aberto"); tmo = T(1, "momento")
cxB = caixote("cxB", (X + 0.3, 1.5, 1.85), 0.9); visivel(cxB, t0 - 0.3, tstB + 0.2)
lvB = texto3d("lVenda", "VENDA", (X + 0.3, 1.3, 2.8), 0.3, BRANCO, 0.08); visivel(lvB, t0 - 0.3, tstB + 0.2)
xB = xis("xB", (X + 0.3, 1.1, 1.9), 1.3); visivel(xB, tvd - 0.1, tstB + 0.2); pop(xB, tvd - 0.1, 1.0)
mesaB = caixa("mesaB", (X + 1.0, 1.7, 0.7), (2.8, 0.9, 1.4), (0.55, 0.40, 0.30, 1)); liso(mesaB)
for k in range(3):
    p_ = pc(_id("pcB"), (X - 0.2 + 1.05 * k, 1.75, 1.4), 0.62, [CIANO, VERDE, ROSA][k]); visivel(p_, tstB + 0.2 + 0.12 * k); pop(p_, tstB + 0.2 + 0.12 * k, 0.62)
    g_ = pessoa(_id("gB"), (X - 0.25 + 1.05 * k, 1.15, 1.4), CORES_P[k], 0.6); visivel(g_, tqm + 0.1 * k); pop(g_, tqm + 0.1 * k, 0.6)
tAb = texto3d("tAberto", "JOGO ABERTO", (X + 1.0, 1.3, 3.3), 0.3, VERDE, 0.08); visivel(tAb, tab - 0.15); pop(tAb, tab - 0.15, 1.0)
rlB, pvB = relogio("relB", (X + 1.0, 1.5, ZT - 0.05), 0.55); visivel(rlB, tmo - 0.4); pop(rlB, tmo - 0.4, 0.55)
key(pvB, "rotation_euler", tmo - 0.3, (0, 0, 0)); key(pvB, "rotation_euler", t1 + 0.3, (0, math.radians(360), 0))
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
espanto(pxB, tvd - 0.2, 1.0); apontar(pxB, tqm - 0.1, 1.2, "D", 50); comemorar(pxB, tmo - 0.2, 1.0)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(tqm - 0.2, (CX + 0.05, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — o recorde: calendário 29 NOV; barras 2025 (~100 MIL) x 29/11 (105 MIL); faixa do dia normal 40–60 MIL (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tpi = T(2, "pico"); tvi = T(2, "vinte"); tan = T(2, "anterior"); tcm = T(2, "cem"); tcmc = T(2, "começo"); tnu = T(2, "Num"); t40 = T(2, "quarenta"); t60 = T(2, "sessenta")
clC = cal("calC", (X - 0.35, 1.6, 3.45), "29", "NOV", 0.75); visivel(clC, t0 - 0.3); pop(clC, tvi - 0.15, 0.8)
# escala: 1 m = 50 mil
B1 = [("2025", 100, AZUL, tan, X + 0.75), ("29/11", 105, OURO, tpi, X + 1.65)]
for nm, val, cor, tt, x_ in B1:
    h = val / 50.0
    mR, bR, _ = barra(_id("bC"), x_, 1.7, 1.0, h * 0.95, 0.6, cor); visivel(mR, tt - 0.2); visivel(bR, tt - 0.2)
    encher(bR, tt - 0.1, tt + 0.6, 0.02, 1.0)
    lb = texto3d(_id("bCL"), nm, (x_, 1.5, 0.75), 0.2, BRANCO, 0.05); visivel(lb, tt - 0.2); pop(lb, tt - 0.2, 1.0)
v105 = texto3d("v105", "105 MIL", (X + 1.65, 1.4, 3.35), 0.26, OURO, 0.08); visivel(v105, tpi + 0.4); pop(v105, tpi + 0.4, 1.0)
v100 = texto3d("v100", "~100 MIL", (X + 0.75, 1.4, 3.2), 0.2, BRANCO, 0.06); visivel(v100, tcm - 0.1); pop(v100, tcm - 0.1, 1.0)
fx = caixa("faixaC", (X + 1.2, 1.35, 1.0 + 1.0 * 0.95 + 0.0), (2.2, 0.05, 0.38 * 2 * 0.95 / 1.0), (0.30, 0.85, 1.0, 1)); fx.location.z = 1.0 + (0.8 + 1.2) / 2 * 0.95
fx.dimensions = (2.7, 0.05, 0.5)
visivel(fx, tnu - 0.1); pop(fx, tnu - 0.1, 1.0)
lfx = texto3d("lNormal", "DIA NORMAL 40–60 MIL", (X + 1.2, 1.25, 1.0 + 1.0 * 0.95), 0.19, ESCURO, 0.05); visivel(lfx, t40 - 0.2); pop(lfx, t40 - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
comemorar(pxC, tpi + 0.1, 1.2); apontar(pxC, tan - 0.1, 1.2, "D", 50); pensar(pxC, tnu - 0.1, 1.2); apontar(pxC, t60 - 0.2, 1.0, "D", 30)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tan - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — peça 1: GTA 6 em 19 NOV; dois consoles genéricos com check; PC com cadeado e '?' (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.30, 0.36, 0.72, 1))
tgt = T(3, "GTA"); tde = T(3, "dezenove"); tso = T(3, "só"); txb = T(3, "Xbox"); tro = T(3, "Rockstar"); tanu = T(3, "anunciou"); tpc = T(3, "PC")
tG = texto3d("tGTA6", "PEÇA 1: GTA 6", (X + 1.0, 1.3, ZT), 0.28, AMARELO, 0.08); visivel(tG, t0 - 0.3); pop(tG, tgt - 0.15, 1.0)
clD = cal("calD", (X + 0.15, 1.6, 3.05), "19", "NOV", 0.75); visivel(clD, tde - 0.15, tso - 0.1); pop(clD, tde - 0.15, 0.75)
mesaD = caixa("mesaD", (X + 1.0, 1.7, 0.55), (2.8, 0.9, 1.1), (0.55, 0.40, 0.30, 1)); liso(mesaD)
c1 = console("consD1", (X - 0.1, 1.6, 1.75), 0.75); visivel(c1, tso - 0.2); pop(c1, tso - 0.2, 0.75)
c2 = console_preto("consD2", (X + 0.7, 1.6, 1.72), 0.8); visivel(c2, txb - 0.3); pop(c2, txb - 0.3, 0.8)
for i, (x_, tt) in enumerate(((X - 0.1, tso), (X + 0.7, txb))):
    ck = check(_id("ckD"), (x_, 1.2, 2.75), 0.6); visivel(ck, tt); pop(ck, tt, 0.6)
pcD = pc("pcD", (X + 1.75, 1.7, 1.1), 0.75); visivel(pcD, t0 - 0.3)
cdD = cadeado("cadD", (X + 1.75, 1.3, 1.65), 0.9); visivel(cdD, tro - 0.1); pop(cdD, tro - 0.1, 0.9)
iqD = interroga("iqD", (X + 1.75, 1.2, 2.85), 0.3, VERMELHO); visivel(iqD, tpc - 0.2); pop(iqD, tpc - 0.2, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
apontar(pxD, tde - 0.2, 1.1, "D", 50); apontar(pxD, tso - 0.1, 1.2, "D", 35); espanto(pxD, tanu - 0.1, 1.2)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tso - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — jogadores do PC vão para a maquete de mundo aberto (morros, cactos, cerca); gráfico sobe (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tjg = T(4, "jogador"); tat = T(4, "atrás"); tmu = T(4, "mundo"); tsg = T(4, "Segundo"); tsu = T(4, "subida"); tdp = T(4, "depois")
pcE = pc("pcE", (X - 0.3, 1.7, 0.0), 0.8); visivel(pcE, t0 - 0.3)
mq = caixa("maqE", (X + 1.55, 1.8, 0.35), (2.0, 1.2, 0.7), TERRA2); liso(mq)
for k, (dx, r_, cor) in enumerate(((-0.5, 0.45, TERRA), (0.35, 0.6, (0.92, 0.62, 0.35, 1)))):
    mo = morro(_id("moE"), (X + 1.55 + dx, 2.05, 0.75), r_, cor); visivel(mo, t0 - 0.3)
for k, dx in enumerate((-0.75, 0.05, 0.8)):
    ct = cacto(_id("ctE"), (X + 1.55 + dx, 1.5, 0.7), 0.42 + 0.08 * (k % 2)); visivel(ct, t0 - 0.3); pop(ct, tmu - 0.2 + 0.08 * k, 0.42 + 0.08 * (k % 2))
for k in range(4):
    caixa(_id("cercaE"), (X + 0.75 + 0.5 * k, 1.25, 0.9), (0.06, 0.06, 0.35), (0.55, 0.36, 0.20, 1), unico="cerca")
caixa("cercaH", (X + 1.5, 1.25, 1.0), (1.6, 0.05, 0.06), (0.55, 0.36, 0.20, 1))
lmu = texto3d("lMundo", "MUNDO ABERTO", (X + 1.55, 1.3, 2.35), 0.24, AMARELO, 0.06); visivel(lmu, tmu - 0.15, tsg); pop(lmu, tmu - 0.15, 1.0)
for k in range(3):
    g_ = pessoa(_id("gE"), (X - 0.3 + 0.2 * k, 1.1, 0.0), CORES_P[k + 1], 0.55); visivel(g_, tjg - 0.2)
    mover(g_, tat - 0.1 + 0.15 * k, tmu + 0.4 + 0.15 * k, (X + 1.0 + 0.4 * k, 1.1, 0.7), (X - 0.3 + 0.2 * k, 1.1, 0.0))
sE = seta3d("setaE", 1.0, AMARELO); sE.location = (X + 0.45, 1.3, 1.9); sE.rotation_euler = (0, math.radians(90), 0); visivel(sE, tat - 0.2, tsg); pop(sE, tat - 0.2, 0.4)
# gráfico de barras subindo (curva de jogadores)
for k in range(5):
    h = 0.3 + 0.22 * k
    mR, bR, _ = barra(_id("gE"), X + 0.9 + 0.32 * k, 1.5, 2.3, h, 0.22, VERDE if k < 4 else OURO, moldura=ESCURO)
    visivel(mR, tsg); visivel(bR, tsg); encher(bR, tsu - 0.1 + 0.12 * k, tsu + 0.4 + 0.12 * k, 0.02, 1.0)
tSu = texto3d("tSubiu", "SUBIU!", (X + 1.55, 1.3, ZT + 0.1), 0.28, VERDE, 0.08); visivel(tSu, tdp - 0.15); pop(tSu, tdp - 0.15, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tjg - 0.2, 1.1, "D", 40); apontar(pxE, tmu - 0.2, 1.2, "D", 60); pensar(pxE, tsg - 0.1, 1.0); comemorar(pxE, tdp - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tsg - 0.2, (CX + 0.3, 1.8), "geral", altura=2.5); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.5)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — peça 2: etiqueta -75 %, calendário 7 DEZ, moedas (bloco 5) · pilha de caixas + painel 89 MI CÓPIAS (bloco 6)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9; t6, t6f = S[6]
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.30, 0.36, 0.72, 1))
tpr = T(5, "preço"); tbf = T(5, "Black"); t75 = T(5, "setenta"); tds = T(5, "desconto"); t7d = T(5, "sete")
t89 = T(6, "oitenta"); tmi = T(6, "milhões"); tcp = T(6, "cópias"); tvn = T(6, "vendeu")
tP2 = texto3d("tPeca2", "PEÇA 2: O PREÇO", (X + 1.0, 1.3, ZT), 0.27, AMARELO, 0.08); visivel(tP2, t0 - 0.3, t6 - 0.1); pop(tP2, tpr - 0.2, 1.0)
eq = etiqueta("etqF", (X + 0.95, 1.4, 2.45), "-75%", 1.15); visivel(eq, t75 - 0.2, t6 - 0.1); pop(eq, t75 - 0.2, 1.15)
key(eq, "rotation_euler", t75 + 0.2, (0, math.radians(-8), 0)); key(eq, "rotation_euler", t75 + 0.8, (0, math.radians(6), 0))
lbf = texto3d("lBF", "BLACK FRIDAY", (X + 0.95, 1.3, 3.35), 0.24, BRANCO, 0.06); visivel(lbf, tbf - 0.15, t6 - 0.1); pop(lbf, tbf - 0.15, 1.0)
clF = cal("calF", (X + 2.0, 1.6, 1.85), "7", "DEZ", 0.7); visivel(clF, t7d - 0.2, t6 - 0.1); pop(clF, t7d - 0.2, 0.7)
mesaF = caixa("mesaF", (X + 1.0, 1.7, 0.55), (2.8, 0.9, 1.1), (0.55, 0.40, 0.30, 1)); liso(mesaF)
for k in range(5):
    mo = moeda(_id("moF"), (X + 0.2 + 0.32 * k, 1.4, 1.3 + 0.0), 1.2); visivel(mo, tpr - 0.2 + 0.07 * k, t6 - 0.1); pop(mo, tpr - 0.2 + 0.07 * k, 1.0)
# bloco 6: pilha de caixas 89 MI
for k in range(9):
    cx_ = caixote(_id("cxF"), (X + 0.1 + 0.62 * (k % 3), 1.6, 1.4 + 0.6 * (k // 3)), 0.72); visivel(cx_, tvn - 0.2 + 0.06 * k); pop(cx_, tvn - 0.2 + 0.06 * k, 0.72)
pF, rF = painel("painelF", X + 2.05, 3.55, "CÓPIAS", AMARELO, w=1.3)
for o in (pF, rF): visivel(o, t89 - 0.2); pop(o, t89 - 0.2, 1.0)
valores(X + 2.05, 3.55, [(t89 - 0.1, None, "89 MI+", VERDE)])
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t6f + 0.3)
apontar(pxF, tpr - 0.2, 1.0, "D", 50); comemorar(pxF, t75 - 0.1, 1.3); apontar(pxF, t7d - 0.2, 1.0, "D", 30)
espanto(pxF, t89 - 0.1, 1.2); apontar(pxF, tcp - 0.2, 1.0, "D", 60)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tbf - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t6 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t6f - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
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


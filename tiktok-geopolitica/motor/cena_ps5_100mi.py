"""Série 2 — '100 milhões de PS5 vendidos?' (29/11, games B; estilo C cartoon, mascote Pixel, visual nível 2).
Mecanismo (remessa x venda) em objetos genéricos: console branco SEM marca (caixa com faixa azul), caixas de papelão,
depósito, caminhão, loja com toldo, prateleira, caixa registradora, lupa, barras do ranking com nomes só em texto.
Sem logo, botões, controle ou arte da Sony; sem jogo, sem b-roll, sem fundo de jogo.
Blocos: gancho (100 MILHÕES, 5 pessoas, '?', X) · número (calendário 10 NOV, 6 ANOS, COMPRAS x / REMESSAS ok) ·
remessa (depósito -> caminhão -> loja, CLIENTE = LOJA, X no Pixel) · prateleira (+1 na CONTA, caixa devolvida e
recondicionada volta e soma) · venda de verdade (registradora, OUTRA CONTA, lupa da pesquisa) ·
números (barra 98 -> 100 em 6 semanas; ranking PS2/PS4/PS1/PS5, 4º, taça no PS2) · CTA TENHO x NA FILA.
Backlog aplicado (QC jogo-do-ano/mocap 28–29/11): texto 3D com z <= 4,1 nos blocos com pílula, nada nasce durante a
capa (1,3 s) e objetos-chave acima da faixa da legenda.
Base: cena_gta6_glitch.py (zonas + corte seco). Uso: blender -b --factory-startup -P cena_ps5_100mi.py -- <pasta> [preview t1,t2 | range a,b]"""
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

import cartoon as _ct
_ct.PLANOS["geral"] = (7.4, 1.2, 0.3)
cam, alvo, cam_key, plano = camera_cartoon(24)
PX = 0.85
CAPA = 1.3
ZT = 4.05          # texto 3D do topo abaixo das pílulas (backlog 29/11)
CORES_P = [AZUL, VERMELHO, VERDE, ROXO, LARANJA]

# =====================================================================
# ZONA A (x = 0) — gancho: console + painel 100 MILHÕES; 5 pessoas; '?'; X vermelho. CTA (bloco 6): TENHO x NA FILA
# =====================================================================
zona_ini()
t0, t1 = S[0]; X = 0; CX = X + 0.9
sala("A", X, (0.30, 0.32, 0.55, 1), (0.22, 0.24, 0.44, 1), (0.55, 0.38, 0.85, 1))
tc1 = T(0, "cem", 0); tps = T(0, "pessoas"); tcp = T(0, "compraram"); tna = T(0, "Não"); tex = T(0, "exatamente")
cA = console("consA", (X + 0.25, 1.4, 2.3), 1.2); visivel(cA, 0.0, tps - 0.2)
pA, rA = painel("painelA", X + 1.65, 3.35, "PS5")
for o in (pA, rA): visivel(o, CAPA, t1 + 0.3); pop(o, CAPA, 1.0)
valores(X + 1.65, 3.35, [(max(CAPA, tc1), t1 + 0.3, "100 MI", AMARELO)])
plat = caixa("platA", (X + 0.85, 1.4, 0.55), (2.4, 0.7, 1.1), (0.95, 0.55, 0.70, 1)); liso(plat); visivel(plat, tps - 0.2, t1 + 0.3); pop(plat, tps - 0.2, 1.0)
gente = []
for k in range(5):
    g = pessoa(_id("gA"), (X + 0.0 + 0.42 * k, 1.3, 1.1), CORES_P[k], 0.8); visivel(g, tps - 0.2 + 0.06 * k, t1 + 0.3); pop(g, tps - 0.2 + 0.06 * k, 0.8); gente.append(g)
iqA = interroga("iqA", (X + 0.85, 1.2, 2.75), 0.4, AMARELO); visivel(iqA, tcp, tna - 0.1); pop(iqA, tcp, 1.0)
xA = xis("xA", (X + 0.85, 1.1, 1.75), 1.6); visivel(xA, tna - 0.1, t1 + 0.3); pop(xA, tna - 0.1, 1.0)
# CTA (bloco 6)
t6 = S[6][0]; tte = T(6, "tenho"); tfi = T(6, "fila")
cC = console("consCTA", (X + 0.55, 1.3, 2.4), 1.0); visivel(cC, t6 - 0.3); pop(cC, t6 - 0.1, 1.0)
ckC = check("ckCTA", (X + 0.55, 1.1, 1.35), 0.9); visivel(ckC, tte - 0.3); pop(ckC, tte - 0.3, 0.9)
ltC = texto3d("lTenho", "TENHO", (X + 0.55, 1.2, 3.55), 0.36, VERDE, 0.1); visivel(ltC, tte - 0.3); pop(ltC, tte - 0.3, 1.0)
amC = ampulheta("ampCTA", (X + 1.95, 1.2, 2.2), 1.0); visivel(amC, tfi - 0.6); pop(amC, tfi - 0.6, 1.0)
key(amC, "rotation_euler", tfi - 0.3, (0, 0, 0)); key(amC, "rotation_euler", tfi + 0.5, (0, math.radians(180), 0))
lfC = texto3d("lFila", "NA FILA", (X + 1.95, 1.2, 3.55), 0.36, CIANO, 0.1); visivel(lfC, tfi - 0.6); pop(lfC, tfi - 0.6, 1.0)
px = pixel("pixelA", (CX - 1.6, 0.4, 0), escala=PX); girarZ(px["raiz"], 14); respirar(px, 0, t1 + 0.3); respirar(px, t6 - 0.3, FIM)
apontar(px, max(CAPA, tc1) - 0.1, 1.2, "D", 70); pensar(px, tcp - 0.2, 1.3); espanto(px, tna - 0.1, 1.2)
acenar(px, t6 + 0.1, 1.2); apontar(px, tte - 0.2, 1.0, "D", 50); apontar(px, tfi - 0.3, 1.0, "D", 30)
acenar(px, LEG[-1]["e"] + 1.2, 1.6); comemorar(px, LEG[-1]["e"] + 3.0, 1.4)
plano(0, (CX, 1.8), "geral", altura=2.3); plano(tps - 0.2, (CX + 0.05, 1.8), "geral", altura=2.2); plano(t1 - 0.05, (CX, 1.8), "geral", altura=2.25)
plano(t6, (CX, 1.8), "geral", altura=2.3); plano(FIM, (CX + 0.05, 1.6), "geral", altura=2.3)
zona_fim([(0.0, t1 + 0.3), (t6 - 0.3, FIM + 0.5)])

# =====================================================================
# ZONA B (x = 40) — o número: calendário 10 NOV; 6 ANOS; COMPRAS (X) x REMESSAS (check) com caixas (bloco 1)
# =====================================================================
zona_ini()
t0, t1 = S[1]; X = 40; CX = X + 0.9
sala("B", X, (0.95, 0.80, 0.45, 1), (0.68, 0.50, 0.26, 1), (0.25, 0.30, 0.55, 1))
tdz = T(1, "dez"); tse = T(1, "seis"); tla = T(1, "lançamento"); tco = T(1, "compras"); tre = T(1, "remessas")
cl = cal("calB", (X + 0.5, 1.6, 2.9), "10", "NOV", 1.1); visivel(cl, t0 - 0.3, tco - 0.2); pop(cl, tdz - 0.15, 1.1)
t6a = texto3d("t6anos", "6 ANOS", (X + 1.85, 1.4, 3.0), 0.36, AMARELO, 0.1); visivel(t6a, tse - 0.15, tco - 0.2); pop(t6a, tse - 0.15, 1.0)
mesaB = caixa("mesaB", (X + 1.9, 1.6, 0.7), (1.9, 0.9, 1.4), (0.55, 0.40, 0.30, 1)); liso(mesaB)
c6 = console("consB", (X + 1.85, 1.6, 2.0), 0.8); visivel(c6, tse - 0.15, tco - 0.2); pop(c6, tse - 0.15, 0.8)
tCo = texto3d("tCompras", "COMPRAS", (X + 0.25, 1.3, 3.6), 0.24, BRANCO, 0.08); visivel(tCo, tco - 0.2, t1 + 0.3); pop(tCo, tco - 0.2, 1.0)
xB = xis("xB", (X + 0.25, 1.2, 3.6), 1.0); visivel(xB, tco + 0.25, t1 + 0.3); pop(xB, tco + 0.25, 1.0)
tRe = texto3d("tRemessas", "REMESSAS", (X + 1.95, 1.3, 3.6), 0.26, VERDE, 0.08); visivel(tRe, tre - 0.2, t1 + 0.3); pop(tRe, tre - 0.2, 1.0)
for k in range(4):
    cx_ = caixote(_id("cxB"), (X + 1.5 + 0.8 * (k % 2), 1.5, 1.78 + 0.78 * (k // 2)), 0.95); visivel(cx_, tre - 0.15 + 0.07 * k, t1 + 0.3); pop(cx_, tre - 0.15 + 0.07 * k, 0.95)
pxB = pixel("pixelB", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxB["raiz"], 16); respirar(pxB, t0 - 0.3, t1 + 0.3)
apontar(pxB, tdz - 0.2, 1.2, "D", 60); pensar(pxB, tla - 0.3, 1.2); apontar(pxB, tco - 0.1, 1.0, "D", 75); comemorar(pxB, tre, 1.2)
plano(t0, (CX, 1.8), "geral", altura=2.35); plano(tco - 0.2, (CX + 0.05, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.05, 1.8), "geral", altura=2.35)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA C (x = 80) — remessa: DEPÓSITO -> caminhão -> LOJA; CLIENTE = LOJA; X ao lado do Pixel ('não você') (bloco 2)
# =====================================================================
zona_ini()
t0, t1 = S[2]; X = 80; CX = X + 0.9
sala("C", X, (0.45, 0.80, 0.70, 1), (0.30, 0.62, 0.55, 1), (0.25, 0.45, 0.55, 1))
tcs = T(2, "console"); tdp = T(2, "depósito"); tvai = T(2, "vai"); tlj = T(2, "loja", 0); tcli = T(2, "cliente"); tlj2 = T(2, "loja", 1); tvc = T(2, "você")
for o in predio_rotulo("deposito", X + 0.45, 0.0, 1.1, 2.6, CINZA, ESCURO, "DEPÓSITO", AMARELO): visivel(o, t0 - 0.3)
for o in predio_rotulo("loja", X + 2.2, 0.0, 1.1, 2.6, (0.98, 0.92, 0.80, 1), VERMELHO, "LOJA", VERMELHO): visivel(o, t0 - 0.3)
for o in toldo(X + 2.2, 1.25, 1.2, y=1.35): visivel(o, t0 - 0.3)
cxC = caixote("cxC", (X + 0.45, 1.35, 0.3), 0.7); visivel(cxC, tcs - 0.15); pop(cxC, tcs - 0.15, 0.7)
tr = caminhao_entrega("camC", (X + 0.5, 1.1, 0.0), 0.9); visivel(tr, tdp)
mover(tr, tvai - 0.1, tlj, (X + 1.3, 1.1, 0.0), (X + 0.5, 1.1, 0.0))
mover(cxC, tdp, tdp + 0.3, (X + 0.23, 1.1, 1.36)); mover(cxC, tvai - 0.1, tlj, (X + 1.03, 1.1, 1.36))
mover(cxC, tlj + 0.1, tlj + 0.45, (X + 2.5, 1.3, 0.3))
sC = seta3d("setaC", 1.4, AMARELO); sC.location = (X + 1.1, 1.5, 3.25); sC.rotation_euler = (0, math.radians(90), 0); visivel(sC, tvai - 0.2, tcli - 0.2); pop(sC, tvai - 0.2, 0.45)
tCl = texto3d("tCliente", "CLIENTE = LOJA", (X + 1.1, 1.3, ZT), 0.3, AMARELO, 0.1); visivel(tCl, tcli - 0.15); pop(tCl, tcli - 0.15, 1.0)
xC = xis("xC", (X - 0.45, 1.0, 3.3), 0.9); visivel(xC, tvc - 0.2); pop(xC, tvc - 0.2, 1.0)
pxC = pixel("pixelC", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxC["raiz"], 16); respirar(pxC, t0 - 0.3, t1 + 0.3)
apontar(pxC, tdp - 0.2, 1.0, "D", 40); apontar(pxC, tlj - 0.2, 1.0, "D", 70); pensar(pxC, tcli - 0.1, 1.0); espanto(pxC, tvc - 0.1, 1.0)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tvai - 0.2, (CX + 0.25, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA D (x = 120) — prateleira: caixas paradas já contam (+1 na CONTA); caixa DEVOLVIDO e RECONDICIONADO voltam e somam (bloco 3)
# =====================================================================
zona_ini()
t0, t1 = S[3]; X = 120; CX = X + 0.9
sala("D", X, (0.60, 0.50, 0.90, 1), (0.45, 0.36, 0.72, 1), (0.30, 0.36, 0.72, 1))
tcx = T(3, "caixa"); tpr = T(3, "prateleira"); ten = T(3, "entrou"); tct = T(3, "conta"); tnt = T(3, "nota"); tdv = T(3, "devolvido"); trc = T(3, "recondicionado"); tsm = T(3, "soma")
for o in prateleira("prtD", X + 0.55, 1.8, 1.0): visivel(o, t0 - 0.3)
for k in range(3):
    cx_ = caixote(_id("cxD"), (X - 0.05 + 0.6 * k, 1.75, 1.36), 0.68); visivel(cx_, t0 - 0.3); pop(cx_, tcx - 0.15 + 0.08 * k, 0.68)
pD, rD = painel("painelD", X + 2.25, 3.35, "CONTA", AMARELO)
for o in (pD, rD): visivel(o, ten - 0.2); pop(o, ten - 0.2, 1.0)
valores(X + 2.25, 3.35, [(ten - 0.2, tsm - 0.1, "+3", VERDE), (tsm - 0.1, None, "+5", VERDE)])
ckD = check("ckD", (X + 2.25, 1.4, 2.4), 0.7); visivel(ckD, tct - 0.1, tnt - 0.2); pop(ckD, tct - 0.1, 0.7)
dv = caixote("cxDev", (X + 3.4, 1.6, 2.21), 0.68, (0.70, 0.55, 0.42, 1)); visivel(dv, tdv - 0.25)
mover(dv, tdv - 0.25, tdv + 0.25, (X - 0.05, 1.75, 2.21))
ldv = texto3d("lDev", "DEVOLVIDO", (X + 0.55, 1.3, 3.25), 0.24, LARANJA, 0.06); visivel(ldv, tdv - 0.1, trc - 0.15); pop(ldv, tdv - 0.1, 1.0)
rc = caixote("cxRec", (X + 3.4, 1.6, 2.21), 0.68); visivel(rc, trc - 0.25)
mover(rc, trc - 0.25, trc + 0.25, (X + 0.55, 1.75, 2.21))
lrc = texto3d("lRec", "RECONDICIONADO", (X + 0.55, 1.3, 3.25), 0.22, CIANO, 0.06); visivel(lrc, trc - 0.15); pop(lrc, trc - 0.15, 1.0)
tNs = texto3d("tNota", "NOTA DA SONY", (X + 0.55, 1.3, ZT), 0.24, BRANCO, 0.08); visivel(tNs, tnt - 0.15); pop(tNs, tnt - 0.15, 1.0)
pxD = pixel("pixelD", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxD["raiz"], 16); respirar(pxD, t0 - 0.3, t1 + 0.3)
apontar(pxD, tpr - 0.2, 1.1, "D", 45); comemorar(pxD, ten - 0.1, 1.1); pensar(pxD, tnt - 0.1, 1.0); espanto(pxD, tdv - 0.1, 1.0); apontar(pxD, tsm - 0.2, 1.0, "D", 70)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tdv - 0.3, (CX + 0.3, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA E (x = 160) — venda de verdade: caixa registradora (BIP), cliente leva o console; OUTRA CONTA; lupa da pesquisa (bloco 4)
# =====================================================================
zona_ini()
t0, t1 = S[4]; X = 160; CX = X + 0.9
sala("E", X, (0.98, 0.70, 0.55, 1), (0.85, 0.52, 0.40, 1), (0.30, 0.55, 0.60, 1))
tvd = T(4, "venda"); tps_ = T(4, "passa"); tcxa = T(4, "caixa"); tou = T(4, "outra"); tme = T(4, "medida"); tlo = T(4, "lojas"); tpe = T(4, "pesquisa")
balcao = caixa("balcaoE", (X + 1.0, 1.6, 0.75), (2.6, 0.9, 1.5), (0.55, 0.40, 0.30, 1)); liso(balcao)
rg = registradora("regE", (X + 1.6, 1.6, 1.8), 1.0)
cxE = caixote("cxE", (X - 0.1, 1.5, 1.78), 0.7); visivel(cxE, t0 - 0.3, tou)
mover(cxE, tps_ - 0.2, tcxa + 0.1, (X + 0.85, 1.5, 1.78))
bip = texto3d("tBip", "BIP!", (X + 1.6, 1.3, 3.0), 0.3, VERDE, 0.08); visivel(bip, tcxa, tou - 0.1); pop(bip, tcxa, 1.0)
cli = pessoa("cliE", (X + 2.55, 1.2, 0.0), ROSA, 1.1); visivel(cli, t0 - 0.3)
tVv = texto3d("tVendaV", "VENDA DE VERDADE", (X + 1.0, 1.3, ZT), 0.27, VERDE, 0.08); visivel(tVv, tvd - 0.15, tou - 0.15); pop(tVv, tvd - 0.15, 1.0)
tOc = texto3d("tOutra", "OUTRA CONTA", (X + 1.0, 1.3, ZT), 0.3, AMARELO, 0.08); visivel(tOc, tou - 0.15); pop(tOc, tou - 0.15, 1.0)
lp = lupa("lupaE", (X + 0.6, 1.2, 2.9), 0.9); visivel(lp, tme - 0.15); pop(lp, tme - 0.15, 0.9)
mover(lp, tlo, tpe + 0.4, (X + 1.5, 1.2, 2.9))
for k in range(3):
    gr = caixa(_id("grE"), (X + 0.15 + 0.3 * k, 1.35, 2.05 + 0.15 * k), (0.2, 0.05, 0.35 + 0.3 * k), [AZUL, ROXO, VERDE][k]); gr.location.z = 1.5 + (0.35 + 0.3 * k) / 2
    visivel(gr, tpe - 0.15 + 0.07 * k); pop(gr, tpe - 0.15 + 0.07 * k, 1.0)
pxE = pixel("pixelE", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxE["raiz"], 16); respirar(pxE, t0 - 0.3, t1 + 0.3)
apontar(pxE, tvd - 0.2, 1.1, "D", 50); comemorar(pxE, tcxa, 1.0); pensar(pxE, tou - 0.1, 1.0); apontar(pxE, tpe - 0.3, 1.0, "D", 60)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tme - 0.2, (CX + 0.25, 1.8), "geral", altura=2.4); plano(t1 - 0.05, (CX + 0.25, 1.8), "geral", altura=2.4)
zona_fim([(t0 - 0.3, t1 + 0.3)])

# =====================================================================
# ZONA F (x = 200) — números: barra 98 -> 100 MI em 6 semanas; ranking PS2 / PS4 / PS1 / PS5 (4º); taça no PS2 (bloco 5)
# =====================================================================
zona_ini()
t0, t1 = S[5]; X = 200; CX = X + 0.9
sala("F", X, (0.55, 0.72, 0.98, 1), (0.40, 0.56, 0.85, 1), (0.95, 0.75, 0.40, 1))
ttr = T(5, "trinta"); t98 = T(5, "oito"); tsm6 = T(5, "semanas"); tch = T(5, "chegou"); tqu = T(5, "quarto"); tma = T(5, "marca"); tcp = T(5, "campeão"); tps2 = T(5, "dois"); t160 = T(5, "sessenta")
fase1 = (t0 - 0.3, tqu - 0.2)
cl2 = cal("calF", (X - 0.05, 1.6, 3.3), "30", "SET", 0.85); visivel(cl2, *fase1); pop(cl2, ttr - 0.15, 0.85)
mF, bF, _ = barra("barraF", X + 1.0, 1.7, 1.2, 2.2, 0.8, VERDE); visivel(mF, *fase1); visivel(bF, *fase1)
encher(bF, ttr, t98, 0.02, 0.98); encher(bF, tsm6, tch + 0.3, 0.98, 1.0)
v98 = texto3d("v98", "~98 MI", (X + 2.15, 1.4, 2.6), 0.3, BRANCO, 0.08); visivel(v98, t98 - 0.1, tch - 0.1); pop(v98, t98 - 0.1, 1.0)
v100 = texto3d("v100", "100 MI", (X + 2.15, 1.4, 2.6), 0.36, AMARELO, 0.1); visivel(v100, tch - 0.1, fase1[1]); pop(v100, tch - 0.1, 1.0)
rl, pv = relogio("relF", (X + 2.15, 1.5, 1.75), 0.7); visivel(rl, tsm6 - 0.2, fase1[1]); pop(rl, tsm6 - 0.2, 0.7)
key(pv, "rotation_euler", tsm6, (0, 0, 0)); key(pv, "rotation_euler", tch + 0.5, (0, math.radians(540), 0))
t6s = texto3d("t6sem", "6 SEMANAS", (X + 1.0, 1.3, ZT), 0.28, BRANCO, 0.08); visivel(t6s, tsm6 - 0.15, fase1[1]); pop(t6s, tsm6 - 0.15, 1.0)
# ranking: alturas proporcionais (160 / 117 / 102,4 / 100) — escala 1,6 m por 100 mi
RK = [("PS2", 160, OURO), ("PS4", 117, AZUL), ("PS1", 102.4, CINZA), ("PS5", 100, VERDE)]
for k, (nm, val, cor) in enumerate(RK):
    x_ = X - 0.15 + 0.78 * k; h = 1.6 * val / 100
    mR, bR, _ = barra(_id("rk"), x_, 1.7, 1.1, h, 0.55, cor); visivel(mR, tqu - 0.2); visivel(bR, tqu - 0.2)
    encher(bR, tqu - 0.2 + 0.1 * k, tqu + 0.4 + 0.1 * k, 0.02, 1.0)
    lb = texto3d(_id("rkL"), nm, (x_, 1.5, 1.1 + h - 0.25), 0.2, ESCURO if nm == "PS2" else BRANCO, 0.05); visivel(lb, tqu - 0.2); pop(lb, tqu - 0.2 + 0.1 * k, 1.0)
t4 = texto3d("t4o", "4º", (X - 0.15 + 0.78 * 3, 1.3, 3.3), 0.55, VERDE, 0.1); visivel(t4, tma - 0.3); pop(t4, tma - 0.3, 1.0)
tc = taca("tacaF", (X - 0.15, 1.7, 3.85), 0.45); visivel(tc, tcp - 0.15); pop(tc, tcp - 0.15, 0.55)
t160o = texto3d("t160", "160 MI+", (X + 1.0, 1.3, 3.75), 0.28, OURO, 0.08); visivel(t160o, t160 - 0.2); pop(t160o, t160 - 0.2, 1.0)
pxF = pixel("pixelF", (CX - 1.6, 0.4, 0), escala=PX); girarZ(pxF["raiz"], 16); respirar(pxF, t0 - 0.3, t1 + 0.3)
apontar(pxF, ttr - 0.2, 1.0, "D", 40); comemorar(pxF, tch - 0.1, 1.2); apontar(pxF, tqu - 0.1, 1.1, "D", 60); espanto(pxF, tcp - 0.1, 1.1)
plano(t0, (CX + 0.2, 1.8), "geral", altura=2.35); plano(tqu - 0.25, (CX + 0.3, 1.8), "geral", altura=2.45); plano(t1 - 0.05, (CX + 0.3, 1.8), "geral", altura=2.45)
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


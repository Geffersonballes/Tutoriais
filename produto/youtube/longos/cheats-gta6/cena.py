"""Longo 3D ORIGINAL do YouTube Peça por Peça — "Como os Cheats do GTA 6 Quebram o Jogo por Dentro (em 3D)" (dom 13/12/2026).
Estilo C (cartoon 3D, mascote Pixel, visual nível 2 do tiktok-geopolitica/motor/cartoon.py, SEM editá-lo), 16:9 1920x1080.
Direção visual do dono (BRIEF_DONO.md): avenida ensolarada genérica estilo Miami/anos 80 (sem marca), controle genérico
com botões acendendo, rua abrindo em wireframe neon, tanque se materializando em blocos; caixa de engrenagens
FÍSICA/ECONOMIA/MEMÓRIA com alavanca e medidor de RAM, carros surgindo e sumindo; rua com bonecos, caixas de decisão,
escudo e viaturas flutuando; cofre do SAVE com etiqueta vermelha e cadeado no troféu; linha do tempo retrô x moderno;
fecho no pôr do sol com ~20 s de espaço limpo para a tela final do YouTube.
Sem marcas reais (nada de logo de editora ou console), sem arma disparando, sem sangue. A cena só escreve rótulos
curtos presos em objetos; títulos, frases, legenda e cartões ficam com o compor.py.
Troca de plano a cada 5 a 8 s (lista TOMADAS de cada zona: corte seco entre tomadas, câmera em leve movimento dentro).

Uso (cwd qualquer; a pasta é a deste arquivo):
  blender -b -P cena.py -- quadros                  -> imprime "FRAMES N"
  blender -b -P cena.py -- render 1 N               -> quadros PNG em frames/00001.png… (pula os prontos; é o que o
                                                       worker do PC roda nos pedidos "parte1")
  blender -b -P cena.py -- <pasta> preview t1,t2    -> stills em preview/p_<t>.jpg (PCT=33 padrão; prévia na nuvem)
Ambiente: QUALIDADE=pc (PC do dono; 8 amostras, igual aos Shorts), AMOSTRAS=n, PCT=n (só prévia)."""
import bpy, bmesh, sys, os, json, math, random, re, unicodedata
A = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.join(A, "..", "..", "..", "..", "tiktok-geopolitica", "motor")
sys.path.insert(0, os.path.abspath(MOTOR))
from lowpoly import *
from lowpoly import _id
from cartoon import *
import cartoon as _ct

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["quadros"]
LEG = json.load(open(os.path.join(A, "legendas.json"), encoding="utf-8"))
BLOCOS = json.load(open(os.path.join(A, "blocos.json"), encoding="utf-8"))
FIM_NARR = BLOCOS[-1]["fim"]
TELA_FINAL = 20.0                       # tela final do YouTube (cards): 20 s finais, começa ~na fala "clica no vídeo aqui do lado"
FIM = round(FIM_NARR + 15.2, 2)         # vídeo termina ~15 s depois da última fala; a tela final cobre os 20 s finais
_norm = lambda s: re.sub(r"[^a-z0-9-]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def T(i, palavra, n=0):
    hits = [x["s"] for x in LEG if x["seg"] == i and _norm(x["w"]) == _norm(palavra)]
    if not hits: hits = [x["s"] for x in LEG if x["seg"] == i and _norm(palavra) in _norm(x["w"])]
    if not hits: raise SystemExit(f"palavra não achada no bloco {i}: {palavra}")
    return hits[min(n, len(hits) - 1)]
B = [(b["inicio"], b["fim"]) for b in BLOCOS]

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

def girar_ponteiro(pv, t0, t1, voltas=2.0):
    key(pv, "rotation_euler", t0, (0, 0, 0)); key(pv, "rotation_euler", t1, (0, math.radians(360 * voltas), 0))

def andar_x(ob, t0, t1, x0, x1):
    p = tuple(ob.location); key(ob, "location", t0, (x0, p[1], p[2]), interp="LINEAR"); key(ob, "location", t1, (x1, p[1], p[2]), interp="LINEAR")

def estrela(nome, loc, s=1.0, cor=OURO):
    """Estrela de 5 pontas achatada (reputação)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(5):
        a = math.radians(90 + k * 72)
        p = cilindro(_id("esP"), (0, 0, 0), 0.13, 0.42, cor, seg=3, r2=0.0, unico="es" + str(cor[:3])); filho(v, p)
        p.location = (0.2 * math.cos(a), 0, 0.2 * math.sin(a)); p.rotation_euler = (0, -a + math.radians(90), 0); p.scale = (1, 0.4, 1)
    c = cilindro(_id("esC"), (0, 0, 0), 0.22, 0.1, cor, seg=10, unico="es" + str(cor[:3])); filho(v, c); c.rotation_euler = (math.radians(90), 0, 0)
    BRILHO.append(mat(cor, "es" + str(cor[:3])))
    return v

def subir(ob, t0, t1, dz):
    p = tuple(ob.location); key(ob, "location", t0, p); key(ob, "location", t1, (p[0], p[1], p[2] + dz))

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


def coracao(nome, loc, s=1.0, cor=ROSA):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx in (-0.13, 0.13):
        e = esfera(_id("ccE"), (0, 0, 0), 0.19, cor, sub=2, unico="cc" + str(cor[:3])); filho(v, e); e.location = (dx, 0, 0.08); e.scale = (1, 0.5, 1); liso(e)
    d = caixa(_id("ccD"), (0, 0, 0), (0.34, 0.18, 0.34), cor, unico="cc" + str(cor[:3])); filho(v, d); d.location = (0, 0, -0.1); d.rotation_euler = (0, math.radians(45), 0)
    BRILHO.append(mat(cor, "cc" + str(cor[:3])))
    return v


# ================================================================= modelos novos desta cena (genéricos, sem marca)
NEON = []                                   # materiais com emissão forte (wireframe, raio, grade)
VERDE_M = (0.36, 0.50, 0.30, 1); OLIVA_E = (0.26, 0.36, 0.22, 1); MAGENTA = (1.0, 0.25, 0.80, 1)
ASFALTO = (0.30, 0.31, 0.36, 1); CALCADA = (0.92, 0.86, 0.76, 1); AREIA = (0.98, 0.86, 0.62, 1)
PASTEIS = [(1.0, 0.62, 0.72, 1), (0.45, 0.86, 0.84, 1), (1.0, 0.88, 0.48, 1), (0.72, 0.62, 0.98, 1), (1.0, 0.74, 0.52, 1)]
SALA_PAREDE = (0.10, 0.13, 0.30, 1); SALA_PISO = (0.08, 0.10, 0.22, 1)

def neon_mat(cor, nome):
    m = mat(cor, "neon_" + nome); NEON.append(m); return m

def grade_neon(nome, loc, tam=(40, 30), passo=1.5, cor=CIANO, esp=0.035):
    """Grade de linhas de luz (plano subdividido + modificador Wireframe)."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=max(1, int(tam[0] / passo)), y_segments=max(1, int(tam[1] / passo)), size=0.5)
    bmesh.ops.scale(bm, vec=Vector((tam[0], tam[1], 1)), verts=bm.verts)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(ob); ob.location = loc
    md = ob.modifiers.new("fio", "WIREFRAME"); md.thickness = esp; md.use_replace = True
    ob.data.materials.append(neon_mat(cor, nome)); return ob

def caixa_fio(nome, loc, dim, cor=CIANO, esp=0.05):
    """Contorno neon de um bloco (o 'wireframe' do jogo por dentro)."""
    ob = caixa(nome, loc, dim, cor, unico="fio_" + nome)
    md = ob.modifiers.new("fio", "WIREFRAME"); md.thickness = esp; md.use_replace = True
    ob.data.materials.clear(); ob.data.materials.append(neon_mat(cor, nome)); return ob

def sala_escura(nome, X, prof=6.0, larg=34):
    """Sala 'dentro do motor': piso escuro com grade neon, parede alta ao fundo e paredes laterais."""
    caixa(nome + "Piso", (X, 4, -0.1), (larg, 30, 0.2), SALA_PISO)
    caixa(nome + "Fundo", (X, prof + 0.2, 7.5), (larg, 0.4, 15), SALA_PAREDE)
    for sx in (-1, 1):
        caixa(_id(nome + "Lado"), (X + sx * larg / 2, -4, 7.5), (0.4, 24, 15), SALA_PAREDE)
    grade_neon(nome + "Grade", (X, 4, 0.01), (larg - 1, 29), 1.5, (0.20, 0.45, 1.0, 1), 0.03)
    for k in range(9):    # painéis de luz na parede (quebram a faixa lisa: anti-borda)
        p = caixa(_id(nome + "Pn"), (X - 14 + k * 3.5, prof - 0.02, 5.5 + (k % 3) * 1.6), (2.2, 0.06, 0.18), CIANO if k % 2 else MAGENTA,
                  unico="pn" + ("c" if k % 2 else "m"))
        NEON.append(p.data.materials[0])
    caixa(nome + "Friso", (X, prof - 0.05, 0.25), (larg, 0.08, 0.08), CIANO, unico="pnc")

def palmeira(nome, loc, s=1.0, alt=4.2):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for k in range(6):
        t = cilindro(_id("plT"), (0, 0, 0), 0.16 - k * 0.012, alt / 6 + 0.05, (0.62, 0.45, 0.28, 1), seg=8, unico="plT"); filho(v, t)
        t.location = (0.05 * k * k * 0.1, 0, alt / 12 + k * alt / 6)
    for k in range(7):
        a = k * 2 * math.pi / 7
        fo = caixa(_id("plF"), (0, 0, 0), (1.9, 0.5, 0.06), (0.22, 0.70, 0.36, 1), unico="plF"); filho(v, fo)
        fo.location = (0.9 * math.cos(a), 0.9 * math.sin(a), alt - 0.15); fo.rotation_euler = (0, math.radians(22), a)
    return v

def predio_deco(nome, loc, w, h, cor, d=4.0):
    """Prédio art déco genérico (sem letreiro): faixas brancas, janelas e friso neon no topo."""
    v = vazio(nome, loc)
    c = caixa(_id("pdC"), (0, 0, 0), (w, d, h), cor, unico="pd" + str(cor[:3])); filho(v, c); c.location = (0, 0, h / 2)
    for k in range(int(h // 1.6)):
        fx = caixa(_id("pdF"), (0, 0, 0), (w + 0.06, 0.08, 0.16), BRANCO, unico="pdF"); filho(v, fx); fx.location = (0, -d / 2 - 0.02, 1.2 + k * 1.6)
        for j in range(max(1, int(w // 1.4))):
            ja = caixa(_id("pdJ"), (0, 0, 0), (0.6, 0.06, 0.7), (0.55, 0.85, 1.0, 1), unico="pdJ"); filho(v, ja)
            ja.location = (-w / 2 + 0.8 + j * (w - 1.6) / max(1, int(w // 1.4) - 1 or 1), -d / 2 - 0.03, 0.75 + k * 1.6)
    nf = caixa(_id("pdN"), (0, 0, 0), (w, 0.1, 0.14), MAGENTA if int(w * 10) % 2 else CIANO, unico="pdN" + str(int(w * 10) % 2)); filho(v, nf)
    nf.location = (0, -d / 2 - 0.05, h - 0.2); NEON.append(nf.data.materials[0])
    return v

def avenida(nome, X, tiles=False, baixo=False):
    """Avenida ensolarada genérica estilo Miami anos 80: asfalto (em lajotas, para 'abrir'), faixas, calçada, prédios
    pastel, palmeiras. Devolve a lista de lajotas do asfalto."""
    lajotas = []
    if tiles:
        for i in range(-9, 10):
            for j in range(4):
                lj = caixa(_id(nome + "lj"), (X + i * 2.0, -1.0 + j * 2.0, -0.1), (2.0, 2.0, 0.2), ASFALTO, unico="asfalto"); lajotas.append(lj)
    else:
        caixa(nome + "Asf", (X, 3.0, -0.1), (60, 8, 0.2), ASFALTO, unico="asfalto")
    caixa(nome + "AsfF", (X, -12, -0.1), (60, 18, 0.2), ASFALTO, unico="asfalto")
    for i in range(-9, 10):
        caixa(_id(nome + "fx"), (X + i * 2.0, 2.0, 0.005), (1.0, 0.18, 0.02), (1.0, 0.92, 0.55, 1), unico="faixaA")
    caixa(nome + "Calc", (X, 8.2, 0.05), (60, 4.4, 0.3), CALCADA)
    caixa(nome + "Meio", (X, 6.1, 0.12), (60, 0.25, 0.25), BRANCO)
    for k, x in enumerate(range(-24, 25, 6)):
        cor = PASTEIS[k % len(PASTEIS)]
        predio_deco(_id(nome + "pd"), (X + x, 13 + (k % 2) * 1.5, 0), 5.0, (2.6 + (k % 3) * 0.9) if baixo else (6.5 + (k % 3) * 2.4), cor)
    for x in range(-21, 22, 6):
        palmeira(_id(nome + "palm"), (X + x, 8.6, 0.2), 1.0 + 0.1 * (x % 3))
    return lajotas

def nuvem_c(nome, loc, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    for dx, dz, r in ((-1.0, 0, 0.9), (0, 0.3, 1.2), (1.1, 0, 0.9)):
        b = esfera(_id("nv"), (0, 0, 0), r, (1, 1, 1, 1), sub=2, unico="nuvemC"); filho(v, b); b.location = (dx, 0, dz); b.scale = (1, 0.6, 0.8); liso(b)
    return v

def controle(nome, loc, s=1.0):
    """Controle de videogame GENÉRICO (sem símbolos de console): corpo, pegadores, direcional e 4 botões coloridos.
    Devolve (raiz, [materiais dos botões])."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    corpo = caixa(_id("ctC"), (0, 0, 0), (2.4, 0.5, 1.0), (0.16, 0.17, 0.22, 1), unico="ctC"); filho(v, corpo); liso(corpo)
    for sx in (-1, 1):
        g = capsula(_id("ctG"), (0, 0, 0), 0.38, 0.5, (0.16, 0.17, 0.22, 1), unico="ctC"); filho(v, g); g.location = (sx * 0.95, 0, -0.55); g.rotation_euler = (0, math.radians(sx * 20), 0)
    for dx, dz, w, h in ((-0.75, 0.05, 0.5, 0.16), (-0.75, 0.05, 0.16, 0.5)):
        d = caixa(_id("ctD"), (0, 0, 0), (w, 0.12, h), (0.30, 0.32, 0.38, 1), unico="ctD"); filho(v, d); d.location = (dx, -0.28, dz)
    cores = [CIANO, MAGENTA, (0.55, 1.0, 0.25, 1), LARANJA]
    mats = []
    for k, (dx, dz) in enumerate(((0.75, 0.3), (1.0, 0.05), (0.75, -0.2), (0.5, 0.05))):
        b = cilindro(_id("ctB"), (0, 0, 0), 0.1, 0.12, cores[k], seg=16, unico=f"btn{nome}{k}"); filho(v, b)
        b.location = (dx, -0.28, dz); b.rotation_euler = (math.radians(90), 0, 0); mats.append(b.data.materials[0])
    for sx in (-1, 1):
        an = cilindro(_id("ctA"), (0, 0, 0), 0.17, 0.14, (0.30, 0.32, 0.38, 1), seg=16, unico="ctD"); filho(v, an)
        an.location = (sx * 0.3, -0.28, -0.25); an.rotation_euler = (math.radians(90), 0, 0)
    return v, mats

def tanque(nome, loc, s=1.0):
    """Tanque de desenho em BLOCOS (para se materializar peça por peça). Não atira. Devolve (raiz, [blocos])."""
    v = vazio(nome, loc); v.scale = (s, s, s); bl = []
    def b(dim, p, cor, un):
        o = caixa(_id("tq"), (0, 0, 0), dim, cor, unico=un); filho(v, o); o.location = p; bl.append(o); return o
    for sy in (-1, 1): b((3.6, 0.55, 0.6), (0, sy * 0.85, 0.3), OLIVA_E, "tqE")
    b((3.2, 1.6, 0.6), (0, 0, 0.75), VERDE_M, "tqV")
    b((1.0, 1.7, 0.35), (1.3, 0, 0.62), VERDE_M, "tqV")
    b((1.7, 1.3, 0.6), (-0.2, 0, 1.35), VERDE_M, "tqV")
    can = cilindro(_id("tqK"), (0, 0, 0), 0.12, 2.0, OLIVA_E, seg=10, unico="tqE"); filho(v, can)
    can.location = (1.6, 0, 1.4); can.rotation_euler = (0, math.radians(90), 0); bl.append(can)
    b((0.5, 0.5, 0.25), (-0.4, 0.2, 1.75), OLIVA_E, "tqE")
    for k in range(5):
        r = cilindro(_id("tqR"), (0, 0, 0), 0.26, 1.95, ESCURO, seg=12, unico="tqR"); filho(v, r)
        r.location = (-1.4 + k * 0.7, 0, 0.3); r.rotation_euler = (math.radians(90), 0, 0); bl.append(r)
    return v, bl

def materializar(blocos, t0, passo=0.18, raiz_loc=None):
    """Cada bloco nasce com um 'fantasma' neon e cresce (efeito de montar o modelo em blocos)."""
    for k, o in enumerate(blocos):
        tk = t0 + k * passo
        s0 = tuple(o.scale)
        o.scale = (0.001,) * 3; o.keyframe_insert("scale", frame=max(1, f(tk) - 1))
        o.scale = tuple(x * 1.2 for x in s0); o.keyframe_insert("scale", frame=f(tk + 0.12))
        o.scale = s0; o.keyframe_insert("scale", frame=f(tk + 0.25))

def engrenagem(nome, loc, r=1.0, cor=AMARELO, dentes=12, esp=0.32):
    """Engrenagem de frente para a câmera (gira no eixo Y). Devolve o pivô."""
    v = vazio(nome, loc)
    d = cilindro(_id("egD"), (0, 0, 0), r, esp, cor, seg=32, unico="eg" + str(cor[:3])); filho(v, d); d.rotation_euler = (math.radians(90), 0, 0); liso(d)
    for k in range(dentes):
        a = k * 2 * math.pi / dentes
        t = caixa(_id("egT"), (0, 0, 0), (0.26 * r, esp, 0.3 * r), cor, unico="eg" + str(cor[:3])); filho(v, t)
        t.location = ((r + 0.1 * r) * math.cos(a), 0, (r + 0.1 * r) * math.sin(a)); t.rotation_euler = (0, -a, 0)
    h = cilindro(_id("egH"), (0, 0, 0), 0.28 * r, esp + 0.1, ESCURO, seg=16, unico="egH"); filho(v, h); h.rotation_euler = (math.radians(90), 0, 0)
    return v

def girar_y(ob, t0, t1, rps=0.25):
    key(ob, "rotation_euler", t0, (0, 0, 0), interp="LINEAR"); key(ob, "rotation_euler", t1, (0, 2 * math.pi * rps * (t1 - t0), 0), interp="LINEAR")

def girar_z(ob, t0, t1, rps=0.25):
    key(ob, "rotation_euler", t0, (0, 0, 0), interp="LINEAR"); key(ob, "rotation_euler", t1, (0, 0, 2 * math.pi * rps * (t1 - t0)), interp="LINEAR")

def rotulo(nome, txt, loc, s=0.36, cor_txt=BRANCO, cor_placa=ESCURO, larg=None):
    """Placa curta com texto (só etiqueta de objeto, até 12 caracteres)."""
    assert len(txt) <= 12, txt
    v = vazio(nome, loc)
    w = larg or (0.62 * s * len(txt) + 0.4)
    p = caixa(_id("rtP"), (0, 0, 0), (w, 0.08, s * 1.5), cor_placa, unico="rt" + str(cor_placa[:3])); filho(v, p)
    t = texto3d(_id("rtT"), txt, (0, 0, 0), s, cor_txt, 0.03); filho(v, t); t.location = (0, -0.07, 0)
    return v

def lampada(nome, loc, cor=VERDE, r=0.22):
    l = esfera(nome, loc, r, cor, sub=2, unico="lamp" + nome); liso(l)
    return l, l.data.materials[0]

def raio(nome, pts, cor=CIANO, esp=0.09):
    """Raio neon em zigue-zague passando pelos pontos."""
    v = vazio(nome, pts[0])
    for a, b2 in zip(pts, pts[1:]):
        a, b2 = Vector(a), Vector(b2); m = (a + b2) / 2; d = b2 - a
        s = caixa(_id("rai"), (0, 0, 0), (d.length, esp, esp), cor, unico="raio" + nome); filho(v, s)
        s.location = m - Vector(pts[0]); s.rotation_euler = (0, -math.atan2(d.z, math.hypot(d.x, d.y)), math.atan2(d.y, d.x))
    NEON.append(mat(cor, "raio" + nome)); return v

def pente_ram(nome, loc, s=1.0):
    """Pente de memória genérico: placa verde, chips pretos, contatos dourados."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    p = caixa(_id("rmP"), (0, 0, 0), (2.6, 0.08, 0.8), CHIPV, unico="rmP"); filho(v, p)
    for k in range(6):
        c = caixa(_id("rmC"), (0, 0, 0), (0.32, 0.1, 0.4), ESCURO, unico="rmC"); filho(v, c); c.location = (-1.05 + k * 0.42, -0.06, 0.08)
    for k in range(16):
        g = caixa(_id("rmG"), (0, 0, 0), (0.08, 0.1, 0.14), OURO, unico="rmG"); filho(v, g); g.location = (-1.2 + k * 0.16, -0.02, -0.36)
    return v

def carro_retro(nome, loc, cor=ROXO, s=1.0):
    """Carro 'pixelado' com asas (o cheat clássico de carro voador)."""
    v = carrinho(nome, loc, cor, s)
    for sy in (-1, 1):
        a = caixa(_id("asa"), (0, 0, 0), (1.2, 1.4, 0.08), BRANCO, unico="asa"); filho(v, a); a.location = (0, sy * 1.2, 0.85)
    return v

def barco(nome, loc, cor=BRANCO, s=1.0):
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = cilindro(_id("bcC"), (0, 0, 0), 0.6, 2.4, cor, seg=4, r2=0.3, unico="bcC"); filho(v, c); c.rotation_euler = (0, math.radians(90), 0); c.scale = (0.6, 1.0, 1.0); c.location = (0, 0, 0.3)
    cb = caixa(_id("bcB"), (0, 0, 0), (0.8, 0.6, 0.45), AZUL, unico="bcB"); filho(v, cb); cb.location = (-0.2, 0, 0.75)
    for sy in (-1, 1):
        a = caixa(_id("asa"), (0, 0, 0), (1.0, 1.2, 0.08), BRANCO, unico="asa"); filho(v, a); a.location = (0, sy * 1.0, 0.6)
    return v

def camera_icone(nome, loc, s=1.0):
    """Câmera de cinema genérica (o 'olho' do jogador)."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    c = caixa(_id("cmC"), (0, 0, 0), (0.7, 0.9, 0.55), ESCURO, unico="cmCx"); filho(v, c)
    l = cilindro(_id("cmL"), (0, 0, 0), 0.22, 0.4, CINZA, seg=16, unico="cmL"); filho(v, l); l.location = (0, 0.6, 0); l.rotation_euler = (math.radians(90), 0, 0)
    for dx in (-0.18, 0.2):
        r = cilindro(_id("cmR"), (0, 0, 0), 0.22, 0.12, CINZA_E, seg=16, unico="cmR"); filho(v, r); r.location = (dx, -0.1, 0.5); r.rotation_euler = (0, math.radians(90), 0)
    return v

def cone_fio(nome, loc, comp=6.0, abre=0.6, cor=AMARELO):
    """Cone de visão no chão (duas linhas neon + arco), apontando para +Y local."""
    v = vazio(nome, loc)
    for sx in (-1, 1):
        a = abre * sx
        s = caixa(_id("cnL"), (0, 0, 0), (0.07, comp, 0.04), cor, unico="cone" + nome); filho(v, s)
        s.location = (comp / 2 * math.sin(a), comp / 2 * math.cos(a), 0); s.rotation_euler = (0, 0, -a)
    NEON.append(mat(cor, "cone" + nome)); return v

def puff(nome, loc, t, n=6, cor=BRANCO):
    """Nuvenzinha de 'sumiu' (bolinhas que crescem e somem)."""
    for k in range(n):
        a = k * 2 * math.pi / n
        b2 = esfera(_id(nome), (loc[0] + 0.5 * math.cos(a), loc[1], loc[2] + 0.5 * math.sin(a)), 0.3, cor, sub=2, unico="puff"); liso(b2)
        visivel(b2, t, t + 0.7); pop(b2, t, 1.0, 0.25); sumir(b2, t + 0.4, 0.3)

def faisca(nome, loc, t, cor=AMARELO):
    e = estrela(nome, loc, 0.9, cor); visivel(e, t, t + 0.9); pop(e, t, 0.9, 0.2); return e

def barra_h(nome, loc, w=2.2, h=0.3, cor=VERDE):
    """Barra horizontal (vida): moldura + enchimento com pivô na esquerda (escala X)."""
    v = vazio(nome, loc)
    m = caixa(_id("bhM"), (0, 0, 0), (w + 0.16, 0.12, h + 0.16), ESCURO, unico="bhM"); filho(v, m)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.translate(bm, vec=Vector((0.5, 0, 0)), verts=bm.verts); bmesh.ops.scale(bm, vec=Vector((w, 0.14, h)), verts=bm.verts)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    fo = bpy.data.objects.new(nome + "F", me); bpy.context.collection.objects.link(fo); fo.parent = v; fo.location = (-w / 2, -0.04, 0)
    fo.data.materials.append(mat(cor, nome)); return v, fo

def pisca_cor(m, t0, t1, c1, c2, periodo=0.5):
    t = t0; k = 0
    while t < t1:
        cor_key(m, t, c1 if k % 2 == 0 else c2, "CONSTANT"); t += periodo / 2; k += 1
    cor_key(m, t1, c1, "CONSTANT")

def bandeira_x(nome, loc, s=1.0):
    """Bandeira quadriculada de chegada ('zerou a história')."""
    v = vazio(nome, loc); v.scale = (s, s, s)
    h = cilindro(_id("bqH"), (0, 0, 0), 0.05, 2.2, CINZA_E, seg=8, unico="bqH"); filho(v, h); h.location = (0, 0, 1.1)
    for i in range(4):
        for j in range(3):
            q = caixa(_id("bqQ"), (0, 0, 0), (0.3, 0.04, 0.3), BRANCO if (i + j) % 2 else ESCURO, unico="bq" + str((i + j) % 2)); filho(v, q)
            q.location = (0.2 + i * 0.3, 0, 1.95 - j * 0.3)
    return v

def tomadas(lista, fim):
    """Câmera em tomadas: [(t, loc0, alvo0, loc1, alvo1), ...]. Cada tomada vai de t até a próxima (corte seco),
    com movimento linear suave de (loc0, alvo0) para (loc1, alvo1)."""
    for k, (t0, l0, a0, l1, a1) in enumerate(lista):
        t1 = lista[k + 1][0] if k + 1 < len(lista) else fim
        for ob, v0, v1 in ((cam, l0, l1), (alvo, a0, a1)):
            ob.location = v0; ob.keyframe_insert("location", frame=f(t0))
            ob.location = v1; ob.keyframe_insert("location", frame=max(f(t0) + 1, f(t1) - 1))

def pixel_z(nome, loc, giro=0, escala=0.9):
    P = pixel(nome, loc, escala=escala); girarZ(P["raiz"], giro); return P

cam, alvo, _ck, _pl = camera_cartoon(26)
# zona A: gancho na avenida até "Hoje a gente…" (~25,5 s); zona B: caixa do motor (abertura + peça 1); C..F: peças 2–4 e fecho
ZA = (0.0, T(0, "hoje") - 0.1)
ZB = (ZA[1], B[2][0] - 0.1)
ZC = (ZB[1], B[3][0] - 0.1)
ZD = (ZC[1], B[4][0] - 0.1)
ZE = (ZD[1], B[5][0] - 0.1)
ZF = (ZE[1], FIM + 0.1)

# =====================================================================================================
# ZONA A (x = 0) — GANCHO: avenida ensolarada; controle com botões acendendo; bullet-time, rua abre em wireframe,
# tanque se materializa em blocos; Pixel aponta; pente de memória com "?"; carro clássico voador leva X
# =====================================================================================================
zona_ini(); X = 0; t0, t1 = ZA
laj = avenida("A", X, tiles=True)
for x, z, s in ((-14, 13, 1.4), (-3, 15, 1.8), (9, 12.5, 1.3), (18, 14.5, 1.6)):
    nuvem_c(_id("nvA"), (X + x, 30, z), s * 2.2)
solA = cilindro("solA", (X + 12, 34, 17), 3.0, 0.2, (1.0, 0.90, 0.45, 1), seg=40, unico="solA"); solA.rotation_euler = (math.radians(90), 0, 0); BRILHO.append(solA.data.materials[0])
for k, (x, y, cor) in enumerate(((-8, 3.4, AZUL), (6, 0.6, ROSA), (12, 3.4, AMARELO))):
    c = carrinho(_id("carA"), (X + x, y, 0), cor, 1.0); andar_x(c, t0, t1, X + x, X + x + (4 if k % 2 else -3))
ctl, ctl_mats = controle("controleA", (X - 0.5, -2.5, 2.0), 1.0)
key(ctl, "rotation_euler", 0.0, (math.radians(8), 0, math.radians(-6))); key(ctl, "rotation_euler", 9.8, (math.radians(-4), 0, math.radians(5)))
subir(ctl, 0.0, 9.8, 0.25)
sumir(ctl, T(0, "gravidade") + 0.6, 0.4)
# bullet-time: a rua abre em lajotas, por baixo a grade neon e os prédios em wireframe
t_ab = T(0, "ignora")
grade_neon("gradeA", (X, 2.5, -0.45), (40, 10), 1.0, CIANO, 0.04)
ordem = sorted(laj, key=lambda o: abs(o.location.x - X - 1) + abs(o.location.y - 2) * 0.6)
for k, lj in enumerate(ordem):
    tk = t_ab + 0.02 * k
    p = tuple(lj.location); key(lj, "location", tk, p); key(lj, "location", tk + 0.5, (p[0], p[1], p[2] - 2.5))
    lj.keyframe_insert("scale", frame=f(tk + 0.3)); lj.scale = (0.001,) * 3; lj.keyframe_insert("scale", frame=f(tk + 0.55)); lj.scale = (1, 1, 1)
for k, (x, w, h) in enumerate(((-9, 3, 5), (-3, 2.4, 3.6), (3.5, 2.6, 4.4), (9.5, 3, 6))):
    fz = caixa_fio(_id("fioA"), (X + x, 5.0, h / 2), (w, 2.4, h), CIANO if k % 2 else MAGENTA, 0.05)
    visivel(fz, t_ab + 0.4 + 0.15 * k); pop(fz, t_ab + 0.4 + 0.15 * k, 1.0)
tq, blocos = tanque("tanqueA", (X + 1.5, 2.4, 2.6), 1.0)
fant = caixa_fio("fantasmaA", (X + 1.5, 2.4, 3.4), (3.8, 2.0, 1.8), CIANO, 0.04)
visivel(fant, T(0, "tanque") - 0.4, T(0, "toneladas") + 0.8); pop(fant, T(0, "tanque") - 0.4, 1.0)
visivel(tq, T(0, "tanque") - 0.1); materializar(blocos, T(0, "tanque"), 0.11)
for k in range(8):   # flutua devagar no ar, sobre o asfalto aberto
    tq.location.z = 2.6 + (0.18 if k % 2 else 0); tq.keyframe_insert("location", index=2, frame=f(T(0, "tanque") + k * 1.6))
    tq.rotation_euler = (0, 0, math.radians(-12 + 4 * k)); tq.keyframe_insert("rotation_euler", frame=f(T(0, "tanque") + k * 1.6))
pxA = pixel_z("pixelA", (X - 3.6, 0.4, 0), 18)
key(pxA["raiz"], "location", T(0, "cria") - 0.8, (X - 8.5, 0.4, 0), interp="LINEAR"); key(pxA["raiz"], "location", T(0, "tanque") - 0.1, (X - 3.6, 0.4, 0))
respirar(pxA, t0, t1); apontar(pxA, T(0, "tanque") + 0.1, 2.8, "D", 55); espanto(pxA, T(0, "aconteceu") - 0.3, 1.0)
pensar(pxA, T(0, "mas") + 0.1, 3.0); apontar(pxA, T(0, "cortar") - 0.2, 1.8, "D", 70)
ram = pente_ram("ramA", (X - 0.6, 0.0, 1.9), 0.9); visivel(ram, T(0, "motor") - 0.2)
pop(ram, T(0, "motor") - 0.2, 0.9)
for k in range(6):
    key(ram, "rotation_euler", T(0, "explodir") + k * 0.12, (0, math.radians(4 if k % 2 else -4), 0), interp="CONSTANT")
iqA = interroga("iqA", (X + 1.1, -0.2, 2.6), 0.7); visivel(iqA, T(0, "memória") - 0.1); pop(iqA, T(0, "memória") - 0.1, 1.0)
crA = carro_retro("carroRetroA", (X - 6, 2.0, 4.2), ROXO, 0.9); visivel(crA, T(0, "por") - 0.3)
andar_x(crA, T(0, "por") - 0.3, ZA[1], X - 6, X + 5)
xA = xis("xisA", (X + 0.6, 1.4, 4.6), 1.6); visivel(xA, T(0, "cortar")); pop(xA, T(0, "cortar"), 1.0)
tomadas([
    (0.0, (X - 0.5, -6.6, 2.25), (X - 0.5, -2.5, 2.0), (X - 0.3, -5.9, 2.2), (X - 0.5, -2.5, 2.0)),
    (T(0, "coisa") - 0.2, (X, -11.5, 3.0), (X, 2, 2.3), (X + 1.2, -10.8, 2.8), (X + 0.4, 2, 2.3)),
    (t_ab - 0.1, (X - 7, -8.5, 2.6), (X + 1, 2.4, 2.0), (X + 4.5, -9.5, 3.4), (X + 1.2, 2.4, 2.4)),
    (T(0, "nada", 0) + 0.2, (X - 1.4, -7.6, 1.1), (X - 0.2, 2.0, 2.5), (X - 0.6, -7.0, 1.3), (X, 2.0, 2.6)),
    (T(0, "mas") - 0.1, (X - 2.0, -6.2, 2.4), (X - 1.6, 0.6, 1.9), (X - 1.6, -5.6, 2.3), (X - 1.4, 0.6, 1.9)),
    (T(0, "por") - 0.4, (X - 1, -9.5, 2.6), (X - 0.5, 2, 3.4), (X + 0.5, -9.0, 2.8), (X + 0.5, 2, 3.6)),
], ZA[1])
zona_fim([(t0 - 0.1, t1 + 0.1)])

# =====================================================================================================
# ZONA B (x = 60) — abertura "por dentro" + PEÇA 1 (o atalho na memória): caixa de engrenagens FÍSICA / ECONOMIA /
# MEMÓRIA, painel de checagens (MAPA/HORA/TRÁFEGO), alavanca CHEAT, porta dos fundos, raio neon, prateleira de
# modelos, medidor de RAM, carros surgindo e os de fora da câmera sumindo
# =====================================================================================================
zona_ini(); X = 60; t0, t1 = ZB
sala_escura("B", X)
tab = T(0, "abrir"); tde = T(0, "desmontar")
engs = [("FÍSICA", (X - 2.5, 3.2, 2.3), 1.05, AZUL, 0.22), ("ECONOMIA", (X, 3.4, 3.55), 0.95, AMARELO, -0.25), ("MEMÓRIA", (X + 2.4, 3.2, 2.2), 1.05, VERDE, 0.22)]
ENG = []
for txt, loc, r, cor, rps in engs:
    e = engrenagem(_id("engB"), loc, r, cor); ENG.append(e)
    girar_y(e, t0, t1, rps)
    rotulo(_id("rtB"), txt, (loc[0], loc[1] - 0.4, loc[2] - r - 0.55), 0.3, BRANCO, ESCURO)
caixa("caixaFundoB", (X, 3.9, 2.8), (8.6, 0.3, 5.0), (0.20, 0.22, 0.32, 1))
cad_b = cadeado("travaB", (X + 0.0, 2.8, 5.1), 1.0)
# caixa fechada que abre ("abrir o GTA 6 por dentro" / "desmontar")
tampa = vazio("tampaPivB", (X, 2.4, 0.0))
fr = caixa("frenteB", (0, 0, 0), (8.8, 0.25, 5.4), (0.86, 0.36, 0.30, 1)); filho(tampa, fr); fr.location = (0, 0, 2.7)
for k in range(4):
    pa = caixa(_id("parafB"), (0, 0, 0), (0.25, 0.1, 0.25), PRATA, unico="paraf"); filho(tampa, pa); pa.location = (-4 + 8 * (k % 2), -0.15, 0.4 + 4.6 * (k // 2))
key(tampa, "rotation_euler", tab - 0.05, (0, 0, 0)); key(tampa, "rotation_euler", tab + 0.7, (math.radians(-95), 0, 0))
visivel(tampa, t0, tde + 1.0)
for k, e in enumerate(ENG):
    p = tuple(e.location); key(e, "location", tde + 0.1 * k, (p[0], p[1] - 1.2, p[2] + 0.4)); key(e, "location", tde + 0.6 + 0.1 * k, p)
pxB = pixel_z("pixelB", (X - 4.6, 0.2, 0), 22); respirar(pxB, t0, t1)
acenar(pxB, B[1][0] + 0.1, 1.4); apontar(pxB, T(1, "regras") - 0.1, 1.4, "D", 50)
# painel de checagens (à direita)
pnB = placa("painelB", (X + 5.0, 2.4, 2.4), 2.4, 2.8, (0.16, 0.18, 0.28, 1), CIANO)
LB = []
for k, (txt, w) in enumerate((("MAPA", "mapa"), ("HORA", "horário"), ("TRÁFEGO", "tráfego"))):
    l, m = lampada(f"lampB{k}", (X + 4.2, 2.2, 3.3 - k * 0.85), CINZA, 0.24); LB.append(m)
    rotulo(_id("rtL"), txt, (X + 5.3, 2.25, 3.3 - k * 0.85), 0.24, BRANCO, (0.16, 0.18, 0.28, 1))
    cor_key(m, B[1][0], CINZA, "CONSTANT"); cor_key(m, T(1, w) + 0.1, VERDE, "CONSTANT")
    cor_key(m, T(1, "pula") + 0.25 * k, VERDE, "CONSTANT"); cor_key(m, T(1, "pula") + 0.25 * k + 0.05, CINZA, "CONSTANT")
pedB = cilindro("pedestalB", (X + 1.2, -0.2, 0.15), 1.4, 0.3, (0.25, 0.28, 0.40, 1), seg=24)
carB = carrinho("carroB", (X + 1.2, -0.2, 0.3), AZUL, 0.9); visivel(carB, T(1, "carrega") - 0.1, T(1, "quando") + 0.2); pop(carB, T(1, "carrega") - 0.1, 0.9)
# alavanca CHEAT
alB = vazio("alavancaB", (X - 2.4, -0.6, 0.0))
bs = caixa("alBase", (0, 0, 0), (1.1, 0.8, 0.5), ESCURO); filho(alB, bs); bs.location = (0, 0, 0.25)
pv = vazio("alPiv"); filho(alB, pv); pv.location = (0, 0, 0.5)
hs = cilindro("alHaste", (0, 0, 0), 0.07, 1.3, PRATA, seg=10); filho(pv, hs); hs.location = (0, 0, 0.65)
kn = esfera("alBola", (0, 0, 0), 0.22, VERMELHO, sub=2); filho(pv, kn); kn.location = (0, 0, 1.3); liso(kn)
rotulo("rtCheatB", "CHEAT ON", (X - 2.4, -1.05, 0.28), 0.2, BRANCO, VERMELHO)
key(pv, "rotation_euler", T(1, "ativa") - 0.1, (0, math.radians(-35), 0)); key(pv, "rotation_euler", T(1, "ativa") + 0.35, (0, math.radians(40), 0))
apontar(pxB, T(1, "ativa") - 0.3, 1.0, "D", 15)
# porta dos fundos na parede (moldura neon + folha que abre)
key_porta = T(1, "porta")
for dx, dz, w, h in ((-1.0, 1.5, 0.12, 3.1), (1.0, 1.5, 0.12, 3.1), (0, 3.05, 2.1, 0.12)):
    m_ = caixa(_id("portaMB"), (X - 6.0 + dx, 5.9, dz), (w, 0.12, h), MAGENTA, unico="portaM"); NEON.append(m_.data.materials[0])
fp = vazio("portaPivB", (X - 7.0, 5.8, 0))
fo = caixa("portaFolhaB", (0, 0, 0), (2.0, 0.12, 3.0), (0.55, 0.38, 0.30, 1)); filho(fp, fo); fo.location = (1.0, 0, 1.5)
key(fp, "rotation_euler", key_porta, (0, 0, 0)); key(fp, "rotation_euler", key_porta + 0.6, (0, 0, math.radians(-100)))
luzp = caixa("portaLuzB", (X - 6.0, 5.95, 1.5), (1.9, 0.05, 2.95), (1.0, 0.95, 0.75, 1)); NEON.append(luzp.data.materials[0])
visivel(luzp, key_porta + 0.2)
rB = raio("raioB", [(X - 6, 4.8, 2), (X - 3.5, 3.0, 3.2), (X - 1, 2.6, 2.0), (X + 1.6, 2.6, 3.4), (X + 4.2, 2.0, 2.6)], CIANO, 0.1)
visivel(rB, T(1, "código") - 0.1, T(1, "agora") + 0.4)
cor_key(mat(OURO, "cdC"), T(1, "pula") - 0.1, OURO, "CONSTANT"); cor_key(mat(OURO, "cdC"), T(1, "pula") + 0.2, CIANO, "CONSTANT")
cor_key(mat(OURO, "cdC"), T(1, "limite") - 0.1, CIANO, "CONSTANT"); cor_key(mat(OURO, "cdC"), T(1, "limite"), OURO, "CONSTANT")
# prateleira de modelos (inventário) na parede da direita do fundo
for k in range(3):
    caixa(_id("pratB"), (X + 9.5, 5.6, 1.0 + k * 1.4), (4.0, 0.6, 0.1), (0.98, 0.84, 0.40, 1), unico="pratB")
for k, cor in enumerate((ROSA, AMARELO, VERDE, LARANJA, AZUL, ROXO)):
    carrinho(_id("miniB"), (X + 8.2 + (k % 3) * 1.3, 5.5, 1.08 + (k // 3) * 1.4), cor, 0.4)
heli = vazio("heliB", (X + 10.2, 5.5, 3.95)); hc = esfera("heliC", (0, 0, 0), 0.35, AMARELO, sub=2); filho(heli, hc); hc.scale = (1.4, 1, 1); liso(hc)
hr = caixa("heliR", (0, 0, 0), (1.6, 0.06, 0.04), ESCURO); filho(heli, hr); hr.location = (0, 0, 0.42); girar_z(hr, t0, t1, 2.0)
pulo = carrinho("carroPuloB", (X + 8.2, 5.5, 2.48), VERMELHO, 0.4)
tc = T(1, "carrega", 1)
key(pulo, "location", tc - 0.1, (X + 8.2, 5.5, 2.48)); key(pulo, "location", tc + 0.5, (X + 4, 1.5, 3.2)); key(pulo, "location", tc + 1.0, (X + 1.2, -0.2, 0.3))
key(pulo, "scale", tc + 0.5, (0.4,) * 3); key(pulo, "scale", tc + 1.0, (0.95,) * 3)
visivel(pulo, t0, T(1, "limite") + 0.5)
# medidor de RAM e enxurrada de carros
mR, bR, mmR = barra("ramB", X + 7.6, 0.8, 0.1, 3.0, 0.8, VERDE)
rotulo("rtRamB", "RAM", (X + 7.6, 0.65, 3.55), 0.36, BRANCO, ESCURO)
tsp = T(1, "spawnar", 1)
encher(bR, B[1][0], tsp, 0.2, 0.35); encher(bR, tsp, T(1, "emergência"), 0.35, 0.98)
cor_key(mmR, tsp, VERDE); cor_key(mmR, T(1, "emergência"), VERMELHO); cor_key(mmR, T(1, "RAM") + 0.4, VERMELHO); cor_key(mmR, T(1, "RAM") + 1.0, AMARELO)
encher(bR, T(1, "RAM"), T(1, "RAM") + 0.8, 0.98, 0.6)
POS = [(-1.6, -1.4), (0.2, -2.6), (2.6, -1.6), (-3.6, 1.4), (3.8, 0.8), (-0.8, 1.6), (1.8, 2.4), (-2.8, -2.6), (4.0, -2.8)]
cam_ic = camera_icone("cameraB", (X - 0.4, -3.4, 1.0), 0.9)
cone = cone_fio("coneB", (X - 0.4, -3.4, 0.03), 7.5, 0.45, AMARELO)
for o in (cam_ic, cone): visivel(o, T(1, "câmera") - 1.0)
for o in (cam_ic, cone):
    key(o, "rotation_euler", T(1, "vira") - 0.1, (0, 0, 0)); key(o, "rotation_euler", T(1, "vira") + 0.8, (0, 0, math.radians(180)))
CB = []
for k, (dx, dy) in enumerate(POS):
    c = carrinho(_id("spawnB"), (X + dx, dy, 0), [ROSA, AMARELO, VERDE, LARANJA, AZUL, ROXO, CIANO, BRANCO, VERMELHO][k], 0.8)
    c.rotation_euler = (0, 0, math.radians(random.uniform(-40, 40))); ts = tsp + 0.3 * k
    visivel(c, ts); pop(c, ts, 0.8); CB.append(c)
fora = [k for k, (dx, dy) in enumerate(POS) if abs(math.atan2(dx + 0.0, dy + 3.4)) > 0.45]
for j, k in enumerate(fora[:5]):
    sumir(CB[k], T(1, "apagar") + 0.35 * j, 0.3); puff(_id("puffB"), (X + POS[k][0], POS[k][1], 0.6), T(1, "apagar") + 0.35 * j)
atras = carrinho("carroAtrasB", (X - 0.4, -6.0, 0), AMARELO, 0.8)
visivel(atras, T(1, "isso") - 0.2, T(1, "desaparece") + 0.4); sumir(atras, T(1, "desaparece") + 0.05, 0.3)
puff("puffAtrasB", (X - 0.4, -6.0, 0.6), T(1, "desaparece") + 0.05)
emB, emM = lampada("emergB", (X + 7.6, 0.6, 3.95), VERMELHO, 0.26)
pisca_cor(emM, T(1, "emergência"), T(1, "RAM"), VERMELHO, (0.25, 0.05, 0.05, 1), 0.4)
espanto(pxB, T(1, "emergência") - 0.1, 1.0); pensar(pxB, T(1, "isso") - 0.1, 1.8); espanto(pxB, T(1, "desaparece") - 0.1, 1.0)
tomadas([
    (ZB[0], (X, -11, 3.6), (X, 3, 2.6), (X, -8.8, 3.3), (X, 3, 2.7)),
    (T(0, "peça") - 0.2, (X + 0.6, -6.6, 3.3), (X, 3.2, 2.9), (X + 0.2, -6.0, 3.2), (X, 3.2, 2.9)),
    (B[1][0] - 0.2, (X - 2.4, -8.5, 2.7), (X - 1.4, 1.6, 2.3), (X - 1.6, -8.0, 2.7), (X - 1.0, 1.6, 2.3)),
    (T(1, "funciona") - 0.2, (X + 0.8, -5.4, 3.5), (X, 3.2, 3.0), (X - 0.2, -5.0, 3.4), (X, 3.2, 3.0)),
    (T(1, "normalmente") - 0.2, (X + 3.6, -5.0, 2.6), (X + 4.8, 2.0, 2.4), (X + 3.2, -4.7, 2.6), (X + 4.7, 2.0, 2.4)),
    (T(1, "dia") + 0.4, (X + 0.4, -6.0, 1.7), (X + 1.4, 0.5, 0.9), (X + 0.9, -5.6, 1.6), (X + 1.2, 0.5, 0.9)),
    (T(1, "quando") - 0.1, (X - 3.4, -5.8, 1.9), (X - 2.6, 0.2, 1.1), (X - 3.0, -5.4, 1.9), (X - 2.6, 0.2, 1.1)),
    (T(1, "usa") - 0.1, (X - 2.2, -9.6, 3.2), (X - 4.2, 5.0, 2.1), (X - 1.4, -9.2, 3.2), (X - 3.6, 5.0, 2.1)),
    (T(1, "código") - 0.1, (X + 2.0, -8.4, 3.4), (X + 2.2, 2.0, 2.4), (X + 1.4, -8.0, 3.3), (X + 2.0, 2.0, 2.4)),
    (T(1, "carrega", 1) - 0.2, (X + 3.8, -6.8, 2.6), (X + 3.8, 2.6, 1.8), (X + 3.2, -6.4, 2.4), (X + 2.6, 1.6, 1.4)),
    (T(1, "só") - 0.1, (X + 5.6, -5.6, 2.4), (X + 7.2, 1.0, 1.8), (X + 6.0, -5.3, 2.4), (X + 7.2, 1.0, 1.8)),
    (T(1, "se") - 0.1, (X + 2.0, -9.8, 6.0), (X + 2.2, 0.4, 0.6), (X + 1.4, -9.4, 6.2), (X + 2.0, 0.4, 0.6)),
    (T(1, "emergência") - 0.2, (X + 0.2, -7.6, 8.2), (X + 0.4, 0.2, 0.0), (X + 0.6, -7.2, 8.4), (X + 0.4, 0.2, 0.0)),
    (T(1, "é") - 0.1, (X - 1.2, -9.0, 3.4), (X - 0.6, 0.0, 0.8), (X - 1.0, -8.6, 3.3), (X - 0.6, -0.4, 0.8)),
    (T(1, "estava") - 0.3, (X - 3.6, -10.5, 1.8), (X - 0.4, -6.0, 0.6), (X - 3.0, -10.2, 1.8), (X - 0.4, -6.0, 0.6)),
], ZB[1])
zona_fim([(t0 - 0.1, t1 + 0.1)])

# =====================================================================================================
# ZONA C (x = 120) — PEÇA 2 (o nó na cabeça da IA): rua com bonecos e viaturas, cada um com uma caixa de decisão;
# botões INVENCÍVEL e GRAVIDADE 0; escudo brilhante; bolinhas ricocheteiam; viaturas flutuam; caixa da polícia em alerta
# =====================================================================================================
zona_ini(); X = 120; t0, t1 = ZC
avenida("C", X)
for x, z, s in ((-12, 13, 1.6), (2, 15, 1.9), (14, 12.5, 1.5)):
    nuvem_c(_id("nvC"), (X + x, 30, z), s * 2.2)
pxC = pixel_z("pixelC", (X - 4.2, -0.6, 0), 15); respirar(pxC, t0, t1)
apontar(pxC, T(2, "NPCs") - 0.2, 1.4, "D", 40); pensar(pxC, T(2, "policial") - 0.1, 2.0)
NPC = []
for k, (x, y, cor, txt) in enumerate(((-1.2, 3.0, ROSA, "ANDAR"), (0.8, 4.2, AMARELO, "CORRER"), (5.8, 4.4, VERDE, "FUGIR"), (7.4, 3.2, LARANJA, "OLHAR"))):
    fg = figura(_id("npcC"), (X + x, y, 0), cor, 1.15); NPC.append(fg)
    cx = rotulo(_id("decC"), txt, (X + x, y - 0.1, 2.25), 0.22, ESCURO, BRANCO); visivel(cx, T(2, "NPCs") + 0.2 * k); pop(cx, T(2, "NPCs") + 0.2 * k, 1.0)
VIA = []
for k, (x, y) in enumerate(((2.6, 1.4), (-0.4, 0.4))):
    v = carrinho(_id("viatC"), (X + x, y, 0), BRANCO, 1.0, giroflex=True); VIA.append(v)
decP = rotulo("decPolC", "SEGUIR", (X + 2.6, 1.3, 2.3), 0.26, ESCURO, BRANCO); visivel(decP, T(2, "polícia") - 0.1); pop(decP, T(2, "polícia") - 0.1, 1.0)
# árvore de decisão (3 caixinhas ligadas) sobre a viatura
arv = vazio("arvoreC", (X + 2.6, 1.3, 3.4))
for k, (dx, dz) in enumerate(((0, 0.6), (-0.8, -0.1), (0.8, -0.1))):
    b2 = caixa(_id("arvB"), (0, 0, 0), (0.5, 0.1, 0.32), [CIANO, VERDE, LARANJA][k], unico=f"arv{k}"); filho(arv, b2); b2.location = (dx, 0, dz)
for sx in (-1, 1):
    l2 = caixa(_id("arvL"), (0, 0, 0), (0.9, 0.06, 0.05), BRANCO, unico="arvL"); filho(arv, l2); l2.location = (sx * 0.4, 0, 0.27); l2.rotation_euler = (0, math.radians(sx * 38), 0)
visivel(arv, T(2, "árvores") - 0.1); pop(arv, T(2, "árvores") - 0.1, 1.0)
ic = [seta_h("icVelC", (X + 1.9, 1.2, 4.4), True, CIANO, 0.35), coracao("icVidaC", (X + 3.3, 1.2, 4.4), 0.9, VERMELHO)]
visivel(ic[0], T(2, "velocidade") - 0.1); pop(ic[0], T(2, "velocidade") - 0.1, 0.35)
visivel(ic[1], T(2, "vida") - 0.2); pop(ic[1], T(2, "vida") - 0.2, 0.9)
# barra de vida do Pixel (fica travada no máximo)
vC, vF = barra_h("vidaC", (X - 4.2, -0.7, 3.55), 1.8, 0.24, VERDE); visivel(vC, T(2, "vida") - 0.3)
key(vF, "scale", T(2, "vida") - 0.3, (0.55, 1, 1)); key(vF, "scale", T(2, "invencibilidade") + 0.3, (1.0, 1, 1))
mx = texto3d("maxC", "MÁX", (X - 2.85, -0.75, 3.55), 0.26, AMARELO, 0.04); visivel(mx, T(2, "máximo") - 0.2); pop(mx, T(2, "máximo") - 0.2, 1.0)
# pedestal com os 2 botões
pdC = caixa("pedBotoesC", (X - 2.4, -1.4, 0.55), (1.6, 0.9, 1.1), (0.25, 0.28, 0.40, 1))
for k, (txt, cor, tw_) in enumerate((("INVENCÍVEL", CIANO, T(2, "invencibilidade")), ("GRAVIDADE 0", MAGENTA, T(2, "gravidade")))):
    bt = cilindro(_id("btC"), (X - 2.8 + 0.8 * k, -1.4, 1.15), 0.26, 0.14, cor, seg=20, unico=f"btC{k}"); NEON.append(bt.data.materials[0])
    key(bt, "location", tw_ - 0.05, (X - 2.8 + 0.8 * k, -1.4, 1.15)); key(bt, "location", tw_ + 0.1, (X - 2.8 + 0.8 * k, -1.4, 1.07)); key(bt, "location", tw_ + 0.35, (X - 2.8 + 0.8 * k, -1.4, 1.15))
    rotulo(_id("rtBt"), txt, (X - 2.8 + 0.8 * k, -1.88, 0.75 - 0.32 * k), 0.13, BRANCO, ESCURO)
apontar(pxC, T(2, "invencibilidade") - 0.3, 0.8, "D", 25); apontar(pxC, T(2, "gravidade") - 0.3, 0.8, "D", 25)
esc = esfera("escudoC", (X - 4.2, -0.6, 1.6), 1.75, CIANO, sub=2)
md = esc.modifiers.new("fio", "WIREFRAME"); md.thickness = 0.04; md.use_replace = True; esc.data.materials.clear(); esc.data.materials.append(neon_mat(CIANO, "escudo"))
visivel(esc, T(2, "invencibilidade") + 0.2); pop(esc, T(2, "invencibilidade") + 0.2, 1.0)
girar_z(esc, T(2, "invencibilidade"), t1, 0.1)
for k in range(4):   # "dano" chegando e ricocheteando no escudo
    tk = T(2, "calculando") - 0.4 + 0.55 * k
    bo = esfera(_id("danoC"), (X + 1.5, -0.6, 1.6), 0.16, VERMELHO, sub=2, unico="danoC"); liso(bo)
    key(bo, "location", tk, (X + 1.0, -0.6 - 0.3 * k, 1.2 + 0.3 * k), interp="LINEAR"); key(bo, "location", tk + 0.35, (X - 2.4, -0.6, 1.6 + 0.1 * k), interp="LINEAR")
    key(bo, "location", tk + 0.8, (X - 0.8, -3.0 + k, 3.6 + 0.4 * k), interp="LINEAR")
    visivel(bo, tk, tk + 0.8); faisca(_id("fsC"), (X - 2.45, -0.8, 1.6 + 0.1 * k), tk + 0.35)
# gravidade baixa: viaturas sobem girando; caixa de decisão da polícia entra em alerta (loop)
tg = T(2, "gravidade")
for k, v in enumerate(VIA):
    p = tuple(v.location)
    key(v, "location", tg + 0.3 * k, p); key(v, "location", tg + 1.6 + 0.3 * k, (p[0], p[1], 2.2 + 0.9 * k))
    key(v, "rotation_euler", tg + 0.3 * k, (0, 0, 0)); key(v, "rotation_euler", t1, (math.radians(25 * (k + 1)), math.radians(-30), math.radians(320 + 90 * k)), interp="LINEAR")
p = tuple(decP.location); key(decP, "location", tg, p); key(decP, "location", tg + 1.6, (p[0], p[1], 4.6))
decM = decP.children[0].data.materials[0]
pisca_cor(decM, T(2, "resultado") - 0.4, t1, BRANCO, VERMELHO, 0.5)
iqC = interroga("iqC", (X + 4.0, 1.0, 4.8), 0.6, VERMELHO); visivel(iqC, T(2, "resultado") - 0.2); pop(iqC, T(2, "resultado") - 0.2, 1.0)
girar_z(iqC, T(2, "resultado"), t1, 0.6)
for k, fg in enumerate(NPC):   # NPCs recalculando rota: correm em círculos
    c0 = tuple(fg.location); r = 0.6 + 0.15 * k
    caminho(fg, T(2, "NPCs", 1) - 0.2, t1, lambda u, c0=c0, r=r, k=k: (c0[0] + r * math.cos(u * 14 + k), c0[1] + r * math.sin(u * 14 + k), 0), orientar=False, passo=3)
for k in range(3):
    faisca(_id("colC"), (X + 1.5 + 1.4 * k, 2.4, 1.2 + 0.6 * k), T(2, "colisões") + 0.25 * k, LARANJA)
num = texto3d("numC", "999999", (X + 1.6, 0.0, 3.4), 0.7, AMARELO, 0.1); visivel(num, T(2, "absurdos") - 0.3); pop(num, T(2, "absurdos") - 0.3, 1.0)
espanto(pxC, T(2, "resultado") - 0.1, 1.2); pensar(pxC, T(2, "trapaceando") - 0.2, 2.0); espanto(pxC, T(2, "absurdos") - 0.2, 1.0)
tomadas([
    (ZC[0], (X, -12.5, 3.4), (X + 1, 3, 1.8), (X + 1.0, -11.8, 3.2), (X + 1.4, 3, 1.8)),
    (T(2, "NPCs") - 0.3, (X + 2.4, -7.6, 2.6), (X + 2.6, 2.6, 1.8), (X + 1.8, -7.2, 2.5), (X + 2.4, 2.6, 1.8)),
    (T(2, "policial") - 0.2, (X + 2.8, -5.6, 3.6), (X + 2.6, 1.2, 3.6), (X + 2.4, -5.3, 3.6), (X + 2.6, 1.2, 3.6)),
    (T(2, "quando") - 0.2, (X - 3.4, -6.4, 2.2), (X - 3.0, -0.8, 1.5), (X - 2.8, -6.0, 2.1), (X - 3.0, -0.8, 1.5)),
    (T(2, "polícia", 1) - 0.3, (X - 7.4, -5.6, 2.2), (X - 3.2, -0.6, 1.7), (X - 6.8, -6.2, 2.4), (X - 3.0, -0.6, 1.7)),
    (T(2, "gravidade") - 0.9, (X + 1.0, -10.5, 1.0), (X + 1.4, 2.0, 2.8), (X + 1.8, -10.0, 1.1), (X + 1.4, 2.0, 3.0)),
    (T(2, "resultado") - 0.2, (X + 0.4, -11.5, 7.4), (X + 1.4, 2.2, 1.4), (X + 1.2, -11.0, 7.6), (X + 1.4, 2.2, 1.4)),
    (T(2, "colisões") - 0.4, (X + 4.8, -7.2, 1.4), (X + 1.6, 2.6, 2.2), (X + 4.2, -6.8, 1.5), (X + 1.6, 2.6, 2.2)),
    (T(2, "jogo") - 0.2, (X - 2.0, -7.6, 2.8), (X - 0.8, 0.4, 2.4), (X - 1.6, -7.2, 2.8), (X - 0.6, 0.4, 2.4)),
    (T(2, "absurdos") + 0.6, (X, -13.5, 4.6), (X + 0.6, 3, 2.4), (X + 0.4, -14.2, 4.8), (X + 0.6, 3, 2.4)),
], ZC[1])
zona_fim([(t0 - 0.1, t1 + 0.1)])

# =====================================================================================================
# ZONA D (x = 180) — PEÇA 3 (o dedo-duro invisível): cofre do SAVE com luz verde, olho, interruptor CHEAT,
# ponte de luz até o troféu, etiqueta vermelha CHEAT=TRUE, ponte quebra, cadeado cai no troféu, save bloqueado e save separado
# =====================================================================================================
zona_ini(); X = 180; t0, t1 = ZD
sala_escura("D", X)
cof = caixa("cofreCorpoD", (X - 0.4, 2.2, 1.4), (2.8, 2.0, 2.8), (0.55, 0.58, 0.66, 1)); liso(cof)
cfv, cfw = cofre("cofrePortaD", (X - 0.4, 1.15, 1.4), 1.8)
girar_y(cfw, t0, T(3, "único"), 0.08)
lzD, lzM = lampada("luzCofreD", (X - 0.4, 2.2, 3.05), VERDE, 0.3)
cor_key(lzM, T(3, "único"), VERDE, "CONSTANT"); cor_key(lzM, T(3, "único") + 0.6, VERMELHO, "CONSTANT")
rotulo("rtSaveD", "SAVE", (X - 0.4, 1.12, 3.15), 0.36, ESCURO, AMARELO)
ped = cilindro("pedTrofD", (X + 4.4, 2.4, 0.5), 0.9, 1.0, (0.25, 0.28, 0.40, 1), seg=24)
trD = trofeu("trofeuD", (X + 4.4, 2.4, 1.0), 1.7)
mO = mat(OURO, "trO")
cor_key(mO, T(3, "troféus") - 0.1, OURO, "CONSTANT"); cor_key(mO, T(3, "troféus") + 0.1, CINZA, "CONSTANT"); cor_key(mO, T(3, "dentro") - 0.2, OURO, "CONSTANT")
cor_key(mO, T(3, "troféus", 1) + 0.4, OURO, "CONSTANT"); cor_key(mO, T(3, "troféus", 1) + 0.7, CINZA, "CONSTANT")
olD = olho("olhoD", (X - 0.4, 1.0, 4.3), 0.9); visivel(olD, T(3, "dedo-duro") - 0.1); pop(olD, T(3, "dedo-duro") - 0.1, 0.9)
# ponte de luz cofre -> troféu (com "pacotes" indo e voltando)
PT = []
for k in range(7):
    sg = caixa(_id("ponteD"), (X + 1.25 + k * 0.42, 2.3, 2.6 + 0.12 * math.sin(k / 6 * math.pi)), (0.38, 0.3, 0.1), CIANO, unico="ponteD"); PT.append(sg)
NEON.append(mat(CIANO, "ponteD"))
for o in PT: visivel(o, T(3, "enquanto") - 0.3)
for k, o in enumerate(PT):
    pop(o, T(3, "enquanto") - 0.3 + 0.06 * k, 1.0)
    p = tuple(o.location); tk = T(3, "corta") + 0.08 * k
    key(o, "location", tk, p); key(o, "location", tk + 0.8, (p[0], p[1] - 0.3, -0.5)); key(o, "rotation_euler", tk + 0.8, (math.radians(70), 0, math.radians(40 * k)))
for k in range(4):
    pk = esfera(_id("pacoteD"), (X + 1.2, 2.3, 2.85), 0.12, BRANCO, sub=2, unico="pacoteD"); liso(pk)
    tk = T(3, "conversa") + 0.9 * k
    key(pk, "location", tk, (X + 1.2, 2.3, 2.85), interp="LINEAR"); key(pk, "location", tk + 0.9, (X + 3.9, 2.3, 2.85), interp="LINEAR")
    visivel(pk, tk, tk + 0.9)
# interruptor CHEAT
swp = placa("interruptorD", (X - 4.4, 1.6, 1.8), 1.3, 1.9, (0.16, 0.18, 0.28, 1), CIANO)
rotulo("rtSwD", "CHEAT", (X - 4.4, 1.5, 3.0), 0.26, BRANCO, VERMELHO)
swpv = vazio("swPivD", (X - 4.4, 1.45, 1.8))
sw = caixa("swAlavD", (0, 0, 0), (0.22, 0.3, 0.8), BRANCO); filho(swpv, sw); sw.location = (0, -0.1, 0.3)
key(swpv, "rotation_euler", T(3, "vira") - 0.05, (0, math.radians(-30), 0)); key(swpv, "rotation_euler", T(3, "vira") + 0.25, (0, math.radians(30), 0))
for k, (txt, cor, z) in enumerate((("FALSO", VERDE, 1.2), ("VERDADEIRO", VERMELHO, 2.45))):
    rotulo(_id("rtSw"), txt, (X - 4.4, 1.5, z), 0.15, BRANCO, cor)
swL, swM = lampada("swLampD", (X - 3.5, 1.5, 2.6), VERDE, 0.16)
cor_key(swM, T(3, "vira"), VERDE, "CONSTANT"); cor_key(swM, T(3, "vira") + 0.25, VERMELHO, "CONSTANT")
# etiqueta vermelha voando até o cofre
tag = rotulo("etiquetaD", "CHEAT=TRUE", (X - 0.4, 0.95, 1.9), 0.24, BRANCO, VERMELHO)
key(tag, "location", T(3, "único") - 0.2, (X - 4.4, 0.4, 3.4)); key(tag, "location", T(3, "único") + 0.4, (X - 0.4, 0.95, 1.9))
key(tag, "rotation_euler", T(3, "único") - 0.2, (0, math.radians(-40), 0)); key(tag, "rotation_euler", T(3, "único") + 0.4, (0, math.radians(-8), 0))
visivel(tag, T(3, "único") - 0.2); pop(tag, T(3, "único") - 0.2, 1.0)
cdD = cadeado("cadeadoD", (X + 4.4, 2.0, 2.4), 1.4)
key(cdD, "location", T(3, "troféus", 1) - 0.3, (X + 4.4, 1.8, 5.5)); key(cdD, "location", T(3, "troféus", 1) + 0.15, (X + 4.4, 1.8, 2.4))
visivel(cdD, T(3, "troféus", 1) - 0.3)
# save bloqueado x save separado
dq1 = disquete("disqueteD", (X + 1.6, 0.2, 1.9), 1.0); visivel(dq1, T(3, "esquece") - 0.1); pop(dq1, T(3, "esquece") - 0.1, 1.0)
cdq = cadeado("cadDisqD", (X + 1.6, 0.05, 1.5), 0.8); visivel(cdq, T(3, "salvar") - 0.2); pop(cdq, T(3, "salvar") - 0.2, 0.8)
xD = xis("xisD", (X + 1.6, -0.05, 1.9), 1.3); visivel(xD, T(3, "salvar")); pop(xD, T(3, "salvar"), 1.0)
dq2 = disquete("disqueteD2", (X + 3.2, 0.2, 1.9), 1.0); visivel(dq2, T(3, "separado") - 0.2); pop(dq2, T(3, "separado") - 0.2, 1.0)
chD = check("checkD", (X + 3.3, -0.05, 1.5), 0.9); visivel(chD, T(3, "separado") + 0.2); pop(chD, T(3, "separado") + 0.2, 0.9)
pxD = pixel_z("pixelD", (X - 2.6, -0.6, 0), 15); respirar(pxD, t0, t1)
acenar(pxD, B[3][0] + 0.1, 1.2); apontar(pxD, T(3, "troféus") - 0.2, 1.2, "D", 35); pensar(pxD, T(3, "variável") - 0.1, 1.6)
apontar(pxD, T(3, "único") - 0.3, 1.0, "D", 20); espanto(pxD, T(3, "corta") - 0.1, 1.1); espanto(pxD, T(3, "salvar") - 0.1, 1.0)
comemorar(pxD, T(3, "separado") - 0.1, 1.3)
tomadas([
    (ZD[0], (X + 0.6, -11.2, 3.4), (X + 0.6, 2, 2.0), (X + 1.2, -10.6, 3.3), (X + 0.8, 2, 2.0)),
    (T(3, "você") - 0.2, (X + 4.4, -4.6, 2.5), (X + 4.4, 2.4, 1.9), (X + 3.9, -4.3, 2.4), (X + 4.4, 2.4, 1.9)),
    (T(3, "dentro") - 0.3, (X - 1.8, -7.4, 2.8), (X - 1.4, 1.4, 1.8), (X - 1.2, -7.0, 2.7), (X - 1.2, 1.4, 1.8)),
    (T(3, "interruptor") - 0.3, (X - 4.6, -2.6, 2.0), (X - 4.4, 1.5, 1.9), (X - 4.8, -2.3, 2.0), (X - 4.4, 1.5, 1.9)),
    (T(3, "enquanto") - 0.2, (X + 2.2, -7.2, 3.6), (X + 2.2, 2.2, 2.4), (X + 2.6, -6.8, 3.6), (X + 2.4, 2.2, 2.4)),
    (T(3, "no", 1) - 0.2, (X - 1.2, -6.4, 2.4), (X - 1.0, 1.2, 1.9), (X - 0.6, -6.0, 2.4), (X - 0.8, 1.2, 1.9)),
    (T(3, "esse") - 0.2, (X + 0.2, -10.6, 3.4), (X + 0.2, 2, 1.9), (X + 0.6, -10.2, 3.5), (X + 0.4, 2, 1.9)),
    (T(3, "detalhe") - 0.3, (X + 3.8, -5.0, 2.7), (X + 4.4, 2.2, 2.0), (X + 4.2, -4.7, 2.6), (X + 4.4, 2.2, 2.0)),
    (T(3, "jogo", 1) - 0.3, (X + 1.4, -5.0, 2.2), (X + 1.6, 0.4, 1.8), (X + 1.0, -4.7, 2.2), (X + 1.6, 0.4, 1.8)),
    (T(3, "regra") - 0.3, (X - 0.2, -7.4, 2.5), (X + 0.6, 0.0, 1.6), (X + 0.4, -7.0, 2.5), (X + 0.8, 0.0, 1.6)),
], ZD[1])
zona_fim([(t0 - 0.1, t1 + 0.1)])

# =====================================================================================================
# ZONA E (x = 240) — PEÇA 4 (por que os cheats ficaram mais comportados): linha do tempo RETRÔ x MODERNO;
# carro e barco voadores; engrenagens colidem -> CRASH; muralha entre HISTÓRIA e ONLINE; relógio 5:00; bandeira + check
# =====================================================================================================
zona_ini(); X = 240; t0, t1 = ZE
sala_escura("E", X, larg=40)
lt = caixa("linhaTempoE", (X, -1.3, 0.06), (22, 0.18, 0.06), AMARELO, unico="linhaE"); NEON.append(lt.data.materials[0])
for k in range(-5, 6):
    caixa(_id("marcaE"), (X + 2 * k, -1.3, 0.12), (0.08, 0.5, 0.1), AMARELO, unico="linhaE")
# bloco retrô (esquerda): base xadrez colorida, prédios-bloco baixos
caixa("baseRetroE", (X - 5, 2.4, 0.25), (6, 4, 0.5), (0.45, 0.30, 0.65, 1))
for i in range(4):
    for j in range(2):
        caixa(_id("retroP"), (X - 7.2 + i * 1.45, 2.8 + j * 1.4, 0.5 + 0.5 + 0.3 * ((i + j) % 3)), (1.1, 1.0, 1.0 + 0.6 * ((i + j) % 3)), PASTEIS[(i + j) % 5], unico=f"rp{(i + j) % 5}")
rotulo("rtRetroE", "RETRÔ", (X - 5, 0.3, 0.5), 0.34, BRANCO, ROXO)
cvE = carro_retro("carroVoaE", (X - 6.2, 1.6, 0.6), ROXO, 0.7); bvE = barco("barcoVoaE", (X - 3.8, 1.6, 0.6), BRANCO, 0.7)
for o, tw_ in ((cvE, T(4, "carros")), (bvE, T(4, "barcos"))):
    p = tuple(o.location); key(o, "location", tw_ - 0.2, p)
    for k in range(6):
        key(o, "location", tw_ + 0.6 + 1.0 * k, (p[0] + 0.6 * math.sin(k), p[1] + 0.3, 3.2 + 0.4 * (k % 2)))
FGE = []
for k in range(5):
    fg = figura(_id("fgRetroE"), (X - 7 + k * 0.9, 1.0, 0.5), [ROSA, CIANO, VERDE, LARANJA, AMARELO][k], 0.6); FGE.append(fg)
    pular(fg, T(4, "guerra") - 0.2, T(4, "então") + 0.6, 0.35, 0.3)
# bloco moderno (direita): prédios altos com janelas, "água" com ondas, carros andando, bonecos
caixa("baseModE", (X + 5, 2.4, 0.25), (6, 4, 0.5), (0.20, 0.24, 0.32, 1))
for i, (dx, h) in enumerate(((-2.2, 3.4), (-0.8, 4.6), (0.8, 3.8), (2.2, 5.2))):
    predio("predModE%d" % i, (X + 5 + dx, 3.6, 0.5), (1.1, 1.0, h), PASTEIS[i])
agua = []
for k in range(8):
    a_ = caixa(_id("aguaE"), (X + 2.6 + k * 0.62, 1.5, 0.55), (0.6, 1.2, 0.2), (0.30, 0.62, 1.0, 1), unico="aguaE"); agua.append(a_)
    t_ = t0; j = 0
    while t_ < t1:
        a_.location.z = 0.55 + 0.12 * math.sin(j * 1.2 + k); a_.keyframe_insert("location", index=2, frame=f(t_)); t_ += 0.6; j += 1
for k in range(3):
    c = carrinho(_id("carModE"), (X + 2.5, 0.8 + 0.0 * k, 0.5), [AMARELO, VERMELHO, VERDE][k], 0.45)
    caminho(c, t0 + 0.3 * k, t1, lambda u, k=k: (X + 2.4 + ((u * 9 + k * 0.33) % 1.0) * 5.2, 0.85, 0.5), orientar=False, passo=4)
rotulo("rtModE", "MODERNO", (X + 5, 0.3, 0.5), 0.34, BRANCO, AZUL)
iqE = interroga("iqE", (X + 0.2, 0.2, 3.6), 0.7); visivel(iqE, T(4, "então") - 0.1, T(4, "primeiro")); pop(iqE, T(4, "então") - 0.1, 1.0)
# engrenagem retrô empurrada para o moderno -> colisão -> CRASH
egR = engrenagem("engRetroE", (X - 3, 1.0, 1.6), 0.7, MAGENTA); egM = engrenagem("engModE", (X + 3.0, 1.0, 1.6), 0.7, CIANO)
for e_ in (egR, egM): visivel(e_, T(4, "altera") - 0.6); pop(e_, T(4, "altera") - 0.6, 1.0)
girar_y(egR, T(4, "altera") - 0.6, T(4, "segundo"), 0.6); girar_y(egM, T(4, "altera") - 0.6, T(4, "multiplica"), -0.6)
key(egR, "location", T(4, "altera"), (X - 3, 1.0, 1.6)); key(egR, "location", T(4, "multiplica"), (X + 1.6, 1.0, 1.6))
for k in range(3): faisca(_id("fsE"), (X + 2.3, 0.6, 1.4 + 0.5 * k), T(4, "multiplica") + 0.2 * k, LARANJA)
crash = rotulo("crashE", "CRASH", (X + 2.3, 0.4, 3.4), 0.55, BRANCO, VERMELHO); visivel(crash, T(4, "quebrar") - 0.2, T(4, "segundo") + 0.2); pop(crash, T(4, "quebrar") - 0.2, 1.0)
pisca_cor(mat(VERMELHO, "rt" + str(VERMELHO[:3])), T(4, "quebrar"), T(4, "segundo"), VERMELHO, (0.4, 0.05, 0.05, 1), 0.4)
# ONLINE: globo de fio + muralha
glb = esfera("globoE", (X + 10.5, 2.6, 2.4), 1.6, CIANO, sub=2)
md = glb.modifiers.new("fio", "WIREFRAME"); md.thickness = 0.05; md.use_replace = True; glb.data.materials.clear(); glb.data.materials.append(neon_mat(CIANO, "globo"))
girar_z(glb, t0, t1, 0.12); visivel(glb, T(4, "online") - 0.6); pop(glb, T(4, "online") - 0.6, 1.0)
rotulo("rtOnE", "ONLINE", (X + 10.5, 1.0, 0.45), 0.34, BRANCO, AZUL)
rotulo("rtHistE", "HISTÓRIA", (X + 5, 0.3, 1.2), 0.24, ESCURO, AMARELO)
mur = vazio("muralhaE", (X + 8.3, 2.0, 0))
for i in range(3):
    for j in range(4):
        tj = caixa(_id("tijE"), (0, 0, 0), (0.5, 0.9, 0.55), (0.75, 0.45, 0.35, 1), unico="tijE"); filho(mur, tj); tj.location = (0, -1.0 + i * 1.0 + (0.5 if j % 2 else 0) * 0, 0.3 + j * 0.58)
visivel(mur, T(4, "garantir") - 0.3); pop(mur, T(4, "garantir") - 0.3, 1.0)
bola = esfera("bolaCheatE", (X + 3, 0.8, 1.4), 0.3, MAGENTA, sub=2); liso(bola); NEON.append(bola.data.materials[0])
tv = T(4, "vazar")
key(bola, "location", tv - 0.9, (X + 4.5, 0.8, 1.4), interp="LINEAR"); key(bola, "location", tv, (X + 7.9, 1.4, 1.4), interp="LINEAR"); key(bola, "location", tv + 0.8, (X + 5.6, 0.0, 2.8))
visivel(bola, tv - 0.9, tv + 1.4); faisca("fsBolaE", (X + 7.9, 1.2, 1.5), tv, AMARELO)
# 5 minutos + desafio
rlE, pvE = relogio("relogioE", (X - 1.6, 0.2, 2.4), 1.3); visivel(rlE, T(4, "invencibilidade") - 0.3); pop(rlE, T(4, "invencibilidade") - 0.3, 1.3)
girar_ponteiro(pvE, T(4, "invencibilidade"), T(4, "minutos") + 0.4, 1.0)
t5 = texto3d("cincoMinE", "5:00", (X - 1.6, 0.0, 1.15), 0.5, AMARELO, 0.08); visivel(t5, T(4, "cinco", 1) - 0.1); pop(t5, T(4, "cinco", 1) - 0.1, 1.0)
bdE = bandeira_x("bandeiraE", (X + 0.8, 0.4, 0.0), 1.0); visivel(bdE, T(4, "zera") - 0.3); pop(bdE, T(4, "zera") - 0.3, 1.0)
chE = check("checkE", (X + 2.6, 0.1, 2.0), 1.0); visivel(chE, T(4, "desafio") - 0.1); pop(chE, T(4, "desafio") - 0.1, 1.0)
pxE = pixel_z("pixelE", (X - 0.4, -0.2, 0), 8, 0.85); respirar(pxE, t0, t1)
acenar(pxE, B[4][0] + 0.1, 1.2); apontar(pxE, T(4, "carros") - 0.3, 1.4, "E", 50); pensar(pxE, T(4, "então") - 0.1, 2.2)
apontar(pxE, T(4, "água") - 0.2, 1.4, "D", 40); espanto(pxE, T(4, "quebrar") - 0.1, 1.2); apontar(pxE, T(4, "online") - 0.3, 1.4, "D", 50)
apontar(pxE, T(4, "invencibilidade") - 0.3, 1.2, "E", 30); comemorar(pxE, T(4, "desafio") - 0.1, 1.3)
tomadas([
    (ZE[0], (X, -14.5, 4.6), (X + 1, 2, 1.8), (X + 1.2, -14.0, 4.4), (X + 1.4, 2, 1.8)),
    (T(4, "quem") - 0.2, (X - 4.6, -7.2, 2.9), (X - 5, 2, 2.0), (X - 4.0, -6.8, 2.9), (X - 5, 2, 2.2)),
    (T(4, "então") - 0.2, (X - 0.4, -6.0, 2.5), (X - 0.2, 0.4, 1.9), (X + 0.1, -5.7, 2.5), (X, 0.4, 1.9)),
    (T(4, "nunca") - 0.4, (X, -12.0, 1.3), (X, 2.4, 2.2), (X + 0.6, -11.6, 1.4), (X + 0.3, 2.4, 2.2)),
    (T(4, "primeiro") - 0.2, (X + 4.6, -7.0, 3.0), (X + 5, 2.4, 1.8), (X + 4.0, -6.6, 2.9), (X + 4.6, 2.4, 1.8)),
    (T(4, "altera") - 0.8, (X + 0.8, -7.4, 3.0), (X + 1.2, 1.4, 2.0), (X + 1.4, -7.0, 3.0), (X + 1.6, 1.4, 2.0)),
    (T(4, "segundo") - 0.1, (X + 7.6, -8.6, 3.2), (X + 8.4, 2.0, 2.0), (X + 8.2, -8.2, 3.2), (X + 8.6, 2.0, 2.0)),
    (T(4, "garantir") + 0.6, (X + 4.6, -6.4, 2.0), (X + 7.4, 1.4, 1.6), (X + 5.0, -6.0, 2.0), (X + 7.4, 1.4, 1.6)),
    (T(4, "controlados") - 1.6, (X - 1.4, -6.2, 2.4), (X - 1.0, 0.6, 1.9), (X - 0.8, -5.8, 2.4), (X - 0.8, 0.6, 1.9)),
    (T(4, "seis") - 0.5, (X + 1.4, -6.4, 2.4), (X + 1.2, 0.6, 1.6), (X + 1.0, -6.0, 2.4), (X + 1.2, 0.6, 1.6)),
], ZE[1])
zona_fim([(t0 - 0.1, t1 + 0.1)])

# =====================================================================================================
# ZONA F (x = 300) — FECHO: o Pixel fecha o painel neon, a avenida volta ao normal no pôr do sol; tela final com o céu
# limpo (20 s finais para os cards do YouTube)
# =====================================================================================================
zona_ini(); X = 300; t0, t1 = ZF
avenida("F", X, baixo=True)
CEU = [(1.00, 0.62, 0.28, 1), (1.00, 0.52, 0.36, 1), (0.98, 0.42, 0.48, 1), (0.82, 0.36, 0.58, 1), (0.56, 0.30, 0.62, 1), (0.34, 0.24, 0.56, 1)]
for k, cor in enumerate(CEU):     # céu do pôr do sol em faixas largas (atrás de tudo)
    fx_ = caixa(_id("ceuF"), (X, 60, 3 + k * 9), (160, 0.5, 9.2), cor, unico=f"ceu{k}"); NEON.append(fx_.data.materials[0])
solF = cilindro("solF", (X, 58, 11), 7.0, 0.3, (1.0, 0.86, 0.45, 1), seg=48, unico="solF"); solF.rotation_euler = (math.radians(90), 0, 0); NEON.append(solF.data.materials[0])
for k in range(4):
    caixa(_id("solRisca"), (X, 57.6, 6.5 + k * 1.4), (14.5, 0.2, 0.28 + 0.12 * k), CEU[1], unico="ceu1")
mar = caixa("marF", (X, 40, 0.0), (160, 30, 0.2), (0.32, 0.36, 0.66, 1))
pxF = pixel_z("pixelF", (X - 0.3, 0.6, 0), 0); respirar(pxF, t0, t1)
pnl = caixa_fio("painelF", (X - 0.3, -0.6, 1.8), (2.6, 0.1, 1.6), CIANO, 0.04)
key(pnl, "scale", B[5][0] + 0.3, (1, 1, 1)); key(pnl, "scale", B[5][0] + 1.0, (0.001, 1, 0.001)); visivel(pnl, t0, B[5][0] + 1.1)
apontar(pxF, B[5][0] + 0.2, 0.8, "D", 10); pensar(pxF, T(5, "costuras") - 0.2, 2.0); acenar(pxF, T(5, "agora") - 0.1, 1.4)
apontar(pxF, T(5, "comenta") - 0.1, 1.4, "D", -10); comemorar(pxF, T(5, "inscreve") - 0.1, 1.4); apontar(pxF, T(5, "clica") - 0.1, 2.0, "E", 60)
acenar(pxF, T(5, "dentro") + 0.6, 1.6)
for k, (x, y, cor) in enumerate(((-9, 3.4, AZUL), (7, 3.4, ROSA))):
    c = carrinho(_id("carF"), (X + x, y, 0), cor, 1.0); andar_x(c, t0, t1, X + x, X + x + (8 if k else -8))
TF = FIM_NARR - TELA_FINAL + 15.2     # início da tela final (= FIM - 20 s)
tomadas([
    (ZF[0], (X - 1.2, -6.6, 2.3), (X - 0.4, 0.8, 1.9), (X - 0.8, -6.2, 2.3), (X - 0.4, 0.8, 1.9)),
    (T(5, "quando") - 0.2, (X, -13.0, 2.6), (X, 6, 3.2), (X + 0.8, -12.4, 2.6), (X + 0.4, 6, 3.2)),
    (T(5, "agora") - 0.2, (X - 0.6, -5.4, 2.6), (X - 0.3, 0.8, 2.2), (X - 0.3, -5.1, 2.6), (X - 0.3, 0.8, 2.2)),
    (T(5, "comenta") - 0.2, (X + 1.6, -8.4, 2.0), (X, 1.2, 2.2), (X + 0.8, -8.0, 2.0), (X, 1.2, 2.2)),
    (T(5, "inscreve") - 0.2, (X - 0.4, -5.6, 2.4), (X - 0.3, 0.8, 2.0), (X - 0.2, -5.3, 2.4), (X - 0.3, 0.8, 2.0)),
    (TF, (X, -15.0, 2.4), (X, 10, 5.2), (X, -18.5, 2.6), (X, 10, 5.6)),
], ZF[1])
zona_fim([(t0 - 0.1, t1 + 0.1)])

# ================================================================= render
aplicar_zonas()
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
for fc in alvo.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
PC = os.environ.get("QUALIDADE") == "pc"
modo_cartoon(samples=int(os.environ.get("AMOSTRAS", "8")))
scn.render.resolution_x, scn.render.resolution_y = 1920, 1080        # 16:9 (o modo cartoon assume vertical)
scn.render.resolution_percentage = 100
scn.render.fps = 30
for m in set(BRILHO):
    b = m.node_tree.nodes.get("Principled BSDF")
    if b:
        b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value; b.inputs["Emission Strength"].default_value = 0.8
for m in set(NEON):
    b = m.node_tree.nodes.get("Principled BSDF")
    if b:
        b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value; b.inputs["Emission Strength"].default_value = 2.5
# botões do controle acendem em sequência (0 a ~9,5 s) e piscam todos no "travar o console"
for k, m in enumerate(ctl_mats):
    b = m.node_tree.nodes.get("Principled BSDF"); e = b.inputs["Emission Strength"]
    b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value
    for j in range(5):
        tk = 0.25 + j * 1.9 + k * 0.45
        for tt, v in ((tk - 0.02, 0.0), (tk, 6.0), (tk + 0.35, 0.0)):
            e.default_value = v; e.keyframe_insert("default_value", frame=max(1, f(tt)))
    for tt, v in ((T(0, "travar") - 0.02, 0.0), (T(0, "travar"), 8.0), (T(0, "ignora") + 0.6, 8.0)):
        e.default_value = v; e.keyframe_insert("default_value", frame=f(tt))

modo = ARGS[0]
if modo == "quadros":
    print("FRAMES", scn.frame_end)
elif modo == "render":
    ini = int(ARGS[1]) if len(ARGS) > 1 else 1; fim = int(ARGS[2]) if len(ARGS) > 2 else scn.frame_end
    pasta = os.path.join(A, "frames"); os.makedirs(pasta, exist_ok=True)
    s = scn.render.image_settings; s.file_format = "PNG"; s.color_mode = "RGB"; s.color_depth = "8"; s.compression = 70
    for q in range(ini, fim + 1):
        out = os.path.join(pasta, f"{q:05d}.png")
        if os.path.exists(out) and os.path.getsize(out) > 1000: continue
        scn.frame_set(q); scn.render.filepath = out[:-4] + ".tmp.png"; bpy.ops.render.render(write_still=True)
        os.replace(out[:-4] + ".tmp.png", out)
elif len(ARGS) > 2 and ARGS[1] == "preview":
    scn.render.resolution_percentage = int(os.environ.get("PCT", "33"))
    s = scn.render.image_settings; s.file_format = "JPEG"; s.quality = 92
    os.makedirs(os.path.join(A, "preview"), exist_ok=True)
    for t in [float(x) for x in ARGS[2].split(",")]:
        scn.frame_set(f(t)); scn.render.filepath = os.path.join(A, "preview", f"p_{t:06.2f}.jpg"); bpy.ops.render.render(write_still=True)
else:
    print("FRAMES", scn.frame_end)

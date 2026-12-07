"""Renderizador do PC do dono (GPU GTX 1660 Super). Roda sozinho num terminal:
    python render_fila/worker.py
Fica olhando render_fila/pendente/ na branch, pega o pedido mais antigo, renderiza TODOS os quadros
a 30 FPS em 1080x1920 (EEVEE na GPU), monta o final.mp4 com o compor.py, sobe no Picsart e grava
render_fila/pronto/<pedido>.json com a URL. As sessões da nuvem leem o "pronto" e agendam.

Pedido (render_fila/pendente/<id>.json):
  {"pasta": "serie-games/producao/2026-11-29_x", "cena": "tiktok-geopolitica/motor/cena_x.py",
   "env": {"REALISTA": "1"}, "sessao": "games", "criado": "2026-11-29T13:40:00Z"}
Tudo o que a cena e o compor precisam (narracao.mp3, legendas.json, palavras.json, grafismos.json,
curtir.mp3 se houver, capa) tem que estar commitado na pasta. frames/ e final.mp4 não vão para o git.

Horários: todos em UTC, ISO com "Z" (desde 29/11, proposta G1).
Batimento: enquanto o Blender renderiza, a cada BATIMENTO_S segundos (padrão 600 = 10 min) o worker grava
em em_andamento/<id>.json os campos "batimento", "quadros_feitos" e "quadros_total" e sobe só esse arquivo.
As sessões da nuvem conferem com ferramentas/vigiar_render.py: 30 min sem batimento = plano B.
Se o pedido sumir de em_andamento/ (a nuvem assumiu no plano B), o worker termina o Blender e não sobe nada.
Se ao terminar o pronto/<id>.json já tiver status "plano_b", grava só pronto/<id>__pc.json como registro.
Pedido da Parte 1 (Negócio e Automação Peça por Peça, desde 29/11, proposta P1):
  {"tipo": "parte1", "pasta": "automacao-ia/producao/01-whatsapp-22h", "cena": "automacao-ia/producao/01-whatsapp-22h/cena.py",
   "env": {"QUALIDADE": "pc"}, "quadros": 1529, "sessao": "negocio-automacao", "criado": "...Z"}
  O worker roda `blender -b -P cena.py -- render 1 <quadros>` (a cena pula os quadros que já existem, então reiniciar
  retoma), depois `python compor.py` (gera final.mp4) e `python compor.py capa` (gera capa.jpg) dentro da pasta,
  sobe o final.mp4 no Picsart e devolve pronto/<id>.json com a url (+ capa.jpg no git).

Esteira (G10, dono 07/12): o pós-Blender de um pedido (conferir se a nuvem assumiu, compor/montagem, capa, Picsart,
pronto/ + git) roda numa thread enquanto o próximo pedido já entra no Blender. Só 1 Blender por vez, no máximo 1
pós-processamento em paralelo (o pós do pedido N termina antes de começar o do N+1, então pronto/ sai na mesma ordem),
e todo comando git passa pelo GIT_LOCK (nunca dois git ao mesmo tempo). Formato dos JSON e pastas não mudaram.
Ctrl+C: o Blender para na hora, o pós-processamento em andamento termina antes de o worker sair."""
import json, os, sys, time, glob, shutil, subprocess, socket, datetime, re, threading

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRANCH = "claude/nifty-noether-jtt32a"
REMOTO = "refs/remotes/origin/" + BRANCH   # atualizado por "git fetch origin BRANCH"
BLENDER = os.environ.get("BLENDER") or next((p for p in sorted(glob.glob(r"C:\Render\blender-4.2*\blender.exe") + glob.glob(r"C:\Render\blender-4.2*\*\blender.exe")) + [
    r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe",
    r"C:\Program Files\Blender Foundation\Blender\blender.exe",
    r"C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe",
    r"C:\Program Files\Steam\steamapps\common\Blender\blender.exe", shutil.which("blender") or ""] if p and os.path.exists(p)), "blender")
NOME = socket.gethostname()
PY = sys.executable
BATIMENTO_S = int(os.environ.get("BATIMENTO_S", "600"))   # 10 min
TRAVADO_S = int(os.environ.get("TRAVADO_S", "1200"))     # 20 min sem quadro novo = Blender congelado
TENTATIVAS = 3                                            # 1ª + 2 reinícios
ESPERA_S = int(os.environ.get("ESPERA_S", "60"))          # intervalo do laço quando a fila está vazia
FILA = os.path.join(RAIZ, "render_fila")

GIT_LOCK = threading.RLock()   # serializa TODO comando git (worker + thread do pós-processamento)
# Filhos do pós-processamento em outro grupo de processos: o Ctrl+C do terminal não mata o compor/curl/git no meio.
ISOLADO = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
EM_POS = {}                    # job_id -> pasta dos pedidos que estão no pós-processamento (thread)
_POS = None                    # thread do pós-processamento em andamento (no máximo 1)

def com_git(f):
    def g(*a, **kw):
        with GIT_LOCK: return f(*a, **kw)
    g.__name__, g.__doc__ = f.__name__, f.__doc__
    return g

class Assumido(Exception):
    """A nuvem assumiu o pedido (plano B): ele sumiu de em_andamento/ ou o pronto/ está com status plano_b."""

def sh(cmd, **kw):
    print("  $", " ".join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    if threading.current_thread() is not threading.main_thread(): kw = dict(ISOLADO, **kw)
    return subprocess.run(cmd, cwd=RAIZ, **kw)

BACKUP = os.path.join(os.path.dirname(RAIZ), "backup_conflitos")   # C:\Render\backup_conflitos (fora do git)

def _arquivos_bloqueando(saida):
    """Lista os arquivos que o git diz que seriam sobrescritos pelo merge (untracked ou alterados no PC)."""
    lista, dentro = [], False
    for linha in saida.splitlines():
        if "would be overwritten by merge" in linha: dentro = True; continue
        if dentro:
            if linha.startswith(("\t", " ")) and linha.strip(): lista.append(linha.strip())
            else: dentro = False
    return lista

def _tirar_do_caminho(arquivos):
    """Move (nunca apaga) os arquivos locais que travam o merge para BACKUP/<data>/<caminho>.
    Se o arquivo é rastreado e só foi alterado no PC, guarda a cópia e volta a versão do git."""
    pasta = os.path.join(BACKUP, datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S"))
    for rel in arquivos:
        orig = os.path.join(RAIZ, rel)
        if not os.path.exists(orig): continue
        dest = os.path.join(pasta, rel); os.makedirs(os.path.dirname(dest), exist_ok=True)
        rastreado = sh(["git", "ls-files", "--error-unmatch", "--", rel], capture_output=True).returncode == 0
        if rastreado:
            shutil.copy2(orig, dest); sh(["git", "checkout", "--", rel])
        else:
            shutil.move(orig, dest)
        print(f"  conflito resolvido: {rel} -> {dest}", flush=True)

@com_git
def git_sync():
    """fetch + merge. Se o merge for barrado por arquivo local (untracked ou alterado no PC), move esse arquivo
    para C:/Render/backup_conflitos e tenta de novo (desde 04/12). Se der conflito de verdade, desfaz o merge."""
    f = sh(["git", "fetch", "-q", "origin", f"+{BRANCH}:{REMOTO}"])
    for tentativa in range(2):
        m = sh(["git", "merge", "-q", "--no-edit", REMOTO], capture_output=True, text=True)
        if m.returncode == 0: return f.returncode == 0
        saida = (m.stdout or "") + (m.stderr or ""); print(saida, flush=True)
        bloq = _arquivos_bloqueando(saida)
        if os.path.exists(os.path.join(RAIZ, ".git", "MERGE_HEAD")): sh(["git", "merge", "--abort"])
        if not bloq or tentativa: return False
        _tirar_do_caminho(bloq)
    return False

@com_git
def git_push(msg, arquivos):
    sh(["git", "add", "-A", "--"] + arquivos); sh(["git", "commit", "-q", "-m", msg, "--"] + arquivos)
    for _ in range(4):
        if sh(["git", "push", "-q", "origin", "HEAD:" + BRANCH]).returncode == 0: return True
        git_sync(); time.sleep(5)
    return False

def agora(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def caminho(pasta, job_id, sufixo=""):
    return os.path.join(FILA, pasta, job_id + sufixo + ".json")

@com_git
def no_remoto(rel):
    """O arquivo existe na branch remota (origin/<branch> do último fetch)? rel com '/' (caminho do git).
    Usa a referência origin/<branch>, não o FETCH_HEAD: o FETCH_HEAD é um arquivo único que outro processo git
    pode reescrever no meio da leitura (30/11: 4 workers ao mesmo tempo largaram o pedido por leitura falsa)."""
    return subprocess.run(["git", "cat-file", "-e", REMOTO + ":" + rel], cwd=RAIZ,
                          capture_output=True).returncode == 0

@com_git
def pronto_remoto(job_id):
    r = subprocess.run(["git", "show", f"{REMOTO}:render_fila/pronto/{job_id}.json"], cwd=RAIZ,
                       capture_output=True, text=True, encoding="utf-8", errors="ignore")
    if r.returncode != 0: return None
    try: return json.loads(r.stdout)
    except ValueError: return {}

def _assumido_1(job_id):
    if not no_remoto(f"render_fila/em_andamento/{job_id}.json"): return "sumiu de em_andamento"
    p = pronto_remoto(job_id)
    if p is not None and p.get("status") == "plano_b": return "pronto com status plano_b"
    return None

def assumido(job_id):
    """Depois de um git_sync: a nuvem assumiu este pedido? Só larga se confirmar 2 vezes, com 20 s e novo fetch
    entre as leituras (uma leitura falsa não derruba mais um render de horas)."""
    m = _assumido_1(job_id)
    if not m: return None
    time.sleep(20); git_sync()
    return _assumido_1(job_id)

@com_git
def soltar(job_id):
    """Plano B: descarta o que o worker tinha de local para este pedido e volta a ficar igual à branch."""
    extra = subprocess.run(["git", "diff", "--name-only", REMOTO + "...HEAD"], cwd=RAIZ,
                           capture_output=True, text=True).stdout.split()
    if all(a.startswith("render_fila/") for a in extra):
        sh(["git", "reset", "-q", "--keep", REMOTO])
    else:
        print("  aviso: há commits locais fora de render_fila/; não mexi no repositório", flush=True)
    git_sync()

def contar_quadros(pasta):
    d = os.path.join(pasta, "frames")
    try: return sum(1 for n in os.listdir(d) if os.path.isfile(os.path.join(d, n)))
    except OSError: return 0

def bater(job_id, job, pasta, n):
    """Grava o batimento em em_andamento/<id>.json e sobe só esse arquivo. Levanta Assumido se a nuvem assumiu."""
    git_sync()
    motivo = assumido(job_id)
    if motivo: raise Assumido(motivo)
    job.update(batimento=agora(), quadros_feitos=contar_quadros(pasta), quadros_total=n)
    arq = caminho("em_andamento", job_id)
    with GIT_LOCK:
        with open(arq, "w", encoding="utf-8") as fh: json.dump(job, fh, ensure_ascii=False, indent=1)
        rel = os.path.relpath(arq, RAIZ)
        ok = git_push(f"render: {job_id} batimento {job['quadros_feitos']}/{n}", [rel])
    if not ok: print("  batimento não subiu (tento de novo no próximo)", flush=True)

@com_git
def pegar():
    git_sync()
    # P6 (30/11): pedido que ficou em em_andamento/ com o nome DESTE PC é órfão (só roda 1 worker por PC):
    # retoma de onde parou (a cena pula os quadros prontos), sem precisar devolver à mão para pendente/.
    for p in sorted(glob.glob(os.path.join(FILA, "em_andamento", "*.json")), key=os.path.getmtime):
        try: job = json.load(open(p, encoding="utf-8"))
        except ValueError: continue
        if job.get("worker") == NOME:
            job_id = os.path.splitext(os.path.basename(p))[0]
            if job_id in EM_POS: continue   # não é órfão: está no pós-processamento (thread)
            job["retomado"] = agora(); print(f"== retomando {job_id} (ficou em andamento neste PC)", flush=True)
            return job_id, job
    for p in sorted(glob.glob(os.path.join(FILA, "pendente", "*.json")), key=os.path.getmtime):
        job_id = os.path.splitext(os.path.basename(p))[0]
        job = json.load(open(p, encoding="utf-8")); job["worker"] = NOME; job["inicio"] = agora()
        dst = caminho("em_andamento", job_id)
        json.dump(job, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.remove(p)
        if git_push(f"render: {NOME} pegou {job_id}", ["render_fila"]): return job_id, job
        git_sync()   # outra máquina pegou antes
    return None, None

def subir_picsart(final):
    out = subprocess.run(["curl", "-sS", "--fail-with-body", "-F", "file=@" + final + ";type=video/mp4", "-F", "type=picsart-mcp",
                          "https://upload.picsart.com/v2/files"], capture_output=True, text=True, **ISOLADO).stdout
    return json.loads(out)["response"]["url"]

def contar_png(pasta):
    d = os.path.join(pasta, "frames")
    try: return sum(1 for x in os.listdir(d) if x.endswith(".png") and not x.endswith(".tmp.png"))
    except OSError: return 0

def render_parte1(job_id, job):
    """Pedido "parte1": cena do motor empreendedorismo/motor/estudio3d.py + compor.py da própria pasta."""
    pasta = os.path.join(RAIZ, job["pasta"]); cena = os.path.join(RAIZ, job["cena"])
    n = int(job["quadros"])
    env = dict(os.environ, **{k: str(v) for k, v in job.get("env", {}).items()})
    env.pop("PREVIA", None); env.pop("RES", None)          # render final: 1080x1920 cheio, sem passo
    t0 = time.time(); job["inicio_render"] = agora()
    for tentativa in range(1, TENTATIVAS + 1):
        travou = False
        with open(os.path.join(pasta, "render_pc.log"), "a" if tentativa > 1 else "w") as log:
            if tentativa > 1: log.write(f"\n=== reinício {tentativa} (Blender congelado); a cena pula os quadros prontos ===\n")
            proc = subprocess.Popen([BLENDER, "-b", "-P", cena, "--", "render", "1", str(n)],
                                    cwd=pasta, env=env, stdout=log, stderr=subprocess.STDOUT)
            try:
                proximo = 0.0; ult_q = contar_png(pasta); ult_t = time.time()
                while proc.poll() is None:
                    if time.time() >= proximo:
                        bater(job_id, job, pasta, n); proximo = time.time() + BATIMENTO_S
                    q = contar_png(pasta)
                    if q != ult_q: ult_q, ult_t = q, time.time()
                    elif time.time() - ult_t > TRAVADO_S:
                        print(f"  Blender sem quadro novo há {TRAVADO_S // 60} min: reiniciando ({tentativa}/{TENTATIVAS})", flush=True)
                        proc.kill(); proc.wait(); travou = True; break
                    time.sleep(5)
            except BaseException:
                proc.kill(); proc.wait(); raise
        if not travou: break
    else:
        raise RuntimeError(f"Blender congelou {TENTATIVAS} vezes (veja render_pc.log)")
    if proc.returncode != 0: raise RuntimeError("blender falhou (veja render_pc.log)")
    if contar_png(pasta) < n: raise RuntimeError(f"faltam quadros: {contar_png(pasta)}/{n}")
    t_render = time.time() - t0
    def pos():   # roda na thread do pós-processamento, com o próximo pedido já no Blender
        git_sync()
        motivo = assumido(job_id)
        if motivo: raise Assumido(motivo)
        if subprocess.run([PY, "compor.py"], cwd=pasta, **ISOLADO).returncode != 0: raise RuntimeError("compor falhou")
        subprocess.run([PY, "compor.py", "capa"], cwd=pasta, **ISOLADO)   # capa.jpg (opcional)
        url = subir_picsart(os.path.join(pasta, "final.mp4"))
        return {"url": url, "quadros": n, "quadros_feitos": contar_png(pasta), "min_render": round(t_render / 60, 1)}
    return pos

def render_longo(job_id, job):
    """Pedido "longo" (YouTube 16:9): só ffmpeg, sem Blender. Roda ferramentas/montar_longo.py <pasta>
    (baixa os Shorts das URLs do longo.json, monta final.mp4 + folha.jpg + capitulos.txt) e sobe no Picsart."""
    pasta = os.path.join(RAIZ, job["pasta"]); t0 = time.time(); job["inicio_render"] = agora()
    env = dict(os.environ); env.pop("PREVIA", None)
    with open(os.path.join(pasta, "render_pc.log"), "w") as log:
        proc = subprocess.Popen([PY, os.path.join(RAIZ, "ferramentas", "montar_longo.py"), pasta],
                                cwd=RAIZ, env=env, stdout=log, stderr=subprocess.STDOUT)
        proximo = 0.0
        while proc.poll() is None:
            if time.time() >= proximo:
                bater(job_id, job, pasta, 0); proximo = time.time() + BATIMENTO_S
            time.sleep(5)
    if proc.returncode != 0: raise RuntimeError("montar_longo falhou (veja render_pc.log)")
    t_render = time.time() - t0
    def pos():   # só o envio vai para a thread; a montagem (com batimento) roda no lugar do Blender
        url = subir_picsart(os.path.join(pasta, "final.mp4"))
        cap = os.path.join(pasta, "capitulos.txt")
        return {"url": url, "capitulos": open(cap, encoding="utf-8").read() if os.path.exists(cap) else "",
                "min_render": round(t_render / 60, 1)}
    return pos

def render(job_id, job):
    """Parte do Blender (1 por vez, na thread principal). Devolve a função pos() do pós-processamento,
    que roda na thread da esteira e devolve o dicionário do resultado (url etc.)."""
    if job.get("tipo") == "longo": return render_longo(job_id, job)
    if job.get("tipo") == "parte1": return render_parte1(job_id, job)
    pasta = os.path.join(RAIZ, job["pasta"]); cena = os.path.join(RAIZ, job["cena"])
    env = dict(os.environ, RES="1080", PASSO="1", **{k: str(v) for k, v in job.get("env", {}).items()})
    pr = subprocess.run([BLENDER, "-b", "--factory-startup", "-P", cena, "--", pasta], cwd=RAIZ, env=env,
                        capture_output=True, text=True, errors="ignore", timeout=1800)
    saida = (pr.stdout or "") + (pr.stderr or "")
    open(os.path.join(pasta, "render_pc_probe.log"), "w", encoding="utf-8").write(saida)
    m = re.search(r"FRAMES (\d+)", saida)
    if not m: raise RuntimeError("a cena nao informou FRAMES. Fim do log: " + saida[-1500:])
    n = int(m.group(1))
    shutil.rmtree(os.path.join(pasta, "frames"), ignore_errors=True)
    t0 = time.time(); job["inicio_render"] = agora()
    inicio_q = 1
    for tentativa in range(1, TENTATIVAS + 1):
        travou = False
        with open(os.path.join(pasta, "render_pc.log"), "a" if tentativa > 1 else "w") as log:
            if tentativa > 1: log.write(f"\n=== reinício {tentativa} a partir do quadro {inicio_q} (Blender congelado) ===\n")
            proc = subprocess.Popen([BLENDER, "-b", "--factory-startup", "-P", cena, "--", pasta, "range", f"{inicio_q},{n}"],
                                    cwd=RAIZ, env=env, stdout=log, stderr=subprocess.STDOUT)
            try:
                proximo = 0.0; ult_q = contar_quadros(pasta); ult_t = time.time()
                while proc.poll() is None:
                    if time.time() >= proximo:
                        bater(job_id, job, pasta, n); proximo = time.time() + BATIMENTO_S
                    q = contar_quadros(pasta)
                    if q != ult_q: ult_q, ult_t = q, time.time()
                    elif time.time() - ult_t > TRAVADO_S:   # watchdog: nenhum quadro novo em 20 min
                        print(f"  Blender sem quadro novo há {TRAVADO_S // 60} min: reiniciando ({tentativa}/{TENTATIVAS})", flush=True)
                        proc.kill(); proc.wait(); travou = True; break
                    time.sleep(5)
            except BaseException:
                proc.kill(); proc.wait(); raise
        if not travou: break
        feitos = sorted(int(x[2:6]) for x in os.listdir(os.path.join(pasta, "frames")) if x.startswith("f_") and x.endswith(".jpg")) if os.path.isdir(os.path.join(pasta, "frames")) else []
        inicio_q = (feitos[-1] + 1) if feitos else 1
        if inicio_q > n: break
    else:
        raise RuntimeError(f"Blender congelou {TENTATIVAS} vezes (veja render_pc.log)")
    if not travou and proc.returncode != 0: raise RuntimeError("blender falhou (veja render_pc.log)")
    t_render = time.time() - t0
    def pos():   # roda na thread do pós-processamento, com o próximo pedido já no Blender
        git_sync()
        motivo = assumido(job_id)
        if motivo: raise Assumido(motivo)   # a nuvem assumiu bem no fim: não compor nem subir
        r = subprocess.run([PY, os.path.join(RAIZ, "tiktok-geopolitica", "motor", "compor.py"), pasta, os.path.join(pasta, "grafismos.json")],
                           cwd=RAIZ, **ISOLADO)
        if r.returncode != 0: raise RuntimeError("compor falhou")
        url = subir_picsart(os.path.join(pasta, "final.mp4"))
        return {"url": url, "quadros": n, "quadros_feitos": contar_quadros(pasta), "min_render": round(t_render / 60, 1)}
    return pos

MTIME = os.path.getmtime(os.path.abspath(__file__))

def entregar(job_id, job):
    """Grava o resultado. Se a nuvem já fez o plano B, não sobrescreve: grava pronto/<id>__pc.json como registro."""
    git_sync()
    em_and = caminho("em_andamento", job_id)
    plano_b = assumido(job_id)
    with GIT_LOCK:   # gravar pronto/ + commit + push sem outro git no meio
        if plano_b:
            destino = caminho("pronto", job_id, "__pc"); job["obs"] = "registro do PC; a nuvem fez o plano B"
            soltar(job_id)
        else:
            destino = caminho("pronto", job_id)
            if os.path.exists(em_and): os.remove(em_and)
        with open(destino, "w", encoding="utf-8") as fh: json.dump(job, fh, ensure_ascii=False, indent=1)
        extras = [os.path.join(job["pasta"], n) for n in ("capa.jpg", "folha.jpg", "capitulos.txt")]
        git_push(f"render: {job_id} {job['status']}" + (" (registro do PC)" if destino.endswith("__pc.json") else ""),
                 ["render_fila"] + [e for e in extras if os.path.exists(os.path.join(RAIZ, e))])
    print(f"== {job_id}: {job['status']} {job.get('url','')} -> {os.path.relpath(destino, RAIZ)}", flush=True)

def _pos_thread(job_id, job, pos):
    """Thread da esteira: compor/montagem, Picsart e entrega. Falha vira status "erro" em pronto/, como antes."""
    try:
        try: job.update(pos(), fim=agora(), status="ok")
        except Assumido as e:
            print(f"== {job_id}: a nuvem assumiu ({e}); nada subiu", flush=True); soltar(job_id); return
        except Exception as e:
            job.update(fim=agora(), status="erro", erro=str(e)[-1500:]); print(f"ERRO no pós de {job_id}:", e, flush=True)
        entregar(job_id, job)
    except Exception as e:
        print(f"falha no pós de {job_id}:", e, flush=True)   # fica em em_andamento/: o pegar() retoma depois
    finally:
        EM_POS.pop(job_id, None)

def iniciar_pos(job_id, job, pos):
    global _POS
    EM_POS[job_id] = job["pasta"]
    print(f"== {job_id}: Blender terminou; pós-processamento em paralelo com o próximo pedido", flush=True)
    _POS = threading.Thread(target=_pos_thread, args=(job_id, job, pos), name="pos-" + job_id)
    _POS.start()

def esperar_pos(aviso=False):
    """Espera o pós-processamento em andamento (se houver) terminar. Ctrl+C durante a espera não o interrompe;
    devolve True se houve Ctrl+C (o laço principal sai depois de encaminhar o pedido que já tem nas mãos)."""
    ctrl_c = False
    while _POS is not None and _POS.is_alive():
        if aviso: print(f"aguardando o pós-processamento de {_POS.name[4:]} terminar...", flush=True); aviso = False
        try: _POS.join(1)
        except KeyboardInterrupt:
            ctrl_c = True; print("Ctrl+C: terminando o pós-processamento em andamento antes de sair; aguarde", flush=True)
    return ctrl_c

def instancia_unica():
    """Só um worker por PC: segura a porta local 47613. Se outro já segura, espera 10 min e sai
    (o iniciar_render.bat tenta de novo; se o worker principal cair, este assume)."""
    global _TRAVA
    _TRAVA = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try: _TRAVA.bind(("127.0.0.1", 47613)); return True
    except OSError: return False

def main():
    if not instancia_unica():
        print("Já existe um worker rodando neste PC. Esta janela fica esperando e tenta de novo em 10 min.", flush=True)
        time.sleep(600); return
    ver = subprocess.run([BLENDER, "-b", "--version"], capture_output=True, text=True, errors="ignore").stdout.splitlines()[:1]
    print(f"Renderizador {NOME} | {ver} | Blender: {BLENDER} | repo: {RAIZ}", flush=True)
    while True:
        try:
            job_id, job = pegar()
            if os.path.getmtime(os.path.abspath(__file__)) != MTIME and not job_id:
                esperar_pos(aviso=True)
                print("worker.py foi atualizado: reiniciando para carregar a versão nova", flush=True); return
            if not job_id:
                if os.environ.get("UMA_VEZ"): esperar_pos(aviso=True); return
                time.sleep(ESPERA_S); continue
            if job["pasta"] in EM_POS.values(): esperar_pos()   # mesma pasta ainda no pós: não mexer nos frames
            print(f"\n== {agora()} renderizando {job_id}: {job['pasta']}", flush=True)
            try: pos = render(job_id, job)
            except Assumido as e:
                print(f"== {job_id}: a nuvem assumiu ({e}); Blender terminado, nada subiu", flush=True)
                parar = esperar_pos(); soltar(job_id)
                if parar: break
                continue
            except Exception as e:
                job.update(fim=agora(), status="erro", erro=str(e)[-1500:]); print("ERRO:", e, flush=True)
                parar = esperar_pos(); entregar(job_id, job)   # erro entra em pronto/ depois do anterior (ordem)
                if parar: break
                continue
            parar = esperar_pos()    # no máximo 1 pós-processamento; o do pedido anterior termina antes
            iniciar_pos(job_id, job, pos)   # o Blender deste pedido já terminou: o pós roda mesmo com Ctrl+C
            if parar: print("\nCtrl+C recebido.", flush=True); break
        except KeyboardInterrupt:
            print("\nCtrl+C: Blender parado.", flush=True); break
        except Exception as e: print("falha no ciclo:", e, flush=True); time.sleep(ESPERA_S)
    esperar_pos(aviso=True)

if __name__ == "__main__": main()

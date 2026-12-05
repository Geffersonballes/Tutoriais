"""Vigia uma live da Kick: grava pedaços de 10 s (guarda 15 min) e olha o chat; quando as risadas disparam, corta o trecho.
uso: python3 -I gaules_live.py <canal> <pasta_de_trabalho> [--enviar <clone_do_repo>]
  --enviar (PC do dono, 05/12): cada corte bom sobe no Picsart e vira render_fila/cortes_live/<canal>_<nome>.json
  (url + risadas + chat) com commit/push nesse clone; a sessão da nuvem baixa no lote. Roda em Linux e Windows."""
import asyncio, json, os, re, shutil, subprocess, sys, time, glob, collections, urllib.request
import numpy as np

CH, WD = sys.argv[1], os.path.abspath(sys.argv[2])
ENVIAR = os.path.abspath(sys.argv[sys.argv.index("--enviar") + 1]) if "--enviar" in sys.argv else None
BRANCH = "claude/nifty-noether-jtt32a"
EU = open(os.path.abspath(__file__), "rb").read()   # se o git trouxer versão nova, o vigia sai e o .bat religa
STAT = {"inicio": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "picos": 0, "pgl": 0, "enviados": 0,
        "erros": 0, "chat_msgs15s": None, "segmentos": 0}
SEG, RAW = os.path.join(WD, "seg"), os.path.join(WD, "raw")
os.makedirs(SEG, exist_ok=True); os.makedirs(RAW, exist_ok=True)
LAUGH = re.compile(r"(k{3,}|K{3,}|kek|lul|lmao|hahah|ahaha|rsrs|😂|🤣|xd\b|omegalul|pepelaugh|icant)", re.I)
KEEP_SEC = 15 * 60
PRE, POST, COOLDOWN = 45, 12, 150
MIN_LAUGHS = 15        # 10 dava alarme falso em lance de jogo (dono, 05/12)
PGL_REF = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pgl_ref.npy")).astype(float)

def pgl_share(f):
    """Fração dos quadros (1 a cada 5 s) com o placar da PGL no topo: partida no ar = não serve para Short."""
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-vf",
                        "fps=1/5,crop=600:80:660:20,scale=96:16,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True).stdout
    a = np.frombuffer(r, np.uint8).astype(float).reshape(-1, 16, 96)
    return float(np.mean([np.abs(x - PGL_REF).mean() < 15 for x in a])) if len(a) else 0.0

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)

def channel_info():
    req = urllib.request.Request(f"https://kick.com/api/v2/channels/{CH}", headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=20))

async def recorder():
    while True:
        try:
            info = channel_info()
        except Exception as e:
            log("ERR info", e); await asyncio.sleep(30); continue
        if not info.get("livestream"):
            log("OFFLINE"); await asyncio.sleep(120); continue
        err = open(os.path.join(WD, "streamlink.err"), "ab")
        sl = subprocess.Popen([sys.executable, "-m", "streamlink", "--stdout", f"https://kick.com/{CH}", "best"],
                              stdout=subprocess.PIPE, stderr=err, stdin=subprocess.DEVNULL)
        ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", "-", "-map", "0:v:0", "-map", "0:a:0", "-c", "copy",
                               "-f", "segment", "-segment_time", "10", "-reset_timestamps", "1", "-strftime", "1",
                               os.path.join(SEG, "%Y%m%d%H%M%S.ts")], stdin=sl.stdout)
        sl.stdout.close()
        rc = await asyncio.to_thread(ff.wait)
        sl.kill(); err.close()
        log("recorder restarted rc", rc); await asyncio.sleep(5)

def seg_t(f):
    """Hora (epoch) do início do pedaço, pelo nome AAAAMMDDhhmmss.ts (o %s do ffmpeg não existe no Windows)."""
    return time.mktime(time.strptime(os.path.basename(f)[:14], "%Y%m%d%H%M%S"))

async def janitor():
    ultimo_bat = 0
    while True:
        now = time.time()
        if ENVIAR and now - ultimo_bat > 3600:
            ultimo_bat = now
            await asyncio.to_thread(batimento)
        for f in glob.glob(SEG + "/*.ts"):
            try:
                if now - seg_t(f) > KEEP_SEC: os.remove(f)
            except (ValueError, OSError): pass
        for f in glob.glob(RAW + "/**/*.mp4", recursive=True):   # cortes brutos: guarda 2 dias
            if now - os.path.getmtime(f) > 2 * 86400:
                try: os.remove(f)
                except OSError: pass
        await asyncio.sleep(30)

def cut(t_center, score, top):
    t0, t1 = t_center - PRE, t_center + POST
    segs = sorted((seg_t(f), f) for f in glob.glob(SEG + "/*.ts"))
    use = [f for s, f in segs if s + 10 > t0 and s < t1]
    if not use:
        log("ERR no segments"); return
    first = min(seg_t(f) for f in use)
    lst = os.path.join(RAW, "list.txt")
    open(lst, "w").write("".join("file '" + f.replace("\\", "/") + "'\n" for f in use))
    name = time.strftime("%Y%m%d_%H%M%S", time.localtime(t_center))
    out = os.path.join(RAW, name + ".mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-ss", str(max(0, t0 - first)), "-t", str(t1 - t0), "-c", "copy", out])
    json.dump({"score": score, "chat": top}, open(out[:-4] + ".meta.json", "w"), ensure_ascii=False)
    share = pgl_share(out)
    if share >= 0.5:   # partida da PGL em destaque: guarda à parte e não avisa (economia de token, dono 05/12)
        os.makedirs(os.path.join(RAW, "pgl"), exist_ok=True)
        for x in (out, out[:-4] + ".meta.json"):
            shutil.move(x, os.path.join(RAW, "pgl", os.path.basename(x)))
        STAT["pgl"] += 1
        log("SKIP pgl", name, "laughs", score, "pgl", round(share, 2)); return
    log("CLIP", out, "laughs", score, "pgl", round(share, 2))
    if ENVIAR:
        enviar(out, name, score, top, share)

def enviar(out, name, score, top, share):
    """PC → nuvem: sobe o corte no Picsart e registra o link no git (render_fila/cortes_live/)."""
    try:
        r = subprocess.run(["curl", "-sS", "--fail-with-body", "-F", "file=@" + out + ";type=video/mp4",
                            "-F", "type=picsart-mcp", "https://upload.picsart.com/v2/files"], capture_output=True, text=True)
        url = json.loads(r.stdout)["response"]["url"]
    except Exception as e:
        log("ERR upload", repr(e)[:120]); return
    d = os.path.join(ENVIAR, "render_fila", "cortes_live"); os.makedirs(d, exist_ok=True)
    rel = f"render_fila/cortes_live/{CH}_{name}.json"
    json.dump({"canal": CH, "nome": name, "url": url, "score": score, "chat": top, "pgl": round(share, 2),
               "criado": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
              open(os.path.join(ENVIAR, rel), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if git_push(rel, f"corte da live {CH} {name}"):
        STAT["enviados"] += 1; log("ENVIADO", rel)
    else:
        STAT["erros"] += 1; log("ERR push", rel)

def git_push(rel, msg):
    g = lambda *a: subprocess.run(["git", *a], cwd=ENVIAR, capture_output=True, text=True)
    g("add", rel); g("commit", "-q", "-m", msg)
    for _ in range(4):
        g("pull", "-q", "--rebase", "origin", BRANCH)
        if g("push", "-q", "origin", "HEAD:" + BRANCH).returncode == 0:
            return True
        time.sleep(10)
    return False

def batimento():
    """PC → nuvem, 1×/hora: status do vigia (a nuvem vê se o PC está gravando mesmo sem corte bom)."""
    STAT["agora"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    STAT["segmentos"] = len(glob.glob(SEG + "/*.ts"))
    rel = f"render_fila/cortes_live/status_{CH}.json"
    os.makedirs(os.path.join(ENVIAR, "render_fila", "cortes_live"), exist_ok=True)
    json.dump(STAT, open(os.path.join(ENVIAR, rel), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    git_push(rel, f"vigia da live {CH}: batimento")
    if open(os.path.abspath(__file__), "rb").read() != EU:
        log("versão nova do vigia no git: saindo para o .bat religar"); os._exit(0)

async def chat():
    cid = channel_info()["id"]
    url = f"https://kick.com/api/v2/channels/{cid}/messages"
    seen = collections.deque(maxlen=2000); seen_set = set()
    times = collections.deque()
    hist = collections.deque(maxlen=120)
    last_clip = 0; nxt = time.time() + 5; first = True; last_stat = 0
    while True:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            msgs = (await asyncio.to_thread(lambda: json.load(urllib.request.urlopen(req, timeout=10))))["data"]["messages"]
            if first: log("chat connected (poll)"); first = False
            for m in msgs:
                if m["id"] in seen_set: continue
                if len(seen) == seen.maxlen: seen_set.discard(seen[0])
                seen.append(m["id"]); seen_set.add(m["id"])
                txt = m.get("content", "")
                times.append((time.time(), bool(LAUGH.search(txt)), txt))
        except Exception as e:
            log("chat poll error", repr(e)[:100])
        now = time.time()
        if now >= nxt:
            nxt = now + 5
            while times and now - times[0][0] > 15:
                times.popleft()
            laughs = sum(1 for t in times if t[1])
            base = sorted(hist)[len(hist) // 2] if len(hist) >= 24 else None
            hist.append(laughs)
            if base is not None and laughs >= max(MIN_LAUGHS, 3 * base + 4) and now - last_clip > COOLDOWN:
                last_clip = now
                top = [t[2] for t in times if t[1]][:15]
                STAT["picos"] += 1
                log("SPIKE laughs", laughs, "base", base)
                async def later(t=now, sc=laughs, tp=top):
                    await asyncio.sleep(POST + 12)
                    await asyncio.to_thread(cut, t - 8, sc, tp)
                asyncio.create_task(later())
            if now - last_stat > 600:
                last_stat = now; STAT["chat_msgs15s"] = len(times)
                log("stat laughs", laughs, "base", base, "msgs15s", len(times))
        await asyncio.sleep(3.0)   # 1,5 s dava 429 da Kick

async def main():
    await asyncio.gather(recorder(), janitor(), chat())

asyncio.run(main())

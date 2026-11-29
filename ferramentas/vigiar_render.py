#!/usr/bin/env python3
"""Vigia do render no PC do dono (proposta G1, aprovada em 29/11). SÓ LEITURA: não grava nada no repositório.

Lê render_fila/ da branch remota (git fetch + git show FETCH_HEAD:...) e imprime uma linha de estado por pedido:
  OK          o PC está renderizando, com progresso e previsão (ETA)
  ESPERANDO   o pedido está em pendente/ há X min (ainda dentro dos 20 min)
  PRONTO      o PC devolveu com status ok (use a url)
  PLANO B     renderizar na nuvem AGORA. Motivos:
                - não pego em 20 min (continua em pendente/)
                - em andamento há mais de 6 h
                - sem batimento há mais de 30 min (PC suspenso ou Blender travado)
                - faltam menos de 4 h para o post (--post)
                - voltou com status erro
              Junto vem o TEXTO PRONTO do aviso ao dono (regra V14).

Uso:
  python3 ferramentas/vigiar_render.py                          # todos os pedidos em pendente/ e em_andamento/
  python3 ferramentas/vigiar_render.py <id> --post 2026-11-29T13:00   # post no horário de Cuiabá
  opções de teste: --local (lê a árvore local, sem fetch), --raiz <pasta>, --agora 2026-11-29T12:00:00Z
Código de saída: 0 = ok/esperando/pronto; 2 = PLANO B; 1 = pedido não encontrado ou erro de uso.

Horários: o worker grava tudo em UTC com "Z" (desde 29/11). Para os .json antigos sem "Z": "criado" é UTC e
"inicio"/"fim"/"batimento" são horário de Cuiabá (UTC-4)."""
import argparse, datetime, json, os, subprocess, sys

BRANCH = "claude/nifty-noether-jtt32a"
UTC = datetime.timezone.utc
CUIABA = datetime.timezone(datetime.timedelta(hours=-4))   # Cuiabá não tem horário de verão
LIM_PEGAR = 20          # min em pendente/
LIM_ANDAMENTO = 6 * 60  # min em em_andamento/
LIM_BATIMENTO = 30      # min sem batimento
LIM_POST = 4 * 60       # min antes do post
NUVEM_MIN = {"games": 150, "guerra": 85}   # render na nuvem + compor + QC (medido: 147 e 82 min)
MARGEM_PC_MIN = 5       # compor + upload depois do último quadro


class Fonte:
    """Lê render_fila/ da branch remota (FETCH_HEAD) ou da árvore local."""
    def __init__(self, raiz, local):
        self.raiz, self.ref = raiz, None
        if not local:
            r = subprocess.run(["git", "fetch", "-q", "origin", BRANCH], cwd=raiz, capture_output=True, text=True)
            if r.returncode == 0:
                self.ref = "FETCH_HEAD"
            else:
                print("aviso: git fetch falhou; lendo a árvore local (pode estar atrasada)", file=sys.stderr)

    def listar(self, pasta):
        if self.ref:
            r = subprocess.run(["git", "ls-tree", "--name-only", f"{self.ref}:render_fila/{pasta}"], cwd=self.raiz,
                               capture_output=True, text=True)
            nomes = r.stdout.split() if r.returncode == 0 else []
        else:
            d = os.path.join(self.raiz, "render_fila", pasta)
            nomes = os.listdir(d) if os.path.isdir(d) else []
        return sorted(n[:-5] for n in nomes if n.endswith(".json"))

    def ler(self, pasta, job_id):
        if self.ref:
            r = subprocess.run(["git", "show", f"{self.ref}:render_fila/{pasta}/{job_id}.json"], cwd=self.raiz,
                               capture_output=True, text=True, encoding="utf-8", errors="ignore")
            if r.returncode != 0: return None
            txt = r.stdout
        else:
            p = os.path.join(self.raiz, "render_fila", pasta, job_id + ".json")
            if not os.path.exists(p): return None
            txt = open(p, encoding="utf-8").read()
        try: return json.loads(txt)
        except ValueError: return {}


def hora(txt, padrao_tz):
    """ISO -> datetime com fuso. Com 'Z' ou offset: usa o do texto; sem: padrao_tz."""
    if not txt: return None
    t = str(txt).strip().replace("Z", "+00:00")
    try: d = datetime.datetime.fromisoformat(t)
    except ValueError: return None
    return d if d.tzinfo else d.replace(tzinfo=padrao_tz)


def hm(d): return d.astimezone(CUIABA).strftime("%d/%m %H:%M") + " (Cuiabá)"


def minutos(a, b): return (a - b).total_seconds() / 60


def dur(m):
    m = int(round(m))
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


def avaliar(job_id, onde, job, agora, post):
    """Devolve (estado, linha, motivo)."""
    sessao = job.get("sessao", "?")
    criado = hora(job.get("criado"), UTC)
    inicio = hora(job.get("inicio"), CUIABA)
    falta_post = minutos(post, agora) if post else None
    motivos = []

    if onde == "pronto":
        st = job.get("status")
        if st == "ok": return "PRONTO", f"PRONTO {job_id}: status ok, url {job.get('url', '?')}", None
        if st == "plano_b": return "PRONTO", f"PRONTO {job_id}: plano B já em curso na nuvem (status plano_b)", None
        motivos.append(f"o PC devolveu com status {st or '?'}: {str(job.get('erro', ''))[:160]}")
    elif onde == "pendente":
        espera = minutos(agora, criado) if criado else None
        if espera is not None and espera >= LIM_PEGAR:
            motivos.append(f"o PC não pegou o pedido em {LIM_PEGAR} min (pendente há {dur(espera)})")
        linha_ok = f"ESPERANDO {job_id}: pendente há {dur(espera) if espera is not None else '? (sem criado)'}"
    else:  # em_andamento
        rodando = minutos(agora, inicio) if inicio else None
        bat = hora(job.get("batimento"), CUIABA) or inicio
        sem_bat = minutos(agora, bat) if bat else None
        if rodando is not None and rodando > LIM_ANDAMENTO:
            motivos.append(f"em andamento no PC há {dur(rodando)} (limite 6 h)")
        if sem_bat is not None and sem_bat > LIM_BATIMENTO:
            motivos.append(f"sem batimento do PC há {dur(sem_bat)} (limite 30 min): PC suspenso ou Blender travado")
        feitos, total = job.get("quadros_feitos"), job.get("quadros_total")
        ini_r = hora(job.get("inicio_render"), UTC)
        prog, eta = "progresso ainda não informado", None
        if total:
            prog = f"{feitos or 0}/{total} quadros ({100 * (feitos or 0) / total:.0f} %)"
            if feitos and ini_r and job.get("batimento"):
                gasto = minutos(hora(job["batimento"], UTC), ini_r)
                if gasto > 0:
                    eta = hora(job["batimento"], UTC) + datetime.timedelta(
                        minutes=gasto / feitos * (total - feitos) + MARGEM_PC_MIN)
        linha_ok = (f"OK {job_id}: no PC {job.get('worker', '?')} há {dur(rodando) if rodando is not None else '?'}, "
                    f"{prog}, último batimento há {dur(sem_bat) if sem_bat is not None else '?'}"
                    + (f", previsão de ficar pronto {hm(eta)}" if eta else ""))

    if falta_post is not None and falta_post < LIM_POST:
        motivos.append(f"faltam {dur(max(falta_post, 0))} para o post das {hm(post)} (limite 4 h)")

    if not motivos: return ("ESPERANDO" if onde == "pendente" else "OK"), linha_ok, None
    return "PLANO B", f"PLANO B {job_id} ({onde}): " + "; ".join(motivos), "; ".join(motivos)


def aviso(job_id, job, motivo, agora, post):
    nuvem = NUVEM_MIN.get(job.get("sessao"), NUVEM_MIN["games"])
    previsto = agora + datetime.timedelta(minutes=nuvem)
    de = f"do PC do dono ({job['worker']})" if job.get("worker") else "da fila do PC do dono"
    txt = (f"Render PC → nuvem: o vídeo {job_id} ({job.get('pasta', '?')}) saiu {de} e vai ser renderizado na nuvem. "
           f"Motivo: {motivo}. Novo horário previsto: vídeo pronto por volta de {hm(previsto)}")
    if post:
        txt += (f"; o post das {hm(post)} fica mantido." if previsto <= post - datetime.timedelta(minutes=15)
                else f"; o post das {hm(post)} não dá tempo e precisa ser adiado (sugestão: depois de {hm(previsto + datetime.timedelta(minutes=15))}).")
    else:
        txt += "."
    return txt


def main():
    ap = argparse.ArgumentParser(description="Vigia da fila de render do PC (só leitura).")
    ap.add_argument("id", nargs="?", help="id do pedido (nome do .json sem extensão); sem id = todos")
    ap.add_argument("--post", help="horário do post, AAAA-MM-DDTHH:MM no horário de Cuiabá")
    ap.add_argument("--local", action="store_true", help="ler a árvore local, sem git fetch")
    ap.add_argument("--raiz", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--agora", help="(teste) horário atual, ISO; sem fuso = UTC")
    a = ap.parse_args()

    agora = hora(a.agora, UTC) if a.agora else datetime.datetime.now(UTC)
    post = hora(a.post, CUIABA) if a.post else None
    if a.post and not post:
        print("erro: --post deve ser AAAA-MM-DDTHH:MM (horário de Cuiabá)"); return 1
    f = Fonte(a.raiz, a.local)

    if a.id:
        alvos = []
        for onde in ("pronto", "em_andamento", "pendente"):   # pronto primeiro: é o estado final
            j = f.ler(onde, a.id)
            if j is not None: alvos.append((a.id, onde, j)); break
        if not alvos:
            print(f"NAO ENCONTRADO {a.id}: não está em pendente/, em_andamento/ nem pronto/"); return 1
    else:
        alvos = [(i, onde, f.ler(onde, i)) for onde in ("em_andamento", "pendente") for i in f.listar(onde)]
        if not alvos:
            print("fila vazia: nada em pendente/ nem em_andamento/"); return 0

    codigo = 0
    for job_id, onde, job in alvos:
        estado, linha, motivo = avaliar(job_id, onde, job or {}, agora, post)
        print(linha)
        if estado == "PLANO B":
            codigo = 2
            print("  AVISO AO DONO (PushNotification + uma linha na conversa):")
            print("  " + aviso(job_id, job or {}, motivo, agora, post))
    return codigo


if __name__ == "__main__":
    sys.exit(main())

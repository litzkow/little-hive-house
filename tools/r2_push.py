"""Manda para o Cloudflare R2 as imagens do site que mudaram (dez/2026).

As pastas pesadas (assets/art, print, feed, occasions, email, etsy, tiktok) não ficam mais no repositório:
o site as serve do R2 (Worker lhh-assets). Depois de rodar as ferramentas que desenham imagens, rode:

    python3 tools/r2_push.py            # manda o que mudou
    python3 tools/r2_push.py --dry      # só mostra o que mandaria

Como: as imagens novas ou mudadas vão num commit só para o ramo r2-inbox; o workflow "R2: enviar imagens"
(.github/workflows/r2-sync.yml) copia para o R2 e apaga o ramo, então nada fica guardado no GitHub.
tools/r2/manifest.json.gz lembra o que já está no R2 (caminho -> tamanho e sha1), e esse sim fica no repositório.
Para pegar de volta imagens do R2 (por exemplo num computador novo): workflow com mode=backup e a pasta desejada."""
import gzip
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
FOLDERS = ["assets/art", "assets/print", "assets/feed", "assets/occasions", "assets/email", "etsy", "tiktok"]
MANIFEST = ROOT / "tools" / "r2" / "manifest.json.gz"
BATCH = 450 * 1024 * 1024        # cada envio com no máximo ~450 MB
REPO = "https://github.com/litzkow/little-hive-house.git"


def load():
    if MANIFEST.exists():
        return json.loads(gzip.decompress(MANIFEST.read_bytes()))
    return {}


def save(m):
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_bytes(gzip.compress(json.dumps(m, sort_keys=True, separators=(",", ":")).encode(), 9, mtime=0))


def sha(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:16]


def scan():
    out = {}
    for d in FOLDERS:
        base = ROOT / d
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if p.is_file() and not p.name.startswith("."):
                out[str(p.relative_to(ROOT))] = p
    return out


def inbox_busy():
    r = subprocess.run(["git", "ls-remote", "--heads", "origin", "r2-inbox"], cwd=ROOT, capture_output=True, text=True)
    return bool(r.stdout.strip())


def push(files):
    """Um commit só com estes arquivos, no ramo r2-inbox (substituído a cada envio)."""
    for _ in range(120):                      # espera o envio anterior terminar (até 1 hora)
        if not inbox_busy():
            break
        time.sleep(30)
    else:
        sys.exit("O envio anterior (ramo r2-inbox) não terminou em 1 hora: veja o workflow 'R2: enviar imagens'.")
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        for rel in files:
            dst = t / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            try:
                os.link(ROOT / rel, dst)
            except OSError:
                shutil.copy2(ROOT / rel, dst)
        url = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        g = ["git", "-c", "user.name=robo", "-c", "user.email=robo@users.noreply.github.com"]
        subprocess.run(["git", "init", "-q", "-b", "r2-inbox"], cwd=t, check=True)
        subprocess.run(["git", "add", "-A"], cwd=t, check=True)
        subprocess.run(g + ["commit", "-qm", f"Imagens para o R2 ({len(files)})"], cwd=t, check=True)
        subprocess.run(["git", "push", "-q", "-f", url or REPO, "r2-inbox"], cwd=t, check=True)
        # o ramo só tem imagens (sem o workflow dentro), então o envio não começa sozinho: aciona aqui
        subprocess.run(["gh", "workflow", "run", "r2-sync.yml", "-R", "litzkow/little-hive-house", "--ref", "main", "-f", "mode=inbox"], cwd=ROOT, check=False)


def main(dry=False, only_manifest=False):
    m = load()
    now = scan()
    changed = []
    for rel, p in sorted(now.items()):
        st = p.stat()
        old = m.get(rel)
        if old and old[0] == st.st_size and old[2] == int(st.st_mtime):
            continue                                   # mesmo tamanho e data: não abre o arquivo
        h = sha(p)
        if old and old[0] == st.st_size and old[1] == h:
            m[rel] = [st.st_size, h, int(st.st_mtime)]  # só a data mudou (touch): atualiza a data
            continue
        changed.append((rel, st.st_size, h, int(st.st_mtime)))
    print(f"{len(now)} imagens aqui, {len(changed)} novas ou mudadas")
    if dry:
        for c in changed[:40]:
            print("  ", c[0])
        return
    if only_manifest:                                  # já estão no R2 (primeira vez): só anota
        for rel, size, h, mt in changed:
            m[rel] = [size, h, mt]
        save(m)
        return
    batch, total = [], 0
    for c in changed + [None]:
        if c is None or (batch and total + c[1] > BATCH):
            if batch:
                push([b[0] for b in batch])
                for rel, size, h, mt in batch:
                    m[rel] = [size, h, mt]
                save(m)
                print(f"  enviados {len(batch)} ({total // 1048576} MB)")
            batch, total = [], 0
        if c is not None:
            batch.append(c)
            total += c[1]
    save(m)


if __name__ == "__main__":
    main(dry="--dry" in sys.argv, only_manifest="--so-anotar" in sys.argv)

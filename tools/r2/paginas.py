"""Páginas dos ímãs (m/) no Cloudflare R2 (29 dez 2026): manda só as que mudaram e tira as que não existem mais.
Roda no workflow "R2: enviar imagens" (mode paginas), sozinho depois de cada publicação do site. Compara pela impressão
digital (o ETag do R2 é o md5 do arquivo), então uma publicação que não mexe nas páginas não gasta nada."""
import concurrent.futures as cf, hashlib, json, os, pathlib, subprocess, sys
R2, B = os.environ["R2"], "lhh-assets"
aws = lambda *a: subprocess.run(["aws", *a, "--endpoint-url", R2], check=True, capture_output=True, text=True).stdout
aqui = {str(p): hashlib.md5(p.read_bytes()).hexdigest() for p in pathlib.Path("m").rglob("*.html")}
if len(aqui) < 5000:
    sys.exit(f"Só {len(aqui)} páginas aqui: algo errado, nada foi mexido.")
la = {o["Key"]: o["ETag"].strip('"') for o in json.loads(aws("s3api", "list-objects-v2", "--bucket", B, "--prefix", "m/", "--output", "json") or "{}").get("Contents", [])}
mudou = [k for k, h in aqui.items() if la.get(k) != h]
sobrou = [k for k in la if k not in aqui]
print(f"{len(aqui)} páginas aqui, {len(la)} no R2: {len(mudou)} para mandar, {len(sobrou)} para tirar", flush=True)
if len(sobrou) > 3000:
    sys.exit("Páginas demais para tirar: confira antes.")
if len(mudou) > 400:   # muitas: o sync manda em paralelo bem mais rápido
    dst = pathlib.Path("/tmp/m-novas")
    for k in mudou:
        (dst / k).parent.mkdir(parents=True, exist_ok=True); os.link(k, dst / k)
    aws("s3", "cp", str(dst), f"s3://{B}/", "--recursive", "--only-show-errors", "--content-type", "text/html; charset=utf-8", "--cache-control", "public, max-age=600")
else:
    with cf.ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda k: aws("s3", "cp", k, f"s3://{B}/{k}", "--only-show-errors", "--content-type", "text/html; charset=utf-8", "--cache-control", "public, max-age=600"), mudou))
for k in sobrou:
    aws("s3api", "delete-object", "--bucket", B, "--key", k)
print("pronto")

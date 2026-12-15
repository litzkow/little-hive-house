#!/usr/bin/env bash
# Little Hive House: os registros do Google Cloud ficam 13 meses (a Amazon pede 12). Roda UMA vez, no Cloud Shell
# (console.cloud.google.com, botão >_), com a conta dona do projeto. Não tem segredo nenhum aqui. Pode rodar de novo.
#   1. os registros gerais (bucket _Default) passam de 30 para 400 dias
#   2. liga o registro de quem abre, grava ou apaga arquivos no Storage (fotos e etiquetas)
set -euo pipefail
PROJECT="${PROJECT:-little-hive-house}"
DAYS=400
echo "▶ 1/2 Registros por $DAYS dias"
gcloud logging buckets update _Default --location=global --retention-days="$DAYS" --project "$PROJECT" --quiet
echo "  ✅ $(gcloud logging buckets describe _Default --location=global --project "$PROJECT" --format='value(retentionDays)') dias"

echo "▶ 2/2 Registro de acesso aos arquivos"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
gcloud projects get-iam-policy "$PROJECT" --format=json > "$T/now.json"
python3 - "$T" <<'PY'
import json, sys
t = sys.argv[1]
p = json.load(open(t + "/now.json"))
before = json.dumps([p.get("bindings"), p.get("etag")], sort_keys=True)
cfg = p.setdefault("auditConfigs", [])
svc = next((c for c in cfg if c.get("service") == "storage.googleapis.com"), None)
if svc is None:
    svc = {"service": "storage.googleapis.com", "auditLogConfigs": []}
    cfg.append(svc)
have = {c.get("logType") for c in svc["auditLogConfigs"]}
add = [x for x in ("ADMIN_READ", "DATA_READ", "DATA_WRITE") if x not in have]
svc["auditLogConfigs"] += [{"logType": x} for x in add]
# as permissões de quem acessa o projeto não podem mudar aqui
assert json.dumps([p.get("bindings"), p.get("etag")], sort_keys=True) == before
json.dump(p, open(t + "/new.json", "w"))
open(t + "/add", "w").write(" ".join(add))
PY
if [ -s "$T/add" ]; then
  gcloud projects set-iam-policy "$PROJECT" "$T/new.json" --quiet > /dev/null
  echo "  ✅ ligado: $(cat "$T/add")"
else echo "  ✅ já estava ligado"; fi
echo; echo "🎉 PRONTO! Volte para o chat e avise o Claude."

"""Explicit, serial Dune requests. No credentials in commands, files, errors or URLs."""
import argparse
import csv
import hashlib
import http.client
import io
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT/"data/derived/dune"
LEDGER = ROOT/"data/provenance.md"
SQL = ROOT/"src/dune"
API = "https://api.dune.com/api/v1"
HEADER = """
## G3 확장 Dune API

SQL은 아래 요청에 연결한 파일의 전체 본문이다. 직접 SQL 실행에는 저장 쿼리 ID가 없다. 실행 ID로 상태와 CSV를 연결한다.
수집 시각은 UTC이며 해시와 크기는 응답 본문 원본 기준이다. 계정과 상태 응답은 메모리에서만 읽었다. 인증 정보는 기록하지 않는다.

| 항목 | API | UTC 수집 | 행 | SHA-256 | 상태 · 바이트 | 공개 요청 본문 또는 실행 정보 |
|---|---|---|---:|---|---|---|
"""


def digest(b):
    return hashlib.sha256(b).hexdigest()


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def document_sql():
    """Embed each submitted statement, including unsuccessful versions, without any headers."""
    text = LEDGER.read_text()
    title = "### G3 확장 Dune SQL 전문"
    if title in text:
        raise SystemExit("SQL already archived")
    section = ["", title, "", "실행 요청의 sql 필드에 넣은 원문이다. 실행 등급은 위 요청별 원장에 기록했다.",
               "실행 ID가 없는 A_small은 등급 제한으로 거절됐고 G1은 문법 오류로 실패했다. "
               "G1a와 G2는 각각 기준선의 첫날과 나머지 기간을 가리킨다.", ""]
    for path in sorted(SQL.glob("*.sql")):
        sha = digest(path.read_bytes())
        if sha not in text:
            raise ValueError("No recorded submission for "+path.name)
        section.extend(["<details>", "<summary>"+path.name+"</summary>", "",
                        "```sql", path.read_text().rstrip("\n"), "```", "", "</details>", ""])
    with LEDGER.open("a") as log:
        log.write("\n".join(section))


def request(path, label, body=None, info="—"):
    method = "GET" if body is None else "POST"
    token_path = Path.home()/".config/dune/api_key"
    if token_path.stat().st_mode & 0o077:
        raise SystemExit("Key file is not private")
    key = token_path.read_text().strip()
    if not key or any(not 32 < ord(c) < 127 for c in key):
        raise SystemExit("Check API key file format locally")
    conn = http.client.HTTPSConnection("api.dune.com", timeout=90)
    try:
        conn.request(method, "/api/v1/"+path, body=None if body is None else json.dumps(body).encode(),
                     headers={"X-Dune-API-Key": key, "Content-Type": "application/json", "Accept-Encoding":"identity"})
        response = conn.getresponse()
        data = response.read()
    except Exception as exc:
        raise SystemExit(f"{label} transport error {type(exc).__name__}, no automatic resubmission") from None
    finally:
        conn.close()
    stamp = utc()
    ok = 200 <= response.status < 300 and key.encode() not in data
    obj, rows = {}, 0
    if ok and path.endswith("/csv"):
        rows = len(list(csv.DictReader(io.StringIO(data.decode("utf-8-sig")))))
    elif ok:
        obj = json.loads(data)
        rows = len(obj.get("billingPeriods", [obj]))
        if "execution_id" in obj:
            eid = obj["execution_id"]
            if not re.fullmatch("[A-Za-z0-9_-]+",eid):
                raise SystemExit("Unrecognized execution ID")
            info += " · "+eid
        if "state" in obj and re.fullmatch("[A-Z_]+", obj["state"]):
            info += " · "+obj["state"]
        for k in ("submitted_at", "execution_started_at", "execution_ended_at", "execution_cost_credits"):
            if obj.get(k) is not None:
                info += f" · {k}={obj[k]}"
    fresh = HEADER.strip() not in LEDGER.read_text()
    with LEDGER.open("a") as log:
        if fresh:
            log.write(HEADER)
        log.write(f"| {label} | `{method} {API}/{path}` | {stamp} | {rows} | `{digest(data)}` | "
                  f"{response.status} · {len(data)} | {info} |\n")
    if not ok:
        if response.status == 400 and key.encode() not in data:
            try:
                reason = json.loads(data).get("error","")
                if isinstance(reason, dict):
                    reason = reason.get("message","")
                print(str(reason)[:310])
            except (ValueError, AttributeError):
                pass
        raise SystemExit(f"{label}: HTTP {response.status}, no result retained")
    return (data, rows) if path.endswith("/csv") else obj


def usage():
    obj = request("usage", "usage (memory)", {}, "`{}`")
    for row in obj.get("billingPeriods", obj.get("billing_periods", [])):
        print("period", *(row.get(k) for k in ("start_date","end_date")), "included", row.get("credits_included"),
              "used", row.get("credits_used"))
    if not ("billingPeriods" in obj or "billing_periods" in obj):
        print("No billing period available")
    return obj

def execute(name, resume=None, reviewed_size=None):
    if not re.fullmatch("[A-H][a-z0-9_-]*",name):
        raise ValueError("invalid query name")
    sql = (SQL/f"{name}.sql").read_bytes()
    sha = digest(sql)
    target = DIR/f"{name}.csv"
    if target.exists():
        raise SystemExit("Result already archived, refusing to resubmit")
    if not resume:
        message = f'{{"sql": [전문 {name}](../src/dune/{name}.sql), "performance": "medium"}} · SQL SHA-256 `{sha}`'
        job = request("sql/execute",name,{"sql":sql.decode(),"performance":"medium"},message)
        eid = job["execution_id"]
    else:
        eid = resume
        if not re.fullmatch("[A-Za-z0-9_-]+",eid) or not any(
                sha in line and eid in line for line in LEDGER.read_text().splitlines()):
            raise ValueError("execution does not match archived SQL")
    print(name,"execution",eid,flush=True)
    for i in range(75):
        time.sleep(min(2+2*i,15))
        status = request(f"execution/{eid}/status", f"{name} status (memory)")
        if status.get("execution_id") != eid:
            raise ValueError("execution mismatch")
        state = status["state"]
        if state in ("QUERY_STATE_PENDING","QUERY_STATE_EXECUTING","QUERY_STATE_QUEUED"):
            continue
        meta = status.get("result_metadata") or {}
        n = meta.get("total_row_count")
        size = meta.get("total_result_set_bytes")
        cost = status.get("execution_cost_credits")
        print(state, "rows",n,"bytes",size,"credits",cost,flush=True)
        if state != "QUERY_STATE_COMPLETED":
            err = status.get("error") or {}
            if isinstance(err,dict):
                print(str(err.get("message",""))[:460])
            raise SystemExit("No complete result")
        reviewed = resume and reviewed_size is not None and size == reviewed_size
        if n is None or size is None or (not reviewed and (size > 3000000 or (cost is not None and float(cost)>30))):
            raise SystemExit("Review metadata and credit usage before export")
        data, count = request(f"execution/{eid}/results/csv",f"[{name}.csv](derived/dune/{name}.csv)",
                              info=f"SQL {name} · {eid}")
        if n != count:
            raise SystemExit(f"Partial CSV {count}/{n}, not used")
        DIR.mkdir(exist_ok=True)
        with target.open("xb") as output:
            output.write(data)
        print("archived",target.name,count,len(data),digest(data))
        return
    raise SystemExit("Still pending. Check the same execution ID before proceeding.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",help="usage, document-sql or query name")
    parser.add_argument("--resume",help="previously submitted execution ID, no resubmission")
    parser.add_argument("--reviewed-size",type=int,help="exact metadata byte count of a reviewed export on resume")
    args = parser.parse_args()
    if args.action == "usage":
        usage()
    elif args.action == "document-sql":
        document_sql()
    else:
        execute(args.action,args.resume,args.reviewed_size)

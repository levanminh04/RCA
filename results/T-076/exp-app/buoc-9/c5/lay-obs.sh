# T-076 REVIEW-11 R4/R7: lấy bằng chứng sẵn có trên obs (chỉ đọc).
set -u
for t in t076-tin-hieu-001 t076-tin-hieu-002; do D=/srv/flashticket-rca/load/tai-out/$t; echo "=== $t"; sha256sum $D/summary.json; grep summary.json $D/outputs.sha256; python3 -c "
import json; m=json.load(open('$D/summary.json'))['metrics']
print(json.dumps({k:m.get(k) for k in ('http_req_failed','http_reqs','journey_started','journey_finished','journey_failed','dropped_iterations','http_req_duration{expected_response:true}')}))"; done
echo "=== canh-bao-29-11 (giờ nhận, trạng thái, uid, startsAt, endsAt)"
python3 - <<'PY'
import json
for l in open('/srv/flashticket-rca/alerts/bo-nhan/webhook.jsonl'):
    d=json.loads(l)
    if not d['nhan_webhook_utc'].startswith('2026-11-29'): continue
    b=json.loads(d['than'])
    for a in b.get('alerts',[]):
        print(d['nhan_webhook_utc'], b.get('status'), a['labels'].get('t072_uid'), a['status'], a.get('startsAt'), a.get('endsAt'))
PY

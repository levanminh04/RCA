cd /opt/flashticket-rca; cat /srv/flashticket-rca/load/tai-out/t076-tin-hieu-001/state.json; echo
ls /srv/flashticket-rca/load/tai-out/t076-tin-hieu-001/
python3 - <<'PY'
import json
s=json.load(open('/srv/flashticket-rca/load/tai-out/t076-tin-hieu-001/summary.json'))
m=s.get('metrics',{})
def g(n,k):
    v=m.get(n,{}); v=v.get('values',v); return v.get(k)
print({'journey_started':g('journey_started','count'),'journey_finished':g('journey_finished','count'),'journey_failed':g('journey_failed','count'),
       'http_reqs':g('http_reqs','count'),'http_req_failed_rate':g('http_req_failed','rate'),'dropped':g('dropped_iterations','count'),
       'p95_expected':g('http_req_duration{expected_response:true}','p(95)')})
PY

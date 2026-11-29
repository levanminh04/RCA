python3 - <<'PY'
import json, urllib.request, urllib.parse
q='max by (service_name, pool_name, state) (db_client_connections_usage{service_name=~"event-service|booking-service"})'
for a,b in [('2026-11-29T02:44:40Z','2026-11-29T02:45:30Z'),('2026-11-29T02:45:50Z','2026-11-29T02:46:30Z'),('2026-11-29T02:47:00Z','2026-11-29T02:47:40Z')]:
    u='http://127.0.0.1:9090/api/v1/query_range?'+urllib.parse.urlencode({'query':q,'start':a,'end':b,'step':'15s'})
    r=json.load(urllib.request.urlopen(u,timeout=20))['data']['result']
    print('==',a,b)
    for s in r:
        m=s['metric']; print('  ',m.get('service_name'),m.get('pool_name'),m.get('state'),'max=',max(float(v) for _,v in s['values']))
PY

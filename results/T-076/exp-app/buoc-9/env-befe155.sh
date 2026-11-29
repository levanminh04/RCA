set -e; A=/opt/flashticket/build/t076-env; D=/opt/flashticket/build/t076-env-befe155; test ! -e $D
install -d -m 700 $D; cp -p $A/* $D/
python3 - <<'PY'
import re
D='/opt/flashticket/build/t076-env-befe155'
def doc(f):
    kv={}
    for l in open(f):
        l=l.strip()
        if l and not l.startswith('#') and '=' in l:
            k,v=l.split('=',1); kv[k.strip()]=v.strip()
    return kv
for s,P in [('ticket-service','TICKET'),('booking-service','BOOKING')]:
    f=f'{D}/{s}.env'; kv=doc(f)
    m=re.match(r'jdbc:postgresql://([^:/?]+)(?::(\d+))?/([^?]+)', kv[f'{P}_DB_URL'])
    assert m.group(1)=='127.0.0.1' and m.group(2)=='5432', s
    assert not any(k.startswith('PG_') for k in kv), s
    them={'PG_RW_HOST':'127.0.0.1','PG_RO_HOST':'127.0.0.1','PG_DB':m.group(3),
          'PG_USER':kv.get(f'{P}_DB_USERNAME') or f'{P.lower()}_admin','PG_PASSWORD':kv[f'{P}_DB_PASSWORD'],
          'PG_WRITE_POOL_SIZE':'5','PG_READ_POOL_SIZE':'2'}
    with open(f,'a') as o:
        o.write('\n# T-076 (29/11, cách A mở rộng khi rebase lên main befe155): biến DB dựng từ khóa cũ trong file này\n')
        for k,v in them.items(): o.write(f'{k}={v}\n')
    kv2=doc(f)
    print(s,'PG_DB=',kv2['PG_DB'],'PG_USER=',kv2['PG_USER'],'pool',kv2['PG_WRITE_POOL_SIZE'],kv2['PG_READ_POOL_SIZE'],'mat_khau_trung_khoa_cu=',kv2['PG_PASSWORD']==kv2[f'{P}_DB_PASSWORD'])
PY
stat -c '%a %U' $D; cd $A && for f in *; do cmp -s $f $D/$f && echo "giong $f" || echo "khac $f"; done

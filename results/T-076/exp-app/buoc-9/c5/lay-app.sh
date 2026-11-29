# T-076 REVIEW-11 R2/R5/R3: lấy bằng chứng sẵn có trên exp-app (chỉ đọc). In ra stdout theo khối, không in giá trị env.
set -u; BD=/opt/flashticket/build; M=$(ls $BD/401a177f-t076b-*-logs/build-manifest.json)
echo "=== build-manifest.json ($M)"; cat $M
echo "=== sha256"; sha256sum $M $BD/t076b-trien-khai-1.tsv $BD/t076b-hieu-luc/*.yml $BD/t076b-hieu-luc/so-sanh.json $BD/t076-backup/event_db-truoc-migration-t076.dump $BD/t076-backup/migrations/*.sql
echo "=== t076b-trien-khai-1.tsv"; cat $BD/t076b-trien-khai-1.tsv
echo "=== so-sanh-an-toan"; python3 - <<'PY'
import json
d=json.load(open('/opt/flashticket/build/t076b-hieu-luc/so-sanh.json'))
out={'service_version':d['service_version'],'image_tag':d['image_tag'],'service':{}}
for s,m in d['service'].items():
    out['service'][s]={'kiem':m['kiem'],'sha256_cau_hinh':m['sha256_cau_hinh'],
                       'khac_voi_ban_dang_chay':[{'duong':k['duong'],'loai':k['loai']} for k in m.get('khac_voi_ban_dang_chay',[])]}
print(json.dumps(out,ensure_ascii=False,indent=1))
PY
echo "=== container"; for s in discovery-server api-gateway user-service event-service ticket-service booking-service payment-service; do docker inspect flash-ticket-$s-$s-1 --format "$s {{.Config.Image}} {{.Image}} {{.State.Status}} restarts={{.RestartCount}} started={{.State.StartedAt}}"; done
P=flash-ticket-infra-postgres-1
echo "=== db-sau-migration"; docker exec $P psql -U postgres -d event_db -Atc "select column_name,data_type,is_nullable,column_default from information_schema.columns where table_schema='event_schema' and table_name='tbl_events' and column_name='short_description'" -c "select indexname, indexdef from pg_indexes where indexname='seats_event_idx'"
docker exec $P psql -U postgres -d ticket_db -Atc "select i.indexrelid::regclass, i.indisvalid, i.indisready from pg_index i where i.indexrelid='ticket_schema.deliveries_pending_order_idx'::regclass"
echo "=== doc-payment-admin (chi doc)"; docker exec $P psql -U postgres -d payment_db -Atc "begin read only; set role payment_admin; select 'tbl_refunds', count(*) from payment_schema.tbl_refunds; rollback"
echo "=== quyen-hien-tai"; docker exec $P psql -U postgres -d event_db -Atc "select 'event_admin', has_schema_privilege('event_admin','event_schema','USAGE'), count(*) filter (where has_table_privilege('event_admin', c.oid, 'SELECT')), count(*) from pg_class c join pg_namespace n on n.oid=c.relnamespace where n.nspname='event_schema' and c.relkind in ('r','p','v')"
docker exec $P psql -U postgres -d payment_db -Atc "select 'payment_admin', has_schema_privilege('payment_admin','payment_schema','USAGE'), count(*) filter (where has_table_privilege('payment_admin', c.oid, 'SELECT')), count(*) from pg_class c join pg_namespace n on n.oid=c.relnamespace where n.nspname='payment_schema' and c.relkind in ('r','p','v')"

P=flash-ticket-infra-postgres-1
date -u +%FT%TZ
docker exec $P psql -X -v ON_ERROR_STOP=1 -U postgres -d event_db -c "GRANT USAGE ON SCHEMA event_schema TO event_admin" -c "GRANT SELECT ON ALL TABLES IN SCHEMA event_schema TO event_admin"; echo "rc=$?"
docker exec $P psql -X -v ON_ERROR_STOP=1 -U postgres -d payment_db -c "GRANT USAGE ON SCHEMA payment_schema TO payment_admin" -c "GRANT SELECT ON ALL TABLES IN SCHEMA payment_schema TO payment_admin"; echo "rc=$?"
docker exec $P psql -U postgres -d event_db -Atc "begin read only; set role event_admin; select count(*) from event_schema.tbl_events; rollback"
docker exec $P psql -U postgres -d payment_db -Atc "begin read only; set role payment_admin; select count(*) from payment_schema.tbl_payments; rollback"
docker exec $P psql -U postgres -d event_db -Atc "select count(*) from information_schema.role_table_grants where grantee='event_admin' and privilege_type='SELECT'"
docker exec $P psql -U postgres -d payment_db -Atc "select count(*) from information_schema.role_table_grants where grantee='payment_admin' and privilege_type='SELECT'"
for u in /api/v1/events /api/v1/events/3e7c1df9-ada4-4081-94a1-548b80a5da86; do curl -s -o /dev/null -w "8086$u %{http_code}\n" "http://127.0.0.1:8086$u"; curl -s -o /dev/null -w "gw$u %{http_code}\n" "http://10.0.0.158:8081$u"; done
curl -s "http://127.0.0.1:8086/api/v1/events/3e7c1df9-ada4-4081-94a1-548b80a5da86" | python3 -c "import json,sys; d=json.load(sys.stdin); print({k:d.get(k) for k in ('title','status','shortDescription')})"

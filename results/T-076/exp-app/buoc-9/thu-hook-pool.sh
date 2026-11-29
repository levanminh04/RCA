# Thử pool.hold của Event (5 kết nối) và Booking (2) trong 60 s, không có tải. Không ghi /tmp.
set -u; F=/srv/flashticket-rca/faults; P=flash-ticket-infra-postgres-1
dem() { docker exec $P psql -U postgres -Atc "select usename||'='||count(*) from pg_stat_activity where usename in ('event_admin','booking_admin') group by usename order by 1" | tr '\n' ' '; echo; }
viet() { # $1 service $2 value
  local id; id=$(cat /proc/sys/kernel/random/uuid); local het; het=$(date -u -d '+60 seconds' +%FT%T.000000+00:00)
  printf '{"leaseId": "%s", "action": "pool.hold", "value": %s, "subject": "", "expiresAt": "%s"}\n' "$id" "$2" "$het" | sudo -n tee $F/$1/control/control.tmp > /dev/null
  sudo -n chown 10001:10001 $F/$1/control/control.tmp; sudo -n chmod 0640 $F/$1/control/control.tmp; sudo -n mv -f $F/$1/control/control.tmp $F/$1/control/control.json
  echo "$1 lease=$id het=$het"; }
echo "truoc $(date -u +%T): $(dem)"
for s in event-service booking-service; do sudo -n wc -l < $F/$s/audit/executions.jsonl; done
viet event-service 5; viet booking-service 2
for t in 5 20 40; do sleep $(( t==5 ? 5 : (t==20 ? 15 : 20) )); echo "+${t}s $(date -u +%T): $(dem)"; done
for s in event-service booking-service; do echo "== audit $s"; sudo -n tail -3 $F/$s/audit/executions.jsonl | cut -c1-300; done
sleep 30; echo "sau het han $(date -u +%T): $(dem)"

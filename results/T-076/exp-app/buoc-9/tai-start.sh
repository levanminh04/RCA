cd /opt/flashticket-rca; git log --oneline -1; date -u +%FT%TZ
python3 -B load/controller/tai_linux.py start --tag t076-tin-hieu-001 --seconds 600 | cut -c1-600

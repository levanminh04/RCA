# Đưa checkout lab lên eca2064 (phiên shell mới, umask mặc định). Không khởi động lại gì.
set -eu; L=/opt/flashticket-rca; G=ba1e4cbe2f51a2222790b0eb866cd998f1aec6f8; S=eca2064
echo "$(hostname) umask=$(umask) $(date -u +%T)"
[ "$(git -C $L rev-parse HEAD)" = $G ]; [ -z "$(git -C $L status --porcelain)" ]
pgrep -af "tai_linux|chuoi_tai|orchestrator" | grep -v pgrep || echo "khong tien trinh lab"
git -C $L fetch -q origin; git -C $L merge-base --is-ancestor $G $S; git -C $L checkout -q --detach $S
git -C $L log --oneline -1; echo "ban: $(git -C $L status --porcelain | wc -l)"
for f in $(git -C $L diff --name-only $G $S); do [ -e $L/$f ] && stat -c '%a %n' $L/$f; done

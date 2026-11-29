# Kiểm lại sau rebase lên main `88c6893` (29/11/2026)

Nhánh local `rca/quan-sat-log-dung-lai` @`1e01cc2` trên `88c6893`. Bản trước rebase: `1ee1c7c` (= đầu PR #17 trên GitHub lúc kiểm; giữ ở nhánh local `rca/quan-sat-log-85b5033`). Minh giao "Làm phần B" ngày 29/11 (B1: rebase lên main mới nhất, kiểm lại). Chưa push.

Main tiến từ `85b5033` lên `88c6893` (PR #61): Event định tuyến PostgreSQL theo trạng thái read-only của transaction (`PG_RW_HOST`/`PG_RO_HOST`, `sslmode=require`, reader `targetServerType=secondary`), bỏ `EventReadService`, `EventReplicaHealth`, `EventRoutingDataSource` và khóa `EVENT_DB_*`/`EVENT_READ_REPLICA_*`; `deploy-k8s-service.sh` từ chối Secret còn khóa cũ (`RETIRED_EVENT_DB_KEYS`); `test-k8s-deploy.py` đổi fixture Event.

- `git rebase origin/main`: không xung đột.
- `git range-diff 85b5033..1ee1c7c 88c6893..1e01cc2`: 11/11 commit trùng (`=`). `git diff --check 88c6893 1e01cc2` sạch.

## Kết quả

| Kiểm | Kết quả | File |
|---|---|---|
| Event `verify` + B16 + `-P rca-test verify` (`chay-verify-event.sh`) | 183 test, 0 lỗi; B16 PASS (2 bản ghi); `rca-test` 191 test, 0 lỗi | `verify/tien-do.tsv`, `verify/log/` |
| Bộ kiểm K8s (`py -3`) | 4/4 đạt (`test-k8s-deploy.py` 755 s, `discovery`, `https-config`, `rollout-hooks`) | `k8s/` |

Cột `ma_thoat` của dòng `dich_vu_phu_san_sang` là số vòng chờ Postgres/RabbitMQ thử sẵn sàng (2), không phải mã lỗi.

Không chạy lại: Booking, Payment, Ticket, User, Gateway, Discovery (main không đổi các service này; các commit PR trùng nguyên), image/agent.

**Chưa kiểm:** CI trên GitHub cho đầu mới (chưa push).

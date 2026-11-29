# Bản ghim demo trên exp-app (T-076 bước 9, C5) — 29/11/2026

Chỉ phục vụ demo (C5). **Không** chọn bản này cho W7. Kết quả E2/E4, Q4, T-069, T-073 giữ theo pin gốc của chúng.

## Mã nguồn

| Thành phần | Bản ghim | Ghi chú |
|---|---|---|
| FlashTicket | `401a177f9a28953d21c295299066d41e7b629c64` (đầu PR #17, trên main `befe155`) | Chưa merge. Lệch SPEC bản 6 bước 9 ("build từ commit merge"): Minh quyết dựng từ đầu nhánh PR (LOG 29/11). Khi merge thì dựng lại nếu commit merge khác |
| Lab trên exp-app | `eca2064` (`/opt/flashticket-rca`) | File phủ cách A (4 service), `build.sh`, README chủ sở hữu thư mục |
| Lab trên obs, máy tải | ghi ở mục "Kiểm sau triển khai" | |

## Image (build trên exp-app, arm64, `build.sh … t076b build`)

Manifest: `/opt/flashticket/build/401a177f-t076b-20261129T023434Z-logs/build-manifest.json` (sha256 ở `SHA256SUMS` của thư mục này khi kéo về; trên máy `19db742c…`).

| Service | Image | Image ID | Profile Maven | Lớp `RcaFaults` |
|---|---|---|---|---|
| discovery-server | `ft-local/discovery-server:arm64-t076b-401a177f` | `sha256:5ea6f5638754…` | — | 0 |
| api-gateway | `ft-local/api-gateway:arm64-t076b-401a177f` | `sha256:b47ca2fad9ca…` | — | 0 |
| user-service | `ft-local/user-service:arm64-t076b-401a177f` | `sha256:807fb4ddf0be…` | — | 0 |
| event-service | `ft-local/event-service:arm64-t076b-401a177f` | `sha256:3c343b86ec0a…` | `rca-test` | 4 |
| ticket-service | `ft-local/ticket-service:arm64-t076b-401a177f` | `sha256:2ef970c7b22e…` | — | 0 |
| booking-service | `ft-local/booking-service:arm64-t076b-401a177f` | `sha256:7a786fa7fef8…` | `rca-test` | 4 |
| payment-service | `ft-local/payment-service:arm64-t076b-401a177f` | `sha256:a47013c51d96…` | — | 0 |

ID đủ 64 ký tự trong manifest.

## Cấu hình hiệu lực

- Thư mục: `/opt/flashticket/build/t076b-hieu-luc/` (`hieu_luc.py`, `--no-env-resolution`; `so-sanh.json` sha256 `81511297…`). Kiểm bắt buộc 7/7 đạt (nhãn log, agent bật trong image, không `-javaagent` ngoài, không mount `/otel`, `SERVICE_VERSION`, image).
- File env: `/opt/flashticket/build/t076-env-befe155/` (ubuntu 700) = `/opt/flashticket/env/` + khối `PG_*` cho Event, Payment, Ticket, Booking (dựng từ khóa cũ cùng file, pool 5/2). Không ghi giá trị ở đây.
- **Lệch production (cách A, Minh duyệt 29/11):** Event, Payment, Ticket, Booking phủ `SPRING_APPLICATION_JSON` cho `jdbc-url` hai pool: không SSL, `targetServerType=any`, cả hai pool vào một Postgres; pool đọc dùng host `localhost` để `pool_name` khác pool ghi. Event đi qua `rca-toxiproxy` (`127.0.0.1:15433`); ba service kia `127.0.0.1:5432`. Payment không có service `ngrok` (main bỏ; lab vốn tắt).

## DB (thay đổi so với trước 29/11)

| Thay đổi | Lúc | Hoàn tác |
|---|---|---|
| Migration `2026-11-27-event-short-description`, `2026-11-21-event-seats-event-id-index` (event_db), `2026-11-21-ticket-delivery-pending-index` (ticket_db) | 00:56Z | `pg_restore --clean --if-exists --single-transaction` từ `/opt/flashticket/build/t076-backup/event_db-truoc-migration-t076.dump`; `DROP INDEX CONCURRENTLY ticket_schema.deliveries_pending_order_idx` |
| `GRANT USAGE ON SCHEMA` + `GRANT SELECT ON ALL TABLES IN SCHEMA` cho `event_admin` (event_schema), `payment_admin` (payment_schema) | 01:19Z | `REVOKE` hai lệnh |

Bản cũ (`t067`, `t076`) chạy được với DB sau thay đổi (đã thấy Event `t067` đọc 200 sau migration).

## Thành phần giữ nguyên

| Thành phần | Image |
|---|---|
| Keycloak | `ft-local/keycloak:arm64-776d9c9e` (`sha256:16cff9e9fe2b…`) |
| PostgreSQL | `postgres@sha256:f9a7b9ebf6f5…` (16.15) |
| RabbitMQ | `rabbitmq@sha256:54cb013d76cd…` (4.3.6-management) |
| Redis | `redis@sha256:d9436322172a…` (7.4.11-alpine) |
| MongoDB (user-db) | `mongo@sha256:8bb4442761a6…` (7.0) |
| Toxiproxy | `ghcr.io/shopify/toxiproxy@sha256:9378ed52a28b…` (2.12.0) |
| Collector agent lab | `otel/opentelemetry-collector-contrib@sha256:e40d61f10c9a…` (chạy từ `/opt/flashticket-rca/observability/collector/agent-compose.yaml`) |

## Đích hoàn tác (chạy trên exp-app, thư mục `/opt/flashticket-rca/test-environment/scripts`, `APP_PRIVATE_IP=10.0.0.158`)

1. Về bản `t076` (`1e01cc28`, nền main `88c6893`): `bash deploy.sh trien-khai /opt/flashticket/build/t076-hieu-luc arm64-t076-1e01cc28 <file tiến độ>` (cấu hình đó dùng env `t076-env`).
2. Về bản trước 29/11 (`t067`, `36a3725d`): `bash deploy.sh hoan-tac /opt/flashticket/compose arm64-t067-36a3725d <file tiến độ>`; DB không cần lui (tương thích), muốn lui thì theo bảng DB.

Mỗi lần mất khoảng 6 phút, các service khởi động lại lần lượt.

## Kiểm sau triển khai

Triển khai 02:38:59–02:44:33Z (`/opt/flashticket/build/t076b-trien-khai-1.tsv`): 7/7 health, Eureka UP, restarts 0. File ở `results/T-076/exp-app/buoc-9/`.

| Kiểm | Kết quả | File |
|---|---|---|
| Đọc công khai qua gateway | Danh sách, chi tiết, availability sự kiện tải: 200 | (LOG 02:44Z) |
| Hook `pool.hold` (Event 5, Booking 2, 60 s, không tải) | Pool ghi Event `used` 5 / `idle` 0, Booking `used` 2; pool đọc không đổi; hết hạn trả lại; audit có số pool | `thu-hook-pool-2*` |
| Tải `t076-tin-hieu-002` (600 s ×1, 02:47:43–02:57:45Z) | Thoát 0, không OOM, 13 file khớp hash; 721/721 hành trình, 3.325 request, 0 lỗi, p95 534,3 ms | `tai-start-2.*`, `tai-get-receive-2.*` |
| `GET /api/v1/me` ×3 | 200 | `get-me-2.out` |
| Đơn và DB | `93e706ec…` COMPLETED, 1 vé, 1 issuance; cửa sổ COMPLETED 144 / CANCELLED 36 / PENDING_PAYMENT 36 | `don-db-2.*` |
| Bộ kiểm tín hiệu (`run_remote.sh`, `tieu-chi.json#/buoc_7`) | 38/38 mục đạt; log nối span gateway 98,1%, booking/payment/ticket 100%, thiếu `traceId/spanId` 0 | `kiem-tin-hieu-2.json` |
| Metric pool | Event, Booking, Ticket có chuỗi riêng cho pool đọc (`localhost:…`); Payment chưa có (pool đọc chỉ dùng cho màn hình hoàn tiền Admin) | (LOG) |
| Hồi quy V082 hai ca dev | Trùng byte (`573df32d…`, `563f449d…`); không phụ thuộc bản app | `v082-hoi-quy.*`, `v082-so-chuan.*` |

Cảnh báo (bộ nhận `bo-nhan-nhe`, `canh-bao-nhan-2.out`): `t072-live` bật/tắt trong lúc triển khai; 4 luật p95 bật 1–4 phút sau khi tải bắt đầu và tự hết sau 4–5 phút (như Q4); p95 Payment bật lại 02:58:40–02:59:20Z, ngay sau khi tải dừng. **Hệ quả cho demo:** sau khi khởi động lại service cần chạy tải nền đủ lâu để mọi luật về bình thường trước khi tiêm (điều kiện C6).

## Còn mở

- Lab trên obs, máy tải đang ở `ba1e4cb`; exp-app ở `eca2064`. Khác nhau chỉ ở `test-environment/` (chỉ exp-app dùng). Chưa đưa obs, máy tải lên `eca2064` (chờ duyệt).
- Sửa hook (`401a177`) và hai lần rebase chưa qua phản biện Codex.
- Mục Hoàn tác trong mô tả PR #17 chưa soát lại cho Booking, Ticket theo CD của main `befe155`.

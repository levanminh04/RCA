# Bản ghim demo trên exp-app (T-076 bước 9, C5) — 29/11/2026

Chỉ phục vụ demo (C5). **Không** chọn bản này cho W7. Kết quả E2/E4, Q4, T-069, T-073 giữ theo pin gốc của chúng.

Sửa theo Codex `REVIEW-11` (R2–R7) ngày 29/11: thêm bằng chứng gốc ở `buoc-9/c5/` (lấy chỉ đọc từ exp-app, obs), đính chính câu Eureka, tỷ lệ lỗi HTTP, quyền đọc Payment, mốc cảnh báo, và tách hai đường lui DB. Sửa theo `REVIEW-12` (R2, R4): kiểm kê hai đích lui và digest hạ tầng (`buoc-9/c5/dich-lui.*`), thu hẹp mô tả phục hồi DB. Sửa theo `REVIEW-13` (R2): index tạo sau dump trên bảng được phục hồi mất theo bảng.

## Mã nguồn

| Thành phần | Bản ghim | Ghi chú |
|---|---|---|
| FlashTicket | `401a177f9a28953d21c295299066d41e7b629c64` (đầu PR #17, trên main `befe155`) | Chưa merge. Lệch SPEC bản 6 bước 9 ("build từ commit merge"): Minh quyết dựng từ đầu nhánh PR (LOG, DECISIONS 29/11). Khi merge thì dựng lại nếu commit merge khác |
| Lab trên exp-app | `eca2064` (`/opt/flashticket-rca`) | Từ 02:3xZ: file phủ cách A (4 service), `build.sh`, README chủ sở hữu thư mục. Build, cấu hình hiệu lực, triển khai `t076b` dùng bản này |
| Lab trên obs, máy tải | lượt `t076-tin-hieu-002` chạy với `ba1e4cb` (`buoc-9/tai-start-2.out#/result/labCommit`); từ 04:56Z ba máy cùng `eca2064` | Hai bản chỉ khác 6 file dưới `test-environment/` (chỉ exp-app dùng); `git diff ba1e4cb eca2064 -- rca tests/signals faults load` rỗng |

## Image (build trên exp-app, arm64, `build.sh … t076b build`)

Manifest: `buoc-9/c5/build-manifest.json` (chép từ `/opt/flashticket/build/401a177f-t076b-20261129T023434Z-logs/build-manifest.json`; sha256 `19db742c…` trên máy = bản kéo về, `buoc-9/c5/sha256-tren-may.txt`). Mọi bản ghi `maven_rc` 0, `docker_rc` 0.

| Service | Image | Image ID | Profile Maven | Lớp `RcaFaults` |
|---|---|---|---|---|
| discovery-server | `ft-local/discovery-server:arm64-t076b-401a177f` | `sha256:5ea6f5638754…` | — | 0 |
| api-gateway | `ft-local/api-gateway:arm64-t076b-401a177f` | `sha256:b47ca2fad9ca…` | — | 0 |
| user-service | `ft-local/user-service:arm64-t076b-401a177f` | `sha256:807fb4ddf0be…` | — | 0 |
| event-service | `ft-local/event-service:arm64-t076b-401a177f` | `sha256:3c343b86ec0a…` | `rca-test` | 4 |
| ticket-service | `ft-local/ticket-service:arm64-t076b-401a177f` | `sha256:2ef970c7b22e…` | — | 0 |
| booking-service | `ft-local/booking-service:arm64-t076b-401a177f` | `sha256:7a786fa7fef8…` | `rca-test` | 4 |
| payment-service | `ft-local/payment-service:arm64-t076b-401a177f` | `sha256:a47013c51d96…` | — | 0 |

ID đủ 64 ký tự trong manifest. **Ghép build → triển khai → container** (`buoc-9/c5/ghep-image.json`, đọc 29/11 sau REVIEW-11): với cả 7 service, `image_id` của manifest = `id` ở dòng END của `buoc-9/c5/t076b-trien-khai-1.tsv` = `.Image` của container đang chạy (`buoc-9/c5/container.txt`, restarts 0, khởi động 02:39–02:44Z).

## Cấu hình hiệu lực

- Thư mục: `/opt/flashticket/build/t076b-hieu-luc/` (`hieu_luc.py`, `--no-env-resolution`). Phần an toàn của `so-sanh.json` (kết quả kiểm, `sha256_cau_hinh` từng service, đường các khác biệt; không có hash giá trị env): `buoc-9/c5/so-sanh-an-toan.json`; sha256 file gốc và 7 YAML ở `buoc-9/c5/sha256-tren-may.txt`. Kiểm bắt buộc 7/7 đạt (nhãn log, agent bật trong image, không `-javaagent` ngoài, không mount `/otel`, `SERVICE_VERSION`, image).
- File env: `/opt/flashticket/build/t076-env-befe155/` (ubuntu 700) = `/opt/flashticket/env/` + khối `PG_*` cho Event, Payment, Ticket, Booking (dựng từ khóa cũ cùng file, pool 5/2). Không ghi giá trị ở đây.
- **Lệch production (cách A, Minh duyệt 29/11; WHY-112):** Event, Payment, Ticket, Booking phủ `SPRING_APPLICATION_JSON` cho `jdbc-url` hai pool: không SSL, `targetServerType=any`, cả hai pool vào một Postgres; pool đọc dùng host `localhost` để `pool_name` khác pool ghi. Event đi qua `rca-toxiproxy` (`127.0.0.1:15433`); ba service kia `127.0.0.1:5432`. Payment không có service `ngrok` (main bỏ; lab vốn tắt).

## DB (thay đổi so với trước 29/11)

| Thay đổi | Lúc | Bằng chứng |
|---|---|---|
| Migration `2026-11-27-event-short-description`, `2026-11-21-event-seats-event-id-index` (event_db), `2026-11-21-ticket-delivery-pending-index` (ticket_db) | 00:56Z | sha256 ba file SQL và bản dump trước migration: `buoc-9/c5/sha256-tren-may.txt`; trạng thái đọc lại 29/11 sau REVIEW-11 (`buoc-9/c5/lay-app.out`, khối `db-sau-migration`): cột `short_description text NOT NULL DEFAULT ''`, `seats_event_idx` btree (event_id), `deliveries_pending_order_idx` hợp lệ và sẵn sàng |
| `GRANT USAGE ON SCHEMA` + `GRANT SELECT ON ALL TABLES IN SCHEMA` cho `event_admin` (event_schema), `payment_admin` (payment_schema) | 01:19Z | `buoc-9/cap-quyen-doc.*`; đọc lại (`lay-app.out`, khối `quyen-hien-tai`): `event_admin` có USAGE, SELECT 12/12 bảng; `payment_admin` có USAGE, SELECT 13/13 bảng |

Trạng thái quyền **trước** GRANT chỉ biết một phần: pool đọc nhận `permission denied for schema` (LOG 01:17Z), tức chưa có USAGE trên schema; quyền SELECT trực tiếp từng bảng trước đó không được ghi lại.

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

Digest đủ 64 ký tự, đọc lại 29/11 sau REVIEW-12: `buoc-9/c5/dich-lui.out` (khối `ha tang`: image ID, `RepoDigests`, restarts của từng container).

## Đích hoàn tác

**(a) Lui image, giữ DB (đường thông thường).** Chạy trên exp-app, thư mục `/opt/flashticket-rca/test-environment/scripts`, `APP_PRIVATE_IP=10.0.0.158`. Migration chỉ thêm cột có mặc định và hai index; quyền chỉ thêm. DB, đơn, vé phát sinh từ các lượt tải giữ nguyên.

1. Về bản `t076` (`1e01cc28`, nền main `88c6893`): `bash deploy.sh trien-khai /opt/flashticket/build/t076-hieu-luc arm64-t076-1e01cc28 <file tiến độ>` (cấu hình đó dùng env `t076-env`).
2. Về bản trước 29/11 (`t067`, `36a3725d`): `bash deploy.sh hoan-tac /opt/flashticket/compose arm64-t067-36a3725d <file tiến độ>`.

Mỗi lần mất khoảng 6 phút, các service khởi động lại lần lượt. `deploy.sh` kiểm tag của từng service ngay trước khi thay container đó, nên một tag thiếu ở giữa sẽ để các service trước đã đổi.

**Điều kiện bắt đầu lui đã kiểm** (chỉ đọc, 29/11 sau REVIEW-12; `buoc-9/c5/dich-lui.{sh,out}`, `dich-lui-doi-chieu.json`): đủ 7 tag `arm64-t076-1e01cc28` và 7 tag `arm64-t067-36a3725d`; ID cả 14 image trùng manifest build gốc (`c5/manifest-t076.json` chép từ `/opt/flashticket/build/1e01cc28-t076-*-logs/`, và `results/T-067/build/build-manifest-dem-lai.json`); 14 file cấu hình (`/opt/flashticket/build/t076-hieu-luc/`, `/opt/flashticket/compose/`) đọc được, trỏ đúng tag và đúng thư mục env (`t076-env`, `env`, quyền 700, 11 file mỗi thư mục; không đọc nội dung). Đây là điều kiện để **bắt đầu** lui, không chứng minh hành vi sau lui.

Căn cứ tương thích DB hiện có chỉ là: Event `t067` trả 200 cho danh sách và chi tiết sự kiện tải ngay sau migration (00:56Z, trước hai lượt tải). Chưa chạy lại cả 7 service của `t067` hay `t076` trên DB hiện tại.

**(b) Phục hồi DB về thời điểm trước (không phải lui thông thường; Minh quyết riêng).** `pg_restore --clean --if-exists --single-transaction` bản dump `event_db` lúc 00:56Z xóa rồi dựng lại **các đối tượng có trong bản dump** (đối tượng độc lập không có trong dump có thể còn; index hoặc ràng buộc gắn vào một bảng được xóa và dựng lại sẽ mất theo bảng, ví dụ `seats_event_idx` tạo lúc 00:56Z trên `tbl_event_seats`); nếu có phụ thuộc cản việc xóa thì cả giao dịch phục hồi có thể thất bại. Dữ liệu Event phát sinh sau dump trên các bảng được phục hồi (nếu có) mất, trong khi `booking_db`, `ticket_db`, `payment_db` vẫn giữ đơn, vé, thanh toán của hai lượt tải → dữ liệu giữa các DB có thể lệch. Trước khi chọn (b) cần đối chiếu mục lục bản dump (`pg_restore -l`), dữ liệu và quyền liên quan ([tài liệu `pg_restore` PostgreSQL 16](https://www.postgresql.org/docs/16/app-pgrestore.html)). `REVOKE` hai lệnh GRANT gỡ cả quyền SELECT trực tiếp có thể đã có trước 01:19Z (không được ghi lại). `DROP INDEX CONCURRENTLY ticket_schema.deliveries_pending_order_idx` chỉ gỡ index. Trước khi dùng (b) phải ghi: bảng nào khôi phục, dữ liệu nào mất, quyền nào trả về, và kiểm nhất quán với ba DB còn lại.

## Kiểm sau triển khai

Triển khai 02:38:59–02:44:33Z (`buoc-9/c5/t076b-trien-khai-1.tsv`): 7/7 health; Eureka UP 6/6 service đăng ký (Discovery: `eureka=bo-qua` theo thiết kế `deploy.sh`); restarts 0. File ở `results/T-076/exp-app/buoc-9/`.

| Kiểm | Kết quả | File |
|---|---|---|
| Đọc công khai qua gateway | Danh sách, chi tiết, availability sự kiện tải: 200 | (LOG 02:44Z) |
| Hook `pool.hold` (Event 5, Booking 2, 60 s, không tải) | Pool ghi Event `used` 0→5→0 / `idle` 0 khi giữ, Booking `used` 0→2→0; pool đọc không đổi; audit có số pool | `thu-hook-pool-2*` |
| Tải `t076-tin-hieu-002` (600 s ×1, 02:47:43–02:57:45Z) | Thoát 0, không OOM; bộ k6 nhận về 13 file khớp hash; 721/721 hành trình hoàn tất; 3.325 request, `http_req_failed` `value` 0 (`passes` 0 = 0 request lỗi); p95 request `expected_response:true` 534,3 ms | `tai-start-2.*`, `tai-get-receive-2.*`; `c5/lay-obs.out` (trích `summary.json#/metrics/http_req_failed`; sha256 summary trùng `outputs.sha256` của lượt) |
| Tải `t076-tin-hieu-001` (bản `t076`, 01:20:56–01:30:57Z) | 721/721; 3.332 request, `http_req_failed` `value` 0; p95 540,9 ms | `tai-*.out`, `k6-tom-tat.out`; `c5/lay-obs.out` |
| `GET /api/v1/me` ×3 | 200 | `get-me-2.out` |
| Đơn và DB | `93e706ec…` COMPLETED, 1 vé, 1 issuance; cửa sổ COMPLETED 144 / CANCELLED 36 / PENDING_PAYMENT 36 | `don-db-2.*` |
| Bộ kiểm tín hiệu (`run_remote.sh`, `tieu-chi.json#/buoc_7`) | 38/38 mục đạt; log nối span gateway 98,1%, booking/payment/ticket 100%, thiếu `traceId/spanId` 0 | `kiem-tin-hieu-2.json` |
| Quyền đọc DB | Event: đọc bằng `event_admin` đạt (`cap-quyen-doc.out`), đọc công khai qua pool đọc 200. Payment: lệnh đọc đầu dùng sai bảng (`tbl_payments` không tồn tại, `cap-quyen-doc.out`); đọc lại `payment_schema.tbl_refunds` bằng `payment_admin` đạt (0 dòng, `c5/lay-app.out`). Đường đọc của **ứng dụng** Payment (màn hình hoàn tiền Admin qua pool đọc) chưa kiểm | |
| Metric pool | Event, Booking, Ticket có chuỗi riêng cho pool đọc (`localhost:…`); Payment chưa có chuỗi pool đọc (lượt tải không gọi đường đọc của Payment) | (LOG) |
| Hồi quy V082 hai ca dev | Trùng byte (`573df32d…`, `563f449d…`); không phụ thuộc bản app | `v082-hoi-quy.*`, `v082-so-chuan.*` |

Cảnh báo (bộ nhận `bo-nhan-nhe`; `startsAt`, `endsAt` của Grafana trong `c5/lay-obs.out`): `t072-live` bật/tắt trong lúc triển khai; 4 luật p95 có `startsAt` 02:49:00–02:51:10Z và `endsAt` 02:52:50–02:55:40Z (tải bắt đầu 02:47:43Z); p95 Payment bật lại `startsAt` 02:58:40Z, `endsAt` 02:59:10Z (bộ nhận nhận resolved 02:59:28Z), ngay sau khi tải dừng. **Hệ quả cho demo:** sau khi khởi động lại service cần chạy tải nền đủ lâu để mọi luật về bình thường trước khi tiêm (điều kiện C6); hai lượt này không xác định được tải nền bao lâu thì luôn sạch.

## Còn mở

- Đường lui (a): điều kiện bắt đầu đã kiểm (tag, ID, cấu hình); hành vi sau lui chưa diễn tập trên DB hiện tại. (b) chỉ dùng khi Minh quyết riêng.
- Đường đọc của ứng dụng Payment chưa kiểm (chỉ kiểm quyền SQL).
- Sửa hook (`401a177`) và hai lần rebase: Codex `REVIEW-11` đã kiểm; `REVIEW-12` kiểm lại các sửa theo REVIEW-11; các sửa theo REVIEW-12 chờ lượt kiểm lại.

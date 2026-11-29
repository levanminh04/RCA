# T-077 — dọn lab trước demo: thay đổi, kiểm, triển khai

Repo lab `D:/Project/flashticket-rca-lab`. Gốc trên máy (obs, app, tải): `c1da15f`. Commit mới trên laptop (chưa push): `94bb11e` (T-076, đường `/canh-bao`), `da9c843`, `552f69e`, `d04d58f` (T-070 REVIEW-5/6/7), `3579464` (A2 `observability/tls/`), và commit T-077 (A3, B, C, D).

## 1. Bảng tên

| Nhóm | Cũ | Mới |
|---|---|---|
| A3 | `observability/alert-receiver/compose.yaml` (2 service, project `t073-webhook`) | `rca-webhook.compose.yaml` + `bo-nhan-nhe.compose.yaml`, project `rca-canh-bao` |
| A3 | `/srv/flashticket-rca/alerts/receiver.env`: `T073_WEBHOOK_IMAGE`, `T073_SPOOL_DIR=/srv/rca-lab/...` (giữ chỗ), `T072_RA_DIR` | `RCA_WEBHOOK_IMAGE`, `BO_NHAN_RA_DIR` (bỏ biến spool giữ chỗ) |
| B | service/alias/container `t073-webhook` / `flash-ticket-t073-webhook` | `rca-webhook` / `flash-ticket-rca-webhook` |
| B | service/alias/container `t072-bo-nhan` / `flash-ticket-t072-bo-nhan` | `bo-nhan-nhe` / `flash-ticket-bo-nhan-nhe` |
| B | biến `T073_SPOOL_DIR`, `T073_UID`, `T073_GID` | `RCA_SPOOL_DIR`, `RCA_UID`, `RCA_GID` |
| B | URL integration `http://t072-bo-nhan:9172/t072` | `http://bo-nhan-nhe:9172/t072` |
| B | `server_version 't073-webhook/1'` | `rca-webhook/1` |
| C | `title` 11 luật (`t072-p95-booking`, …) | "Độ trễ p95 cao – Booking", "Tỷ lệ lỗi 5xx cao – Booking", …, "Liveness lỗi", "Mất quan sát – thiếu lần dò liveness", "Mất quan sát – gateway không có mẫu mới" |
| D (giữ) | UID luật `t072-*`, nhãn `t072_*`, `T072-i1-1`, `T072-bieu-thuc-1`, contact point `t072-bo-nhan-nhe` / integration `t072-webhook`, nhãn nguồn `t073-b`, UID dashboard `t065-*`, `rca/lib/g1_export.py`, toxic `t063`, `T068_GAY_LOI_DO_THI`, chú thích `test-environment/` | lý do ở `docs/name-map.md` của lab |

**Căn cứ đổi `title` (C).** `incidents.ma_luat` lấy mã luật từ nhãn `t072_uid`; chỉ khi cảnh báo `DatasourceError`/`DatasourceNoData` không có nhãn này mới dùng `rulename` = `title`. Mã Grafana v13.3.0 (bản đang chạy trên obs: `grafana server -v` → `Version 13.3.0 (commit: 6f8ce3c693b4…)`):
- `pkg/services/ngalert/state/cache.go` `expandAnnotationsAndLabels`: nhãn trạng thái = nhãn hệ thống + nhãn lỗi (`ref_id`, `datasource_uid`) + nhãn tự đặt của luật (`alertRule.Labels`, gồm `t072_uid`) + nhãn kết quả;
- `pkg/services/ngalert/state/compat.go` `StateToPostableAlert` → `errorAlert`: chép nhãn trạng thái, chỉ ghi đè `alertname`, thêm `rulename`.
- Các luật đặt `noDataState` OK/Alerting → không sinh `DatasourceNoData`.
→ Cảnh báo lỗi nguồn vẫn mang `t072_uid`; nhánh `rulename` không dùng tới. Dữ liệu đã lưu trên obs không phân xử được (`webhook.jsonl`: 14 cảnh báo, 0 cảnh báo lỗi nguồn).

**Phép thử cùng bản dựng (T-077 REVIEW R4).** Grafana trên obs là bản dựng có vá (`release-13.3.0#patched`, commit `6f8ce3c693b4…`), khác commit của tag công khai, nên mã của tag chưa đủ. Chạy đúng image `grafana/grafana@sha256:488984b7…` (chỉ mục đa kiến trúc; bản amd64 trên laptop báo cùng `Version 13.3.0 (commit: 6f8ce3c693b4…, branch: release-13.3.0#patched)`) với `rules.yaml` tại `beae4c1` và datasource `prometheus` trỏ địa chỉ không tồn tại (`thu-grafana/ds.yaml`), bộ nhận `bo-nhan-nhe` cục bộ trên mạng tạm. 28/11 19:49:40Z bật; sau ~65 s có `DatasourceError`. Kết quả (`thu-grafana/webhook.jsonl`, 12 cảnh báo, đủ 11 luật): nhãn có `t072_uid` (ví dụ `{"alertname": "DatasourceError", "rulename": "Liveness lỗi", "t072_uid": "t072-live", "t072_loai": "he-thong", …}`); `incidents.ma_luat` (mã lab thật) trả đúng UID gốc cả 12, `BoGom.lop` trả `quan-sat`. Log (`thu-grafana/grafana-log-chon.txt`): `provisioning.alerting` "finished to provision alerting", không lỗi; lỗi còn lại là datasource không tồn tại (cố ý) và thư mục dashboard/plugin không có trong bộ thử. Giới hạn: không tái tạo `grafana.env` của obs (chứa bí mật).

## 2. Kiểm trên laptop (29/11)

| Kiểm | Kết quả |
|---|---|
| `rules.yaml` trước/sau (chương trình, `yaml.safe_load`) | 11 luật, UID đúng thứ tự; mọi trường trừ `title` giống hệt; contact point giữ tên và UID integration; chỉ URL đổi |
| `docker compose config -q` | `bo-nhan-nhe` với env chung (không có biến spool): OK; `rca-webhook` với env lượt: OK; `rca-webhook` thiếu `RCA_SPOOL_DIR`: báo lỗi rõ |
| Chạy hai bộ nhận trên mạng tạm `flash-ticket-obs-pinned_default`, image `python@sha256:5e2bdb1b…` | POST tới `http://bo-nhan-nhe:9172/t072` → 200, `webhook.jsonl` có dòng; POST tới `http://rca-webhook:8080/canh-bao` → 200, `Server: rca-webhook/1`, spool có dòng `seq 1`; `GET /canh-bao/song` 200; cả hai healthy |
| `stop` riêng `rca-webhook` | `bo-nhan-nhe` giữ nguyên `StartedAt`, đang chạy |
| Dọn bộ thử | 0 container, xóa mạng tạm (do phép thử tạo) |
| Phép thử bộ nhớ T-070 (`test_t070_r6.py`, `test_t070_r7.py`, scratchpad phiên 28/11) | 14/14, 15/15 |
| `py_compile webhook_receiver.py`; YAML luật | đạt |
| `git grep` tên cũ (trừ `docs/name-map.md`, ghi chú lịch sử `t073-webhook-e5`) | 0 chỗ |
| Grafana cùng digest nạp `rules.yaml` mới, cảnh báo lỗi nguồn (R4) | đạt; xem §1 |

**Chưa kiểm:** Grafana trên obs nạp cấu hình mới (bước 6–8 §3); Test đầu cuối qua Grafana (cần Minh). Compose trên Docker của obs (v5.7.0): Codex đã kiểm `config -q` qua stdin (REVIEW T-077).

## 3. Triển khai (chờ Minh duyệt; ~30 phút; cần Minh có phiên Grafana: đường hầm tới cổng 3000 của obs)

Bản 4 (bản 3 sửa theo `REVIEW.md` R1–R3, `REVIEW-2.md` N1–N2; bản 4 sửa lỗi quyền file của lần triển khai 1, `trien-khai.md`): bật bộ mới **song song**, chuyển đích bằng restart Grafana, **xác nhận Grafana gửi tới bộ mới khi bộ cũ vẫn còn chạy**, rồi mới dừng bộ cũ. Không có lúc nào thiếu bộ nhận. Bản 1, 2 xem lịch sử git của file này.

Đặt `R=/opt/flashticket-rca`, `A=/srv/flashticket-rca/alerts`, `S=<SHA đầy đủ của commit lab Minh duyệt>`, `G=c1da15f<…đủ 40 ký tự>`. Mọi lệnh git dùng `git -C "$R"`. Ghi giờ UTC và đầu ra từng bước vào `results/T-077/trien-khai.md`.

0. **Kiểm trước, cả ba máy (chỉ đọc).** Trên **obs, app, máy tải**: `git -C "$R" rev-parse HEAD` phải bằng `$G`; `git -C "$R" status --porcelain` phải rỗng. Ghi đúng HEAD từng máy (đây là đích lui của máy đó). Thêm:
   - obs: `pgrep -af 'chuoi_tai|tai_linux|stage_b|orchestrator|inject.py|xuat_chuoi'` rỗng (danh sách D6 runbook T-076); `docker ps` có `flash-ticket-t072-bo-nhan`; ghi `wc -l $A/bo-nhan/webhook.jsonl`.
   - máy tải: `test -z "$(docker ps -q --filter name=rca-tai-)"` (không có k6 đang chạy); `pgrep -af chuoi_tai` rỗng.
   - app: `/srv/flashticket-rca/faults/inject-state/` không có hạn pause còn hiệu lực.
   - Máy nào khác `$G` hoặc cây bẩn, hoặc điều kiện rảnh không đạt → dừng, trình Minh.
1. **Tải và kiểm đúng SHA khi bộ cũ còn chạy** (obs): `git -C "$R" fetch origin`; `git -C "$R" cat-file -e "$S^{commit}"`; `git -C "$R" merge-base --is-ancestor "$G" "$S"`.
2. **Giữ cách gọi bộ cũ** (cần khi lui sau checkout): `( umask 077; git -C "$R" show "$G":observability/alert-receiver/compose.yaml > $A/compose-truoc-t077.yaml )` — `umask` chỉ trong subshell, không lan sang checkout (lỗi lần 1). Env cũ `$A/receiver.env` **không sửa** tới bước 10.
3. **Env mới, file riêng** (trong subshell `( umask 077; … )`): `IMG=$(sed -n 's/^T073_WEBHOOK_IMAGE=//p' $A/receiver.env); printf 'RCA_WEBHOOK_IMAGE=%s\nBO_NHAN_RA_DIR=%s/bo-nhan\n' "$IMG" "$A" > $A/receiver.env.t077` (giữ digest image cũ).
4. **Checkout obs:** kiểm lại ngay trước: HEAD `= $G`, `status --porcelain` rỗng; `git -C "$R" checkout --detach "$S"`; `test "$(git -C "$R" rev-parse HEAD)" = "$S"`; `status --porcelain` rỗng. **Kiểm quyền:** mọi file trong `git -C "$R" diff --name-only "$G" "$S"` còn tồn tại phải cho mọi người đọc (`stat -c %A` có `r` ở nhóm other), nhất là `observability/grafana/provisioning/alerting/rules.yaml`; có file không đọc được → §4 (a), không restart Grafana. Bộ cũ vẫn chạy (file `bo_nhan.py` nó gắn có ở cả hai revision).
5. **Bật bộ mới song song:** `docker compose -p rca-canh-bao --env-file $A/receiver.env.t077 -f "$R"/observability/alert-receiver/bo-nhan-nhe.compose.yaml up -d`; chờ `flash-ticket-bo-nhan-nhe` healthy. Hai bộ cùng ghi `$A/bo-nhan/webhook.jsonl`; Grafana vẫn gọi đích cũ.
6. **Chuyển đích:** ghi giờ T6; `docker restart flash-ticket-obs-grafana`; chờ `/api/health` ok; `docker logs --since <T6> flash-ticket-obs-grafana 2>&1 | grep 'level=error'`: chỉ chấp nhận dòng `provisioning.plugins … no such file` đã có từ trước (`results/T-070/don/sau-buoc-2/README.md`); lỗi khác của `provisioning.alerting` hoặc `ngalert` → §4 (b).
7. **Xác nhận đích khi hai bộ còn chạy (bắt buộc, Minh làm trên Grafana):**
   - trang Contact points → `t072-bo-nhan-nhe` → integration `t072-webhook`: URL đã lưu và đang dùng là `http://bo-nhan-nhe:9172/t072`. Alias `bo-nhan-nhe` chỉ gắn vào container mới trên mạng quan sát (kiểm `docker inspect flash-ticket-bo-nhan-nhe` và `flash-ticket-t072-bo-nhan`, mục aliases), nên Grafana gửi tới đây là tới bộ mới.
   - bấm Test của `t072-webhook`; đạt khi `webhook.jsonl` có dòng mới với `nhan_webhook_utc` sau lúc bấm và thân là thông báo Test của Grafana. Đối chiếu theo giờ và nội dung, không theo số dòng (tin thật có thể đến cùng lúc).
   - Minh xem danh sách luật hiện tên mới.
   - URL khác hoặc không có dòng Test → **giữ bộ cũ**, §4 (b).
8. **Dừng bộ cũ:** `docker compose -p t073-webhook --project-directory "$R"/observability/alert-receiver --env-file $A/receiver.env -f $A/compose-truoc-t077.yaml down`. Từ đây chỉ còn bộ mới.
9. **Test lại trạng thái cuối:** Minh bấm Test lần nữa; dòng mới tới (chỉ còn bộ mới). Không đạt → §4 (c).
10. **Chốt env:** `mv $A/receiver.env $A/receiver.env.truoc-t077-<UTC>`; `mv $A/receiver.env.t077 $A/receiver.env`.
11. **app, máy tải** (từng máy; ghi máy nào đã đổi): kiểm lại ngay trước: HEAD `= $G`, `status --porcelain` rỗng; `git -C "$R" fetch origin`; `git -C "$R" cat-file -e "$S^{commit}"`; `git -C "$R" checkout --detach "$S"`; `test "$(git -C "$R" rev-parse HEAD)" = "$S"`; `status --porcelain` rỗng. Không restart dịch vụ.
    - Một máy lỗi (SSH, fetch, checkout): dừng ở máy đó, ghi lý do. Nguyên nhân rõ và sửa được (ví dụ mạng chập chờn) → làm lại đúng bước còn thiếu của máy đó. Không rõ, hoặc Minh quyết lui cả đợt → §4 (c) cho obs và lui đúng các máy đã đổi.

## 4. Hoàn tác (theo điểm dừng; lui obs về HEAD ghi ở bước 0)

- **(a) Lỗi ở bước 1–5** (Grafana chưa restart, bộ cũ còn chạy): `docker compose -p rca-canh-bao --env-file $A/receiver.env.t077 -f "$R"/observability/alert-receiver/bo-nhan-nhe.compose.yaml down` (nếu đã bật); `git -C "$R" checkout --detach "$G"` (nếu đã checkout), kiểm HEAD, `status --porcelain` rỗng; đổi tên `receiver.env.t077` → `.hong-<UTC>`. Kiểm `flash-ticket-t072-bo-nhan` vẫn Up.
- **(b) Lỗi ở bước 6–7, bộ cũ còn chạy:** `git -C "$R" checkout --detach "$G"`, kiểm HEAD, `status` rỗng; `docker restart flash-ticket-obs-grafana` (về URL `http://t072-bo-nhan:9172/t072`); Minh xem URL integration là đích cũ và bấm Test → dòng mới tới (alias `t072-bo-nhan` chỉ gắn bộ cũ); **sau đó** mới gỡ bộ mới bằng `docker rm -f flash-ticket-bo-nhan-nhe` (file compose mới không có ở `$G`).
- **(c) Lỗi ở bước 8–10, bộ cũ đã dừng:** env cũ là `$A/receiver.env` (trước bước 10) hoặc `$A/receiver.env.truoc-t077-<UTC>` (sau bước 10; đổi tên lại). `docker compose -p t073-webhook --project-directory "$R"/observability/alert-receiver --env-file <env cũ> -f $A/compose-truoc-t077.yaml up -d t072-bo-nhan`, chờ healthy (bộ mới vẫn chạy); `git -C "$R" checkout --detach "$G"`, kiểm HEAD, `status` rỗng; `docker restart flash-ticket-obs-grafana`; Minh xem URL là đích cũ, bấm Test → dòng mới tới; **sau đó** `docker rm -f flash-ticket-bo-nhan-nhe`.
- **app, máy tải:** chỉ máy đã đổi ở bước 11: `git -C "$R" checkout --detach <HEAD ghi ở bước 0 của máy đó>`, kiểm HEAD, `status --porcelain` rỗng.

Thư mục `bo-nhan/`, spool, các lượt cũ không bị đụng ở mọi trường hợp.

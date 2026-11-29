# T-077 — nhật ký triển khai lần 1 (29/11/2026)

Theo `results/T-077/README.md` §3 bản 3. Lab `S=ba1e4cbe2f51a2222790b0eb866cd998f1aec6f8`, gốc `G=c1da15f07775dd1b59e766622c902bb55d5f0ea6`. Lệnh chạy qua `results/T-070/kiem-ke/tho/lenh/ssh.sh <máy>`, script qua stdin.

| Giờ UTC (28/11) | Bước | Kết quả |
|---|---|---|
| 23:38 | push lab | `c1da15f..ba1e4cb` lên `origin/main` (kiểm trước `origin/main = c1da15f`) |
| 23:40:42–46 | 0 | obs, app, máy tải: HEAD = G, cây sạch. obs: 0 tiến trình D6, `flash-ticket-t072-bo-nhan` Up 4 ngày healthy, `webhook.jsonl` 14 dòng. app: 0 file hạn pause. Máy tải: lần đầu `docker ps` không có `sudo` → lỗi quyền (số 0 không tin được); kiểm lại `sudo -n docker ps -q --filter name=rca-tai-`: rc 0, 0 container |
| 23:41:10 | 1 | fetch; `cat-file -e S`; `merge-base --is-ancestor G S`: đạt |
| 23:41:11 | 2 | `umask 077`; `compose-truoc-t077.yaml` (600, 4396 byte) |
| 23:41:11 | 3 | `receiver.env.t077` (digest `5e2bdb1b0d54…` giữ nguyên) |
| 23:41:11 | 4 | checkout S, HEAD = S, cây sạch |
| 23:41:11–41 | 5 | `flash-ticket-bo-nhan-nhe` healthy sau ~35 s; bộ cũ vẫn healthy; alias tách biệt (`t072-bo-nhan` chỉ ở bộ cũ, `bo-nhan-nhe` chỉ ở bộ mới) |
| 23:41:52 | 6 | restart Grafana → **lỗi**: `Failed to provision alerting … open /etc/grafana/provisioning/alerting/rules.yaml: permission denied`; module provisioning hỏng, Grafana khởi động lại liên tục (restarts=10 lúc 23:44:23) |
| 23:44:23 | §4 (b) | **Nguyên nhân:** `umask 077` ở bước 2 nằm cùng phiên shell với `git checkout` ở bước 4 → các file checkout ghi ra (những file khác giữa G và S, gồm `rules.yaml`) mang quyền 600, chủ `ubuntu`; Grafana trong container không đọc được. Lui: phiên shell mới (umask 0002), `checkout --detach G`, HEAD = G, cây sạch; `rules.yaml`, `README.md` về `-rw-rw-r--`; restart Grafana |
| 23:44:30 | §4 (b) | Grafana health `ok`, `13.3.0`, restarts=0; `provisioning.alerting` "finished to provision alerting"; chỉ còn dòng `provisioning.plugins` đã biết. Grafana gián đoạn ~2,5 phút (23:41:52–23:44:30). Bộ nhận cũ chạy suốt. Không còn file 600 trong cây (`find … -perm 600`: 0). `webhook.jsonl` vẫn 14 dòng (không có cảnh báo trong lúc này) |
| 23:48:43 | §4 (b) | Minh cho Claude thao tác trong trình duyệt của app (Grafana qua đường hầm `127.0.0.1:13000`, phiên của Minh): trang sửa contact point `t072-bo-nhan-nhe` hiện URL `http://t072-bo-nhan:9172/t072`; bấm Test → "Send test notification" (Predefined). `webhook.jsonl` 14 → 15 dòng, dòng mới `nhan_webhook_utc` 23:48:43.914Z, đường `/t072`, `TestAlert` firing → Grafana gửi tới bộ cũ |
| 23:48:56 | §4 (b) | `docker rm -f flash-ticket-bo-nhan-nhe`. obs: HEAD `c1da15f`, cây sạch; `flash-ticket-t072-bo-nhan` healthy; Grafana Up. Còn `compose-truoc-t077.yaml`, `receiver.env.t077` trong `/srv/flashticket-rca/alerts/` (600, dùng lại khi triển khai lại). app, máy tải chưa đổi. **Lần 1 kết thúc: đã lui đủ** |

**Sửa đề xuất cho lần sau (chờ duyệt):** bước 2, 3 chạy `umask 077` trong subshell `( umask 077; … )` để không lan sang checkout; sau bước 4 thêm kiểm `stat -c %a` của `observability/grafana/provisioning/alerting/rules.yaml` và các file đổi giữa G và S phải đọc được bởi mọi người (không phải 600) trước khi restart Grafana.

# Lần 2 (29/11/2026, hướng dẫn bản 4)

Cùng `S`, `G`. Sửa so với lần 1: `umask 077` chỉ trong subshell ở bước 2–3; kiểm quyền file sau checkout ở bước 4. Bước 7, 9 do Claude thao tác trên Grafana (trình duyệt trong app, `127.0.0.1:13000`, phiên của Minh) theo lời Minh.

| Giờ UTC (29/11) | Bước | Kết quả |
|---|---|---|
| 00:06:11–14 | 0 | obs, app, máy tải: HEAD = G, cây sạch. obs 0 tiến trình D6, `flash-ticket-t072-bo-nhan` healthy, `webhook.jsonl` 15 dòng. app 0 hạn pause, 0 container paused. Máy tải `sudo -n docker ps -q --filter name=rca-tai-`: rc 0, 0 container; 0 `chuoi_tai` |
| 00:06:27 | 1 | fetch, `cat-file -e S`, `merge-base --is-ancestor G S`: đạt. `umask` phiên = 0002 |
| 00:06:27 | 2–3 | `compose-truoc-t077.yaml`, `receiver.env.t077` tạo trong subshell `umask 077` (600); `umask` sau đó vẫn 0002 |
| 00:06:28 | 4 | checkout S, HEAD = S, cây sạch; **kiểm quyền**: mọi file trong `git diff --name-only G S` còn tồn tại đọc được bởi other; `rules.yaml` `-rw-rw-r--` |
| 00:06:28–63 | 5 | `flash-ticket-bo-nhan-nhe` healthy sau ~35 s; bộ cũ healthy |
| 00:07:07 | 6 | restart Grafana; health `ok` (13.3.0, commit `6f8ce3c6…`) sau ~9 s, restarts=0; "finished to provision alerting"; `level=error` ngoài dòng plugins đã biết chỉ có `job cleanup controller failed: context canceled` lúc 00:07:07.57 (tiến trình cũ đang tắt khi restart; lần lui 1 cũng có) |
| 00:07:53 | 7 | Contact point `t072-bo-nhan-nhe`, integration `t072-webhook`: URL `http://bo-nhan-nhe:9172/t072` (alias chỉ ở container mới, `docker inspect` lần 1). Test → `webhook.jsonl` 15 → 16, dòng `TestAlert` 00:07:54.022Z, `/t072`. Trang nhóm luật `canh-bao`: đủ 11 luật tên mới ("Độ trễ p95 cao – Booking" … "Mất quan sát – gateway không có mẫu mới"). (Lỡ bấm một ô lọc trạng thái ở trang danh sách luật — chỉ đổi bộ lọc trên URL, không lưu.) |
| 00:08:27 | 8 | `docker compose -p t073-webhook --project-directory … -f compose-truoc-t077.yaml down`: `flash-ticket-t072-bo-nhan` Stopped, Removed |
| 00:08:49 | 9 | Test lại (chỉ còn bộ mới) → 16 → 17, `TestAlert` 00:08:55.037Z |
| 00:08:58 | 10 | `receiver.env` → `receiver.env.truoc-t077-20261129T000858Z`; `receiver.env.t077` → `receiver.env` (chỉ `RCA_WEBHOOK_IMAGE`, `BO_NHAN_RA_DIR`) |
| 00:09:08–11 | 11 | app, máy tải: kiểm lại HEAD = G, cây sạch; fetch; checkout S; HEAD = S, cây sạch |
| 00:09:30 | kiểm cuối | obs HEAD `ba1e4cb` sạch; container: `flash-ticket-bo-nhan-nhe` + 5 `flash-ticket-obs-*`; 0 container tên `t072`/`t073`; project `flash-ticket-obs-pinned`, `rca-canh-bao`; `receiver.env` 0 biến `T073_`/`T072_`, 0 chuỗi `rca-lab`; Grafana running, restarts=0 |

**Kết quả lần 2: đạt.** Ba máy cùng `ba1e4cb`, cây sạch. Bộ nhận cảnh báo chạy dưới tên mới, Grafana gửi tới đó (Test hai lần). Không có lúc nào thiếu bộ nhận. Lưu lại trên obs: `compose-truoc-t077.yaml`, `receiver.env.truoc-t077-20261129T000858Z` (đích lui §4 (c)).

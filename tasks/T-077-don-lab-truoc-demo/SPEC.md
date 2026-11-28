# T-077 — dọn repo lab và máy lab trước demo

- **Trạng thái:** đã duyệt (29/11/2026, Minh "Duyệt kế hoạch" cho kế hoạch trình trong chat ngày 28–29/11, gồm ba lựa chọn đề xuất: tạo T-077, giữ tên contact point, duyệt nguyên bảng tên mới)
- **Người làm:** Claude
- **Người phản biện:** Codex
- **Thuộc gói MRP:** P9/P10 (vận hành phục vụ demo), ngoài G0–G4 — **Cổng:** không

## Mục tiêu

Minh cần "một nơi sạch đẹp để demo, tạm demo trên Oracle" (28/11), demo cả app FlashTicket lẫn RCA trực tuyến (T-076 Phần B), chạy ổn, giữ dữ liệu cũ. Minh lo các phần sau đợt dọn 11/2026 chưa được dọn đủ: biến `T073_SPOOL_DIR`, endpoint bộ nhận, repo lab chưa sạch.

Task là **cài đặt/vận hành**, không trả lời câu hỏi nghiên cứu. Đạt task cho phép bước 9–10 của T-076 chạy trên một commit lab duy nhất, sạch, đã kiểm. Không đánh giá phương pháp RCA.

Tiêu chí "sạch":
1. Trên máy và trong repo không còn đường dẫn, giá trị giữ chỗ, endpoint cũ trỏ vào thứ đã bỏ.
2. Cây lab sạch, đã push; obs, app, máy tải chạy đúng một commit.
3. Tên người xem demo thấy là tên đọc được, không mang mã task.
4. Định danh dữ liệu cũ giữ nguyên và ghi vào `docs/name-map.md` của lab.
5. Bộ nhận nhẹ đang chạy liên tục không gián đoạn quá vài giây.

## Câu hỏi, bằng chứng và quyết định

| Câu hỏi | Lựa chọn | Phép kiểm | Ghi chú |
|---|---|---|---|
| Đổi tên nào an toàn? | Tên vận hành (project, container, alias, biến môi trường, URL integration, `server_version`) và tiêu đề luật | `docker compose config` hai file mới; chạy hai bộ nhận trên laptop, gửi thử bằng `curl`; `incidents.ma_luat` dùng nhãn `t072_uid`, không dùng tiêu đề (`incidents.py:84`) | tiêu đề đổi làm fingerprint cảnh báo mới khác cũ; không ảnh hưởng ca đã lưu |
| Định danh nào giữ? | UID luật `t072-*`, nhãn `t072_*`, `T072-i1-1`, `T072-bieu-thuc-1`, `t073-b`, UID dashboard `t065-*`, `g1_export.py`, toxic `t063`, chú thích `test-environment/`, `T068_GAY_LOI_DO_THI` | đối chiếu chỗ dùng (tiêu chí E5, dữ liệu ca đã lưu, mã ghim) | ghi lý do trong `docs/name-map.md` |
| Vì sao còn `T073_SPOOL_DIR` giữ chỗ? | compose gộp hai service; nội suy `:?` của cả file đòi mọi biến | tách hai file compose; `docker compose config` của bộ nhận nhẹ không cần biến spool | bỏ dòng giữ chỗ khỏi env chung |
| Tên contact point `t072-bo-nhan-nhe` | **giữ** ở task này (Minh duyệt) | — | đổi cần `deleteContactPoints` và sửa `receiver:` 11 luật; runbook bước 10 dùng tên này |

## Đầu vào

- Repo lab `D:/Project/flashticket-rca-lab` @`552f69e` + 3 file sửa T-070 REVIEW-7 chưa commit + `observability/tls/` chưa theo dõi.
- Kết quả kê đồ sót chỉ đọc ngày 28/11 (LOG T-076 mục 28/11, "Kê đồ sót").
- Runbook `results/T-076/exp-app/runbook-online.md` bản 3.

## Đầu ra

- Commit lab: sửa T-070 (A1), `observability/tls/` (A2), tách compose bộ nhận + đổi tên vận hành (A3, B), tiêu đề luật (C), `docs/name-map.md` (D), README liên quan.
- `results/T-077/`: bảng tên cũ → mới, kết quả kiểm laptop, nhật ký triển khai trên máy, lệnh hoàn tác.
- Runbook T-076 dùng tên mới (E).

## Phạm vi ghi

- Repo lab: `observability/alert-receiver/`, `observability/grafana/provisioning/alerting/rules.yaml`, `observability/grafana/README.md`, `observability/tls/`, `rca/online/webhook_receiver.py`, `rca/online/README.md`, `docs/name-map.md`, và 3 file sửa T-070 (`load/controller/chuoi_tai.py`, `load/controller/tai_linux.py`, `rca/online/g1_b.py`, sửa đã duyệt ở T-070).
- Repo RCA: `results/T-077/`, `results/T-076/exp-app/runbook-online.md` (đổi tên), `tasks/T-077-don-lab-truoc-demo/`, dòng T-077 (và dòng T-070, T-076 khi liên quan) trong `docs/STATE.md`.
- Máy (sau khi Minh duyệt bước triển khai): obs `/opt/flashticket-rca` (`git pull`), `/srv/flashticket-rca/alerts/` (env mới, sao lưu env cũ), container bộ nhận, restart Grafana; app và máy tải chỉ `git pull`.

## Các bước

1. Laptop: sửa A1–A3, B, C, D, E — kiểm bằng: `docker compose config` hai file, chạy hai bộ nhận cục bộ và gửi thử, YAML luật hợp lệ và 11 UID không đổi, phép thử bộ nhớ T-070 (`test_t070_r6.py`, `test_t070_r7.py`), `git grep` tên cũ còn lại chỉ thuộc nhóm D.
2. Codex soát một lượt toàn bộ thay đổi (thay cho T-070 REVIEW-8 riêng); Minh chạy hoặc cho người làm chạy.
3. Minh duyệt → push lab.
4. obs (~20–30 phút): sao lưu `receiver.env`; `git pull`; tạo env mới; `docker compose -p t073-webhook down`; `up` bộ nhận nhẹ mới; restart Grafana; bấm Test integration, kiểm `webhook.jsonl` có dòng mới; danh sách luật hiện tên mới.
5. app, máy tải: `git pull`.
6. Hoàn tác: checkout `c1da15f`, khôi phục `receiver.env` cũ, `up` lại project `t073-webhook`, restart Grafana; dữ liệu spool, `bo-nhan/`, lượt cũ giữ nguyên.

## Kiểm đúng đắn

- Tên luật đổi không đổi UID, biểu thức, ngưỡng, nhãn (so YAML trước/sau bằng chương trình, chỉ cho khác `title`).
- Bộ nhận nhẹ sau đổi tên ghi đúng file `bo-nhan/webhook.jsonl` cũ (cùng thư mục host).
- Sau triển khai: Test integration tới bộ nhận nhẹ; không có `level=error` provisioning.

## Tiêu chí xong

Năm tiêu chí "sạch" ở Mục tiêu đạt, kiểm bằng lệnh ghi trong `results/T-077/`; Codex soát; Minh nghiệm thu.

## Không làm

Không đổi UID luật, nhãn, lược đồ, UID dashboard, dữ liệu ca, mã ghim `g1_export.py`; không đổi tên contact point; không đụng máy 84, FlashTicket, dữ liệu DB demo; không chạy tải hay tiêm lỗi.

## Chi phí ước lượng

~2 giờ laptop, ~15 phút Codex, ~30 phút triển khai. Không lượt nào quá 1 giờ; không tải dữ liệu.

## Rủi ro và điều chưa chắc

- **Chưa kiểm:** compose mới trên obs (Docker phiên bản obs); khoảng gián đoạn thật của bộ nhận nhẹ khi thay container.
- Grafana restart đánh giá lại luật; làm lúc không có tải.

## Prompt bàn giao

Ở LOG.

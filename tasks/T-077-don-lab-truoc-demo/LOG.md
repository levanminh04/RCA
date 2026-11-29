# Nhật ký T-077

Chỉ người làm ghi file này; phiên phản biện không ghi (AGENTS mục 9). Chỉ ghi thêm vào cuối, không sửa mục cũ.

---

## Phiên 1 — 29/11/2026 — Claude — laptop — vai trò: người làm

**Mở phiên:** tiếp từ phiên T-076/T-070 cùng ngày. Kế hoạch dọn trình trong chat (kê đồ sót chỉ đọc: LOG T-076 mục 28/11).

**Quyết định của Minh trong phiên:**
- 29/11 — "Duyệt kế hoạch": tạo T-077 (SPEC này), giữ tên contact point `t072-bo-nhan-nhe`, duyệt nguyên bảng tên mới. Không trình Codex soát SPEC riêng (Minh duyệt thẳng kế hoạch).

**Diễn biến:**
- 29/11 — A1: lab commit `d04d58f` (3 file sửa T-070 REVIEW-7). A2: lab commit `3579464` (`observability/tls/ca.crt`, `tao-chung-chi.sh`; kiểm không có khóa riêng).
- 29/11 — A3 + B (chưa commit): `git mv compose.yaml → rca-webhook.compose.yaml` (service `rca-webhook`, container `flash-ticket-rca-webhook`, alias `rca-webhook`, biến `RCA_WEBHOOK_IMAGE`, `RCA_SPOOL_DIR`, `RCA_UID/GID`); thêm `bo-nhan-nhe.compose.yaml` (service/alias `bo-nhan-nhe`, container `flash-ticket-bo-nhan-nhe`, `BO_NHAN_RA_DIR`); cả hai project `rca-canh-bao` (đúng bảng duyệt; Compose có thể báo "orphan containers", ghi chú trong file). `webhook_receiver.py` `server_version` → `rca-webhook/1`.
- 29/11 — C (chưa commit): `rules.yaml` đổi `title` 11 luật và URL integration → `http://bo-nhan-nhe:9172/t072`; kiểm bằng chương trình: 11 UID, mọi trường khác giống hệt, contact point giữ tên và UID integration.
- 29/11 — **Dừng C, trình lại (Luật 0 §2.5).** `incidents.ma_luat` (`rca/online/incidents.py:82–91`) lấy mã luật từ `t072_uid`; nếu cảnh báo `DatasourceError`/`DatasourceNoData` không mang nhãn này thì lấy `rulename` = `title`. Đợt dọn 11/2026 cố ý giữ `title` vì vậy (`observability/grafana/provisioning/alerting/README.md`, `docs/name-map.md:66`). Kế hoạch đã duyệt bỏ sót điểm này. Đọc `webhook.jsonl` trên obs (chỉ đọc): 14 cảnh báo, 0 cảnh báo lỗi nguồn → dữ liệu đã lưu không phân xử được cảnh báo lỗi nguồn có mang nhãn luật hay không. **Chưa kiểm.**
  - Chờ Minh chọn: giữ `title`, hoặc kiểm mã Grafana v13.3 xem cảnh báo lỗi nguồn có giữ nhãn luật không rồi mới đổi.
- 29/11 — Minh "Kiểm mã Grafana". Mã Grafana v13.3.0 (`pkg/services/ngalert/state/cache.go` `expandAnnotationsAndLabels`, `compat.go` `StateToPostableAlert`/`errorAlert`; tải raw từ GitHub tag `v13.3.0`): nhãn trạng thái gồm nhãn tự đặt của luật (`t072_uid`); `errorAlert` chép nhãn, chỉ ghi đè `alertname`, thêm `rulename`. Luật đặt `noDataState` OK/Alerting → không sinh `DatasourceNoData`. obs chạy đúng bản: `grafana server -v` → `Version 13.3.0 (commit: 6f8ce3c693b4…)`. → Đổi `title` an toàn; tiếp tục C theo kế hoạch đã duyệt.
- 29/11 — D, E (chưa commit): lab `docs/name-map.md` (bảng tên mới T-077; dòng giữ: UID và nhãn luật, contact point, kèm căn cứ Grafana cho `title`; bỏ `t073-webhook`, `flash-ticket-t072-bo-nhan` khỏi dòng giữ), `observability/grafana/provisioning/alerting/README.md`, `rca/online/README.md`; RCA `results/T-076/exp-app/runbook-online.md` (A1, A3, A5, C4, D1-DEMO URL `rca-webhook`). Hai README lab nằm ngoài danh sách "Phạm vi ghi" của SPEC nhưng là tài liệu của chính các file đổi tên (SPEC Đầu ra: "README liên quan") — ghi rõ ở đây.
- 29/11 — Kiểm laptop (`results/T-077/README.md` §2): `rules.yaml` chỉ đổi `title` + URL; `docker compose config` hai file (bộ nhận nhẹ không cần biến spool; thiếu `RCA_SPOOL_DIR` báo lỗi rõ); chạy hai bộ nhận trên mạng tạm, POST theo alias mới → 200, ghi `webhook.jsonl`/spool, `Server: rca-webhook/1`, healthy; `stop` `rca-webhook` không đụng `bo-nhan-nhe`; dọn bộ thử; T-070 `test_t070_r6` 14/14, `test_t070_r7` 15/15; `git grep` tên cũ 0 chỗ ngoài nhóm giữ. Viết `results/T-077/README.md` (bảng tên, kiểm, lệnh triển khai 0–8, hoàn tác).
  - **Chờ Minh:** commit lab local thay đổi T-077; chạy Codex soát (prompt soạn sẵn, cập nhật SHA sau commit).
  - Lệnh cuối: `git grep` tên cũ trong lab.
- 29/11 — Minh "Duyệt, chạy Codex". Lab commit local `beae4c1` (T-077: alert-receiver, rules.yaml, webhook_receiver.py, name-map, 2 README); cây lab sạch. Chạy Codex CLI (`gpt-6.2-astra`, high) với prompt dưới.

Prompt cho Codex soát kết quả T-077 bước 1 (bản dùng):

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-077, tasks/T-077-don-lab-truoc-demo/ (SPEC.md, Minh duyệt kế hoạch 29/11). Đầu ra cần soát: thay đổi repo lab (đổi tên bộ nhận, tách compose, tiêu đề luật, name-map, README), results/T-077/README.md (bảng tên, kiểm laptop, lệnh triển khai và hoàn tác trên obs/app/tải), bước A2 và tên mới trong results/T-076/exp-app/runbook-online.md; kèm các sửa lab T-070 REVIEW-7 (commit d04d58f) sẽ triển khai cùng lần.
- Công đoạn: soát kết quả bước 1 (laptop) trước khi push lab và triển khai lên máy. Chưa có lượt phản biện nào cho T-077. Lượt này thay cho lượt T-070 REVIEW-8 riêng (sửa REVIEW-7 của T-070: tasks/T-070-dieu-phoi-giai-doan-2/REVIEW-7.md và bảng phản hồi).
- Gói/cổng: P9/P10, vận hành phục vụ demo, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-077-don-lab-truoc-demo/{SPEC.md,LOG.md}; results/T-077/README.md; tasks/T-070-dieu-phoi-giai-doan-2/{SPEC.md,LOG.md,REVIEW-7.md}; tasks/T-076-pr17-otel-may-84/LOG.md (mục 28/11 "Kê đồ sót"); results/T-076/exp-app/runbook-online.md; results/T-073/khai-truoc-e5.json; DT18, hướng dẫn của cô, MRP P9/P10.
- Phản biện và phản hồi trước: tasks/T-070-dieu-phoi-giai-doan-2/REVIEW.md … REVIEW-7.md (bảng phản hồi ở cuối mỗi bản); T-077 chưa có.
- Code và kết quả liên quan: repo lab D:/Project/flashticket-rca-lab @beae4c1 (local, chưa push; máy obs, app, tải ở c1da15f); thay đổi T-077 là commit cuối (git show beae4c1); git diff c1da15f beae4c1 là toàn bộ phần sẽ triển khai (các commit chưa push: 94bb11e, da9c843, 552f69e, d04d58f, 3579464, beae4c1), git show d04d58f; mã Grafana v13.3.0 (pkg/services/ngalert/state/cache.go, compat.go) cho căn cứ đổi title; phép thử bộ nhớ ở C:/Users/84583/AppData/Local/Temp/claude/5926e3c52aa473a7/3bf8996c-27dc-496d-a74a-950b54233485/scratchpad/codex/test_t070_r6.py và test_t070_r7.py (chạy từ gốc repo lab bằng py -3 -B, không gọi máy). Được đọc máy obs bằng bash results/T-070/kiem-ke/tho/lenh/ssh.sh obs, script qua stdin, chỉ lệnh đọc. Không vào máy 84.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ ghi tasks/T-077-don-lab-truoc-demo/REVIEW.md (chưa có; theo mẫu tasks/_MAU/REVIEW.md). Không sửa file nào khác.

Không sửa ngoài phạm vi trên, không commit. Chưa có quyền ghi rõ ràng thì chỉ đọc và trả lời trong chat. Giữ các bản lượt cũ. Không đọc dữ liệu khóa hoặc chạy thực nghiệm ngoài quyền được duyệt.

Đọc nguồn và đầu ra gốc trước khi đọc kết luận các lượt phản biện/phản hồi. Lập nhận xét độc lập trước, không lấy tóm tắt trong LOG thay bằng chứng trên file thật.
Nguồn đối chiếu: docs/STATE.md, SPEC và LOG nếu có; phần trực tiếp chi phối trong docs/MRP.md, docs/WHY.md, docs/DECISIONS.md, docs/LESSONS.md.
Nguồn đề tài: docs/reference/sources/DT18-de-tai-va-nhiem-vu.md và docs/reference/sources/advisor-2026-09-23.md.

Nhiệm vụ: tìm lỗi ảnh hưởng tới (1) tính đúng của lập luận, phương pháp hoặc kết quả,
hoặc (2) độ khớp với DT18 và hướng dẫn của cô.
Kiểm cụ thể: đầu ra có đạt "Tiêu chí xong" trong SPEC không; có ghi ra ngoài "Phạm vi ghi" không;
số trong văn bản có khớp file kết quả không (chạy lại nếu rẻ và được phép); có nhãn nào lọt vào phương pháp không;
có lựa chọn nào thiếu lý do trong docs/WHY.md không; có lặp sai lầm nào trong docs/LESSONS.md không.

Bổ sung yêu cầu phản biện:
1. Phân biệt yêu cầu của DT18/cô, quyết định của Minh, đề xuất và ứng viên. Đối chiếu các câu “chọn”, “sẽ”, “dùng để” với thời điểm bằng chứng phải có. Tìm trường hợp kế hoạch nói chọn sau thực nghiệm nhưng đã cam kết cơ chế trước đó.
2. Kiểm lập luận trong WHY, không chỉ kiểm có mục “tại sao”. Tìm phương án đối lập giả và kết luận mạnh hơn bằng chứng. Khi nêu lỗi, xét cả đoạn có thể phản bác finding đó.
3. Khi tính đúng phụ thuộc vào phương pháp hoặc benchmark được dẫn, đọc bài/code chính thức ở revision liên quan. Lần theo phần chọn đầu vào, tiền xử lý, dùng nhãn, xử lý ngoại lệ và lưu kết quả. Không mặc định code chính thức hoặc bản mới nhất cho kết quả hợp lệ.
4. Lần theo thông tin đồ thị và nhãn từ đầu vào → đặc trưng → điểm bất thường → tập ứng viên → xếp hạng. Với đối chứng “không đồ thị”, xác định thông tin cấu trúc còn lại và phạm vi kết luận phép so sánh thực sự hỗ trợ.
5. Phân biệt lỗi đã xảy ra, mâu thuẫn thiết kế và nguy cơ chưa kiểm. Không biến OPEN thành lỗi chỉ vì chưa hoàn thành công việc thuộc gói sau. Không yêu cầu làm xong P4 ngay tại G0.
6. Mỗi finding ghi rõ bước chịu ảnh hưởng, bằng chứng, hậu quả và sửa tối thiểu. Không tìm cho đủ số lượng. Không đề xuất thêm quy trình, cổng hoặc phép kiểm “cho chắc”. Không chạy thực nghiệm mới hay mở dữ liệu khóa ngoài phạm vi được phép.
7. Kiểm cả đạt SPEC và đạt phần mục tiêu nguồn. Nếu chỉ đạt một phần, nêu phần thiếu và quyết định phụ thuộc. Không dùng “chưa kiểm” làm căn cứ đã xác nhận hoặc “ngoài SPEC” để bỏ nghĩa vụ nghiên cứu. Không ép một nguyên nhân vào chỗ chưa biết.
8. Với nhận định quan trọng, hỏi còn nguyên nhân khả thi nào khác giải thích kết quả và bằng chứng có phân xử được không. Trước khi dùng đầu ra cũ, kiểm hash theo manifest phù hợp; lệch thì dừng phần phụ thuộc và báo Minh. Số làm bằng chứng phải có đường dẫn và con trỏ JSON hoặc lệnh đã chạy kèm kết quả.
9. Kiểm tuân thủ quy trình bằng việc thực tế: vai trò, quyền ghi và duyệt phạm vi; nguồn quyết định; tự kiểm; LOG/STATE/bàn giao theo nghĩa vụ của vai trò; tự đổi mục tiêu/tiêu chí/thiết kế; đề nghị chuyển bước khi thiếu căn cứ. Áp dụng luật và quyền có hiệu lực ở thời điểm việc được làm, không tự mở lại task đã đóng. Chỉ báo vi phạm có bằng chứng và ảnh hưởng cụ thể, không chỉ xác nhận đã đọc AGENTS.
10. Sau tự soát, kiểm từng điểm và phản hồi các lượt trước: đúng / đúng một phần / sai / chưa kiểm được, với bằng chứng riêng. Không mặc nhiên đồng ý với bên nào. Nêu phạm vi lỗi rộng/hẹp hơn hoặc mặt trái của đề xuất sửa.
11. Rà cả phần không được nêu trong LOG, báo cáo hay phản biện trước. Với mỗi bước dữ liệu đi qua (đọc → chuyển đổi → tính → chấm), hỏi quy ước của dữ liệu nguồn (giá trị đặc biệt, đơn vị, gốc, alias, rỗng) có được xử lý đúng không. Không coi phần không ai nêu là đã đúng.
12. Một trạng thái xảy ra đồng loạt (100% lỗi, 100% không hỗ trợ, toàn hòa, toàn rỗng) là dấu hiệu cần lần tới đầu vào, không phải kết quả để diễn giải. Không dùng nó làm căn cứ thiết kế trước khi lần.
13. Điểm cuối khớp số công bố, hay "chạy không lỗi", chưa chứng minh thành phần chạy đúng. Kiểm trung gian và phép kiểm không cần nhãn.
14. Câu có "mọi", "đều", "không đổi", "trùng" phải nói rõ đại lượng và có lệnh đếm trên đủ đối tượng.
15. Trước khi đề xuất sửa hoặc ghi vào một file dùng chung (code, script, tài liệu), kiểm file đó có bị ghim trong manifest, plan hoặc vân tay job nào không. Nêu rõ thao tác nào làm đổi hash và ảnh hưởng tới đâu.
16. Kiểm tiêu chí so sánh hoặc chấp nhận được khai trước khi xem kết quả. Đổi tiêu chí sau khi xem phải khai là sửa sau.
17. Với lượt chạy, tách lỗi hạ tầng và điều phối (tiến trình, nguồn điện, kết nối, giới hạn thời gian) khỏi lỗi phương pháp; lỗi hạ tầng không được ghi thành kết quả khoa học.
18. Phản biện một kế hoạch thì kiểm cả đường thực thi thật: code có cho phép làm đúng như kế hoạch nói không (guard, thư mục, trạng thái đã khóa). Không chỉ kiểm lập luận trên giấy.
19. Mỗi phần ghi "chưa xác định", "chưa phân xử", "chưa biết" hoặc OPEN phải kèm giải thích: vì sao chưa xác định được (thiếu dữ kiện gì, hay dữ liệu đã lưu không tách được các giải thích); các giải thích khả thi còn lại; bằng chứng hoặc phép phân tích nào phân xử được, trên dữ liệu nào, chi phí; kết luận nào phụ thuộc. Không dừng ở một câu "chưa xác định".
20. Mỗi phần chờ Minh quyết phải kèm đề xuất của agent trong chính lượt đó: chọn gì, vì sao, mặt trái, phương án khác đã xét. Prompt bàn giao yêu cầu agent đối phương phản biện các đề xuất ấy. Đề xuất không thay quyết định của Minh.

Không báo: chính tả, văn phong, đề xuất thêm quy trình, thêm phép kiểm "cho chắc".
Nếu không có lỗi đáng kể, nói thẳng là không có. Không cần tìm cho đủ số lượng.

Mỗi điểm: CHẶN hoặc KHÔNG CHẶN; chặn kết luận/quyết định nào; ở đâu; sai gì;
bằng chứng (trích dẫn, số, phản ví dụ, lệnh đã chạy); hậu quả; đề xuất sửa tối thiểu hoặc bằng chứng còn thiếu.
Tiếng Việt, câu ngắn.

Cuối lượt báo:
1. Đã làm gì.
2. File đã thay đổi, hoặc không sửa file nào.
3. Kiểm đã chạy và kết quả.
4. Bất đồng có bằng chứng, câu hỏi mở, phần thiếu và quyết định bị ảnh hưởng; điều cần Minh quyết.

Đề xuất tiếp tục hoặc dừng phản biện, kèm lý do. Nếu không còn phản đối chưa xử lý ảnh hưởng tính đúng, phạm vi kết luận hoặc quyết định đang xin duyệt, đề xuất dừng; không che bất đồng bên kia còn giữ. Có thể thống nhất giới hạn khi thiếu bằng chứng; kết luận phụ thuộc vẫn OPEN. Minh quyết cuối. Hai agent đồng ý không thay bằng chứng khoa học; dừng phản biện không tự duyệt SPEC, đóng task hoặc mở test.

Sau đó soạn prompt bàn giao cho agent đối phương: chép nguyên văn Prompt chung + đúng Khối công đoạn + Khối cổng hiện có trong docs/review-prompt.md, chỉ điền thông tin trung tính. Giữ vai trò; người làm nhận prompt đáp phản biện, người phản biện nhận prompt kiểm độc lập. Vẫn soạn khi đề xuất dừng để Minh chọn gửi hay dừng; không tự gửi.

Công đoạn: soát kết quả.
Kiểm trên đầu ra thật, code và dữ liệu được phép; không tin tóm tắt LOG. Đối chiếu tiêu chí xong với phần mục tiêu nguồn và mức căn cứ cho bước tiếp theo; chạy lại phần rẻ khi trong quyền được duyệt.
Phân biệt hoàn thành task mô tả, xác nhận cơ chế và đủ căn cứ chọn/đánh giá thiết kế. Giới hạn đã khai không tự miễn phép kiểm cần thiết còn làm được.
Chỉ ghi bản phản biện lượt được Minh cho phép theo tasks/_MAU/REVIEW.md, hoặc trả lời trong chat. Giữ bản cũ; không sửa kết quả thay người làm.

Yêu cầu riêng của Minh (nguyên văn, 28/11/2026): "tôi muốn có sự thuận tiện nhất có thể, dễ dàng return, back, move mà tối thiểu hóa việc sửa, tính đúng đắn vẫn ưu tiên trên hết"; và "giờ tôi cần 1 nơi sạch đẹp để demo, tạm demo trên oracle".

Không dùng subagent (Minh dặn ngày 24/11).
```
- 29/11 — Codex CLI chạy prompt trên 17:18:42Z–17:39:06Z, chỉ ghi `REVIEW.md` (R1–R6 CHẶN, R7–R8 KHÔNG CHẶN; so `git status` 4 repo). **Lệch §5.7:** đọc kết luận rồi kiểm. Kiểm: README §3 dòng 52 thiếu `git` trước `checkout` (R3); `git ls-tree 94bb11e observability/alert-receiver` chỉ có `bo_nhan.py`, `compose.yaml` (R5); `name-map` không có `T072-i1-1`, `T072-bieu-thuc-1`, `T068_GAY_LOI_DO_THI`, `t063` (R7); `khai-truoc-e5.json` có 0 chuỗi `t072-` (R7, câu "tiêu chí E5 dẫn theo UID" sai). R1–R8 đúng.
- 29/11 — Minh "Duyệt, thử Grafana": ghi phản hồi, sửa R1–R8, thử Grafana cùng digest trên laptop cho R4.
- 29/11 — **Thử Grafana cùng digest (R4)** trên laptop 19:49:40Z: image `grafana/grafana@sha256:488984b7…` (amd64 cùng commit `6f8ce3c693b4…` với obs), `rules.yaml` @`beae4c1`, datasource `prometheus` trỏ địa chỉ không tồn tại, bộ nhận `bo-nhan-nhe` trên mạng tạm. `DatasourceError` tới sau ~65 s; 12 cảnh báo đủ 11 luật, đều có `t072_uid`; `incidents.ma_luat` trả UID gốc cả 12, `BoGom.lop` = `quan-sat`; provisioning alerting không lỗi. Bằng chứng: `results/T-077/thu-grafana/` (webhook.jsonl, ds.yaml, log chọn lọc). Đã dọn: 0 container, xóa mạng tạm. → giữ `title` mới.
- 29/11 — **Sửa R1–R8:**
  - R1–R3: `results/T-077/README.md` §3 bản 2 (bật song song, chuyển đích bằng restart Grafana, dừng bộ cũ bằng compose cũ lấy từ `git show c1da15f`, Test integration bắt buộc sau khi dừng bộ cũ, lệnh `git -C` đúng SHA và kiểm HEAD, kiểm rảnh gồm `chuoi_tai`/k6), §4 hoàn tác theo ba điểm dừng.
  - R4: §1 README thêm phép thử; lab `docs/name-map.md`, README luật dẫn bằng chứng.
  - R5, R6: runbook D2, D3, hàng "Gốc lab" §3 ghim commit cuối T-077 (không dùng `94bb11e`); đường giữ cấu hình phải làm nốt C2–C4 trước A1; A2 lưu bản sao hai chỉ mục lần đầu và so cả file ca đã công bố; B12 ghi đường dẫn + sha256 file G1 của ca mới.
  - R7: lab `docs/name-map.md` thêm 7 dòng giữ (`T072-i1-1`, `T072-bieu-thuc-1`, `t073-b`, `t063`, `T068_GAY_LOI_DO_THI`, `g1_export.py`, chú thích `test-environment/`); bỏ câu "tiêu chí E5 dẫn theo UID" ở name-map và README luật.
  - R8 **đính chính** mục 29/11 ở trên: `rca/online/README.md` **nằm trong** Phạm vi ghi; chỉ `observability/grafana/provisioning/alerting/README.md` ngoài danh sách (đã sửa trước, báo sau). Chờ Minh xác nhận đưa file này vào phạm vi.
  - Lab: `docs/name-map.md`, README luật sửa trong cây làm việc trên `beae4c1`, **chưa commit**.
  - **Chờ Minh:** xác nhận R8; commit lab local; chạy Codex lượt 2 (prompt dưới; cập nhật SHA sau commit).
  - Lệnh cuối: điền bảng phản hồi `REVIEW.md`.

Prompt cho Codex kiểm lại phản hồi và bản sửa (lượt 2; bản dùng nếu chưa commit lab):

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-077, tasks/T-077-don-lab-truoc-demo/ (SPEC.md, Minh duyệt kế hoạch 29/11). Đầu ra cần soát: thay đổi repo lab (đổi tên bộ nhận, tách compose, tiêu đề luật, name-map, README), results/T-077/README.md (bảng tên, kiểm laptop, lệnh triển khai và hoàn tác trên obs/app/tải), bước A2 và tên mới trong results/T-076/exp-app/runbook-online.md; kèm các sửa lab T-070 REVIEW-7 (commit d04d58f) sẽ triển khai cùng lần.
- Công đoạn: kiểm lại phản hồi của người làm và bản sửa cho REVIEW.md của T-077 (R1–R8). Minh duyệt ghi phản hồi, sửa R1–R8 và thử Grafana cùng digest trên laptop ngày 29/11. Sửa lab (name-map, README luật) nằm trong cây làm việc trên beae4c1, chưa commit; sửa RCA: results/T-077/README.md §1–§4, results/T-077/thu-grafana/, results/T-076/exp-app/runbook-online.md (D2, D3, §3, A2, B12, đường giữ cấu hình).
- Gói/cổng: P9/P10, vận hành phục vụ demo, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-077-don-lab-truoc-demo/{SPEC.md,LOG.md}; results/T-077/README.md; tasks/T-070-dieu-phoi-giai-doan-2/{SPEC.md,LOG.md,REVIEW-7.md}; tasks/T-076-pr17-otel-may-84/LOG.md (mục 28/11 "Kê đồ sót"); results/T-076/exp-app/runbook-online.md; results/T-073/khai-truoc-e5.json; DT18, hướng dẫn của cô, MRP P9/P10.
- Phản biện và phản hồi trước: tasks/T-077-don-lab-truoc-demo/REVIEW.md (bảng phản hồi ở cuối); tasks/T-070-dieu-phoi-giai-doan-2/REVIEW.md … REVIEW-7.md.
- Code và kết quả liên quan: repo lab D:/Project/flashticket-rca-lab @beae4c1 (local, chưa push; máy obs, app, tải ở c1da15f); thay đổi T-077 là commit cuối (git show beae4c1); git diff c1da15f beae4c1 là toàn bộ phần sẽ triển khai (các commit chưa push: 94bb11e, da9c843, 552f69e, d04d58f, 3579464, beae4c1), git show d04d58f; mã Grafana v13.3.0 (pkg/services/ngalert/state/cache.go, compat.go) cho căn cứ đổi title; phép thử bộ nhớ ở C:/Users/84583/AppData/Local/Temp/claude/5926e3c52aa473a7/3bf8996c-27dc-496d-a74a-950b54233485/scratchpad/codex/test_t070_r6.py và test_t070_r7.py (chạy từ gốc repo lab bằng py -3 -B, không gọi máy). Được đọc máy obs bằng bash results/T-070/kiem-ke/tho/lenh/ssh.sh obs, script qua stdin, chỉ lệnh đọc. Không vào máy 84.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ ghi tasks/T-077-don-lab-truoc-demo/REVIEW-2.md (chưa có; theo mẫu tasks/_MAU/REVIEW.md). Không sửa file nào khác.

Không sửa ngoài phạm vi trên, không commit. Chưa có quyền ghi rõ ràng thì chỉ đọc và trả lời trong chat. Giữ các bản lượt cũ. Không đọc dữ liệu khóa hoặc chạy thực nghiệm ngoài quyền được duyệt.

Đọc nguồn và đầu ra gốc trước khi đọc kết luận các lượt phản biện/phản hồi. Lập nhận xét độc lập trước, không lấy tóm tắt trong LOG thay bằng chứng trên file thật.
Nguồn đối chiếu: docs/STATE.md, SPEC và LOG nếu có; phần trực tiếp chi phối trong docs/MRP.md, docs/WHY.md, docs/DECISIONS.md, docs/LESSONS.md.
Nguồn đề tài: docs/reference/sources/DT18-de-tai-va-nhiem-vu.md và docs/reference/sources/advisor-2026-09-23.md.

Nhiệm vụ: tìm lỗi ảnh hưởng tới (1) tính đúng của lập luận, phương pháp hoặc kết quả,
hoặc (2) độ khớp với DT18 và hướng dẫn của cô.
Kiểm cụ thể: đầu ra có đạt "Tiêu chí xong" trong SPEC không; có ghi ra ngoài "Phạm vi ghi" không;
số trong văn bản có khớp file kết quả không (chạy lại nếu rẻ và được phép); có nhãn nào lọt vào phương pháp không;
có lựa chọn nào thiếu lý do trong docs/WHY.md không; có lặp sai lầm nào trong docs/LESSONS.md không.

Bổ sung yêu cầu phản biện:
1. Phân biệt yêu cầu của DT18/cô, quyết định của Minh, đề xuất và ứng viên. Đối chiếu các câu “chọn”, “sẽ”, “dùng để” với thời điểm bằng chứng phải có. Tìm trường hợp kế hoạch nói chọn sau thực nghiệm nhưng đã cam kết cơ chế trước đó.
2. Kiểm lập luận trong WHY, không chỉ kiểm có mục “tại sao”. Tìm phương án đối lập giả và kết luận mạnh hơn bằng chứng. Khi nêu lỗi, xét cả đoạn có thể phản bác finding đó.
3. Khi tính đúng phụ thuộc vào phương pháp hoặc benchmark được dẫn, đọc bài/code chính thức ở revision liên quan. Lần theo phần chọn đầu vào, tiền xử lý, dùng nhãn, xử lý ngoại lệ và lưu kết quả. Không mặc định code chính thức hoặc bản mới nhất cho kết quả hợp lệ.
4. Lần theo thông tin đồ thị và nhãn từ đầu vào → đặc trưng → điểm bất thường → tập ứng viên → xếp hạng. Với đối chứng “không đồ thị”, xác định thông tin cấu trúc còn lại và phạm vi kết luận phép so sánh thực sự hỗ trợ.
5. Phân biệt lỗi đã xảy ra, mâu thuẫn thiết kế và nguy cơ chưa kiểm. Không biến OPEN thành lỗi chỉ vì chưa hoàn thành công việc thuộc gói sau. Không yêu cầu làm xong P4 ngay tại G0.
6. Mỗi finding ghi rõ bước chịu ảnh hưởng, bằng chứng, hậu quả và sửa tối thiểu. Không tìm cho đủ số lượng. Không đề xuất thêm quy trình, cổng hoặc phép kiểm “cho chắc”. Không chạy thực nghiệm mới hay mở dữ liệu khóa ngoài phạm vi được phép.
7. Kiểm cả đạt SPEC và đạt phần mục tiêu nguồn. Nếu chỉ đạt một phần, nêu phần thiếu và quyết định phụ thuộc. Không dùng “chưa kiểm” làm căn cứ đã xác nhận hoặc “ngoài SPEC” để bỏ nghĩa vụ nghiên cứu. Không ép một nguyên nhân vào chỗ chưa biết.
8. Với nhận định quan trọng, hỏi còn nguyên nhân khả thi nào khác giải thích kết quả và bằng chứng có phân xử được không. Trước khi dùng đầu ra cũ, kiểm hash theo manifest phù hợp; lệch thì dừng phần phụ thuộc và báo Minh. Số làm bằng chứng phải có đường dẫn và con trỏ JSON hoặc lệnh đã chạy kèm kết quả.
9. Kiểm tuân thủ quy trình bằng việc thực tế: vai trò, quyền ghi và duyệt phạm vi; nguồn quyết định; tự kiểm; LOG/STATE/bàn giao theo nghĩa vụ của vai trò; tự đổi mục tiêu/tiêu chí/thiết kế; đề nghị chuyển bước khi thiếu căn cứ. Áp dụng luật và quyền có hiệu lực ở thời điểm việc được làm, không tự mở lại task đã đóng. Chỉ báo vi phạm có bằng chứng và ảnh hưởng cụ thể, không chỉ xác nhận đã đọc AGENTS.
10. Sau tự soát, kiểm từng điểm và phản hồi các lượt trước: đúng / đúng một phần / sai / chưa kiểm được, với bằng chứng riêng. Không mặc nhiên đồng ý với bên nào. Nêu phạm vi lỗi rộng/hẹp hơn hoặc mặt trái của đề xuất sửa.
11. Rà cả phần không được nêu trong LOG, báo cáo hay phản biện trước. Với mỗi bước dữ liệu đi qua (đọc → chuyển đổi → tính → chấm), hỏi quy ước của dữ liệu nguồn (giá trị đặc biệt, đơn vị, gốc, alias, rỗng) có được xử lý đúng không. Không coi phần không ai nêu là đã đúng.
12. Một trạng thái xảy ra đồng loạt (100% lỗi, 100% không hỗ trợ, toàn hòa, toàn rỗng) là dấu hiệu cần lần tới đầu vào, không phải kết quả để diễn giải. Không dùng nó làm căn cứ thiết kế trước khi lần.
13. Điểm cuối khớp số công bố, hay "chạy không lỗi", chưa chứng minh thành phần chạy đúng. Kiểm trung gian và phép kiểm không cần nhãn.
14. Câu có "mọi", "đều", "không đổi", "trùng" phải nói rõ đại lượng và có lệnh đếm trên đủ đối tượng.
15. Trước khi đề xuất sửa hoặc ghi vào một file dùng chung (code, script, tài liệu), kiểm file đó có bị ghim trong manifest, plan hoặc vân tay job nào không. Nêu rõ thao tác nào làm đổi hash và ảnh hưởng tới đâu.
16. Kiểm tiêu chí so sánh hoặc chấp nhận được khai trước khi xem kết quả. Đổi tiêu chí sau khi xem phải khai là sửa sau.
17. Với lượt chạy, tách lỗi hạ tầng và điều phối (tiến trình, nguồn điện, kết nối, giới hạn thời gian) khỏi lỗi phương pháp; lỗi hạ tầng không được ghi thành kết quả khoa học.
18. Phản biện một kế hoạch thì kiểm cả đường thực thi thật: code có cho phép làm đúng như kế hoạch nói không (guard, thư mục, trạng thái đã khóa). Không chỉ kiểm lập luận trên giấy.
19. Mỗi phần ghi "chưa xác định", "chưa phân xử", "chưa biết" hoặc OPEN phải kèm giải thích: vì sao chưa xác định được (thiếu dữ kiện gì, hay dữ liệu đã lưu không tách được các giải thích); các giải thích khả thi còn lại; bằng chứng hoặc phép phân tích nào phân xử được, trên dữ liệu nào, chi phí; kết luận nào phụ thuộc. Không dừng ở một câu "chưa xác định".
20. Mỗi phần chờ Minh quyết phải kèm đề xuất của agent trong chính lượt đó: chọn gì, vì sao, mặt trái, phương án khác đã xét. Prompt bàn giao yêu cầu agent đối phương phản biện các đề xuất ấy. Đề xuất không thay quyết định của Minh.

Không báo: chính tả, văn phong, đề xuất thêm quy trình, thêm phép kiểm "cho chắc".
Nếu không có lỗi đáng kể, nói thẳng là không có. Không cần tìm cho đủ số lượng.

Mỗi điểm: CHẶN hoặc KHÔNG CHẶN; chặn kết luận/quyết định nào; ở đâu; sai gì;
bằng chứng (trích dẫn, số, phản ví dụ, lệnh đã chạy); hậu quả; đề xuất sửa tối thiểu hoặc bằng chứng còn thiếu.
Tiếng Việt, câu ngắn.

Cuối lượt báo:
1. Đã làm gì.
2. File đã thay đổi, hoặc không sửa file nào.
3. Kiểm đã chạy và kết quả.
4. Bất đồng có bằng chứng, câu hỏi mở, phần thiếu và quyết định bị ảnh hưởng; điều cần Minh quyết.

Đề xuất tiếp tục hoặc dừng phản biện, kèm lý do. Nếu không còn phản đối chưa xử lý ảnh hưởng tính đúng, phạm vi kết luận hoặc quyết định đang xin duyệt, đề xuất dừng; không che bất đồng bên kia còn giữ. Có thể thống nhất giới hạn khi thiếu bằng chứng; kết luận phụ thuộc vẫn OPEN. Minh quyết cuối. Hai agent đồng ý không thay bằng chứng khoa học; dừng phản biện không tự duyệt SPEC, đóng task hoặc mở test.

Sau đó soạn prompt bàn giao cho agent đối phương: chép nguyên văn Prompt chung + đúng Khối công đoạn + Khối cổng hiện có trong docs/review-prompt.md, chỉ điền thông tin trung tính. Giữ vai trò; người làm nhận prompt đáp phản biện, người phản biện nhận prompt kiểm độc lập. Vẫn soạn khi đề xuất dừng để Minh chọn gửi hay dừng; không tự gửi.

Công đoạn: người phản biện kiểm lại phản hồi và sửa.
Tự soát yêu cầu và đầu ra gốc trước; sau đó đọc phản biện, phản hồi và các thay đổi được duyệt. Kiểm cả ý kiến phản bác reviewer; không mặc định phản hồi hoặc bản sửa đúng.
Đối chiếu từng điểm với bằng chứng hiện tại, quyền sửa và hậu quả. Có điểm đúng nhưng chưa được Minh duyệt sửa thì ghi đúng trạng thái; không tự coi đã xử lý hoặc ép người làm sửa.
Chỉ ghi bản phản biện lượt mới được Minh cho phép theo tasks/_MAU/REVIEW.md, hoặc trả lời trong chat. Giữ lịch sử, không ghi LOG/STATE hay sửa thay người làm. Nêu bất đồng còn lại và soạn prompt để người làm đáp.

Yêu cầu riêng của Minh (nguyên văn, 28/11/2026): "tôi muốn có sự thuận tiện nhất có thể, dễ dàng return, back, move mà tối thiểu hóa việc sửa, tính đúng đắn vẫn ưu tiên trên hết"; và "giờ tôi cần 1 nơi sạch đẹp để demo, tạm demo trên oracle".

Không dùng subagent (Minh dặn ngày 24/11).
```
- 29/11 — Minh "Duyệt, chạy Codex": đưa `observability/grafana/provisioning/alerting/README.md` vào Phạm vi ghi (R8); lab commit local `ba1e4cb` (name-map, README luật), cây lab sạch. Prompt lượt 2 **bản dùng** (đổi thông tin revision sang `ba1e4cb`):

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-077, tasks/T-077-don-lab-truoc-demo/ (SPEC.md, Minh duyệt kế hoạch 29/11). Đầu ra cần soát: thay đổi repo lab (đổi tên bộ nhận, tách compose, tiêu đề luật, name-map, README), results/T-077/README.md (bảng tên, kiểm laptop, lệnh triển khai và hoàn tác trên obs/app/tải), bước A2 và tên mới trong results/T-076/exp-app/runbook-online.md; kèm các sửa lab T-070 REVIEW-7 (commit d04d58f) sẽ triển khai cùng lần.
- Công đoạn: kiểm lại phản hồi của người làm và bản sửa cho REVIEW.md của T-077 (R1–R8). Minh duyệt ghi phản hồi, sửa R1–R8 và thử Grafana cùng digest trên laptop ngày 29/11. Sửa lab (name-map, README luật) là commit local ba1e4cb trên beae4c1, chưa push; sửa RCA: results/T-077/README.md §1–§4, results/T-077/thu-grafana/, results/T-076/exp-app/runbook-online.md (D2, D3, §3, A2, B12, đường giữ cấu hình).
- Gói/cổng: P9/P10, vận hành phục vụ demo, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-077-don-lab-truoc-demo/{SPEC.md,LOG.md}; results/T-077/README.md; tasks/T-070-dieu-phoi-giai-doan-2/{SPEC.md,LOG.md,REVIEW-7.md}; tasks/T-076-pr17-otel-may-84/LOG.md (mục 28/11 "Kê đồ sót"); results/T-076/exp-app/runbook-online.md; results/T-073/khai-truoc-e5.json; DT18, hướng dẫn của cô, MRP P9/P10.
- Phản biện và phản hồi trước: tasks/T-077-don-lab-truoc-demo/REVIEW.md (bảng phản hồi ở cuối); tasks/T-070-dieu-phoi-giai-doan-2/REVIEW.md … REVIEW-7.md.
- Code và kết quả liên quan: repo lab D:/Project/flashticket-rca-lab @ba1e4cb (local, chưa push; máy obs, app, tải ở c1da15f); sửa lượt này là git show ba1e4cb (lab) cộng thay đổi repo RCA; git diff c1da15f ba1e4cb là toàn bộ phần sẽ triển khai (các commit chưa push: 94bb11e, da9c843, 552f69e, d04d58f, 3579464, beae4c1, ba1e4cb), git show d04d58f; mã Grafana v13.3.0 (pkg/services/ngalert/state/cache.go, compat.go) cho căn cứ đổi title; phép thử bộ nhớ ở C:/Users/84583/AppData/Local/Temp/claude/5926e3c52aa473a7/3bf8996c-27dc-496d-a74a-950b54233485/scratchpad/codex/test_t070_r6.py và test_t070_r7.py (chạy từ gốc repo lab bằng py -3 -B, không gọi máy). Được đọc máy obs bằng bash results/T-070/kiem-ke/tho/lenh/ssh.sh obs, script qua stdin, chỉ lệnh đọc. Không vào máy 84.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ ghi tasks/T-077-don-lab-truoc-demo/REVIEW-2.md (chưa có; theo mẫu tasks/_MAU/REVIEW.md). Không sửa file nào khác.

Không sửa ngoài phạm vi trên, không commit. Chưa có quyền ghi rõ ràng thì chỉ đọc và trả lời trong chat. Giữ các bản lượt cũ. Không đọc dữ liệu khóa hoặc chạy thực nghiệm ngoài quyền được duyệt.

Đọc nguồn và đầu ra gốc trước khi đọc kết luận các lượt phản biện/phản hồi. Lập nhận xét độc lập trước, không lấy tóm tắt trong LOG thay bằng chứng trên file thật.
Nguồn đối chiếu: docs/STATE.md, SPEC và LOG nếu có; phần trực tiếp chi phối trong docs/MRP.md, docs/WHY.md, docs/DECISIONS.md, docs/LESSONS.md.
Nguồn đề tài: docs/reference/sources/DT18-de-tai-va-nhiem-vu.md và docs/reference/sources/advisor-2026-09-23.md.

Nhiệm vụ: tìm lỗi ảnh hưởng tới (1) tính đúng của lập luận, phương pháp hoặc kết quả,
hoặc (2) độ khớp với DT18 và hướng dẫn của cô.
Kiểm cụ thể: đầu ra có đạt "Tiêu chí xong" trong SPEC không; có ghi ra ngoài "Phạm vi ghi" không;
số trong văn bản có khớp file kết quả không (chạy lại nếu rẻ và được phép); có nhãn nào lọt vào phương pháp không;
có lựa chọn nào thiếu lý do trong docs/WHY.md không; có lặp sai lầm nào trong docs/LESSONS.md không.

Bổ sung yêu cầu phản biện:
1. Phân biệt yêu cầu của DT18/cô, quyết định của Minh, đề xuất và ứng viên. Đối chiếu các câu “chọn”, “sẽ”, “dùng để” với thời điểm bằng chứng phải có. Tìm trường hợp kế hoạch nói chọn sau thực nghiệm nhưng đã cam kết cơ chế trước đó.
2. Kiểm lập luận trong WHY, không chỉ kiểm có mục “tại sao”. Tìm phương án đối lập giả và kết luận mạnh hơn bằng chứng. Khi nêu lỗi, xét cả đoạn có thể phản bác finding đó.
3. Khi tính đúng phụ thuộc vào phương pháp hoặc benchmark được dẫn, đọc bài/code chính thức ở revision liên quan. Lần theo phần chọn đầu vào, tiền xử lý, dùng nhãn, xử lý ngoại lệ và lưu kết quả. Không mặc định code chính thức hoặc bản mới nhất cho kết quả hợp lệ.
4. Lần theo thông tin đồ thị và nhãn từ đầu vào → đặc trưng → điểm bất thường → tập ứng viên → xếp hạng. Với đối chứng “không đồ thị”, xác định thông tin cấu trúc còn lại và phạm vi kết luận phép so sánh thực sự hỗ trợ.
5. Phân biệt lỗi đã xảy ra, mâu thuẫn thiết kế và nguy cơ chưa kiểm. Không biến OPEN thành lỗi chỉ vì chưa hoàn thành công việc thuộc gói sau. Không yêu cầu làm xong P4 ngay tại G0.
6. Mỗi finding ghi rõ bước chịu ảnh hưởng, bằng chứng, hậu quả và sửa tối thiểu. Không tìm cho đủ số lượng. Không đề xuất thêm quy trình, cổng hoặc phép kiểm “cho chắc”. Không chạy thực nghiệm mới hay mở dữ liệu khóa ngoài phạm vi được phép.
7. Kiểm cả đạt SPEC và đạt phần mục tiêu nguồn. Nếu chỉ đạt một phần, nêu phần thiếu và quyết định phụ thuộc. Không dùng “chưa kiểm” làm căn cứ đã xác nhận hoặc “ngoài SPEC” để bỏ nghĩa vụ nghiên cứu. Không ép một nguyên nhân vào chỗ chưa biết.
8. Với nhận định quan trọng, hỏi còn nguyên nhân khả thi nào khác giải thích kết quả và bằng chứng có phân xử được không. Trước khi dùng đầu ra cũ, kiểm hash theo manifest phù hợp; lệch thì dừng phần phụ thuộc và báo Minh. Số làm bằng chứng phải có đường dẫn và con trỏ JSON hoặc lệnh đã chạy kèm kết quả.
9. Kiểm tuân thủ quy trình bằng việc thực tế: vai trò, quyền ghi và duyệt phạm vi; nguồn quyết định; tự kiểm; LOG/STATE/bàn giao theo nghĩa vụ của vai trò; tự đổi mục tiêu/tiêu chí/thiết kế; đề nghị chuyển bước khi thiếu căn cứ. Áp dụng luật và quyền có hiệu lực ở thời điểm việc được làm, không tự mở lại task đã đóng. Chỉ báo vi phạm có bằng chứng và ảnh hưởng cụ thể, không chỉ xác nhận đã đọc AGENTS.
10. Sau tự soát, kiểm từng điểm và phản hồi các lượt trước: đúng / đúng một phần / sai / chưa kiểm được, với bằng chứng riêng. Không mặc nhiên đồng ý với bên nào. Nêu phạm vi lỗi rộng/hẹp hơn hoặc mặt trái của đề xuất sửa.
11. Rà cả phần không được nêu trong LOG, báo cáo hay phản biện trước. Với mỗi bước dữ liệu đi qua (đọc → chuyển đổi → tính → chấm), hỏi quy ước của dữ liệu nguồn (giá trị đặc biệt, đơn vị, gốc, alias, rỗng) có được xử lý đúng không. Không coi phần không ai nêu là đã đúng.
12. Một trạng thái xảy ra đồng loạt (100% lỗi, 100% không hỗ trợ, toàn hòa, toàn rỗng) là dấu hiệu cần lần tới đầu vào, không phải kết quả để diễn giải. Không dùng nó làm căn cứ thiết kế trước khi lần.
13. Điểm cuối khớp số công bố, hay "chạy không lỗi", chưa chứng minh thành phần chạy đúng. Kiểm trung gian và phép kiểm không cần nhãn.
14. Câu có "mọi", "đều", "không đổi", "trùng" phải nói rõ đại lượng và có lệnh đếm trên đủ đối tượng.
15. Trước khi đề xuất sửa hoặc ghi vào một file dùng chung (code, script, tài liệu), kiểm file đó có bị ghim trong manifest, plan hoặc vân tay job nào không. Nêu rõ thao tác nào làm đổi hash và ảnh hưởng tới đâu.
16. Kiểm tiêu chí so sánh hoặc chấp nhận được khai trước khi xem kết quả. Đổi tiêu chí sau khi xem phải khai là sửa sau.
17. Với lượt chạy, tách lỗi hạ tầng và điều phối (tiến trình, nguồn điện, kết nối, giới hạn thời gian) khỏi lỗi phương pháp; lỗi hạ tầng không được ghi thành kết quả khoa học.
18. Phản biện một kế hoạch thì kiểm cả đường thực thi thật: code có cho phép làm đúng như kế hoạch nói không (guard, thư mục, trạng thái đã khóa). Không chỉ kiểm lập luận trên giấy.
19. Mỗi phần ghi "chưa xác định", "chưa phân xử", "chưa biết" hoặc OPEN phải kèm giải thích: vì sao chưa xác định được (thiếu dữ kiện gì, hay dữ liệu đã lưu không tách được các giải thích); các giải thích khả thi còn lại; bằng chứng hoặc phép phân tích nào phân xử được, trên dữ liệu nào, chi phí; kết luận nào phụ thuộc. Không dừng ở một câu "chưa xác định".
20. Mỗi phần chờ Minh quyết phải kèm đề xuất của agent trong chính lượt đó: chọn gì, vì sao, mặt trái, phương án khác đã xét. Prompt bàn giao yêu cầu agent đối phương phản biện các đề xuất ấy. Đề xuất không thay quyết định của Minh.

Không báo: chính tả, văn phong, đề xuất thêm quy trình, thêm phép kiểm "cho chắc".
Nếu không có lỗi đáng kể, nói thẳng là không có. Không cần tìm cho đủ số lượng.

Mỗi điểm: CHẶN hoặc KHÔNG CHẶN; chặn kết luận/quyết định nào; ở đâu; sai gì;
bằng chứng (trích dẫn, số, phản ví dụ, lệnh đã chạy); hậu quả; đề xuất sửa tối thiểu hoặc bằng chứng còn thiếu.
Tiếng Việt, câu ngắn.

Cuối lượt báo:
1. Đã làm gì.
2. File đã thay đổi, hoặc không sửa file nào.
3. Kiểm đã chạy và kết quả.
4. Bất đồng có bằng chứng, câu hỏi mở, phần thiếu và quyết định bị ảnh hưởng; điều cần Minh quyết.

Đề xuất tiếp tục hoặc dừng phản biện, kèm lý do. Nếu không còn phản đối chưa xử lý ảnh hưởng tính đúng, phạm vi kết luận hoặc quyết định đang xin duyệt, đề xuất dừng; không che bất đồng bên kia còn giữ. Có thể thống nhất giới hạn khi thiếu bằng chứng; kết luận phụ thuộc vẫn OPEN. Minh quyết cuối. Hai agent đồng ý không thay bằng chứng khoa học; dừng phản biện không tự duyệt SPEC, đóng task hoặc mở test.

Sau đó soạn prompt bàn giao cho agent đối phương: chép nguyên văn Prompt chung + đúng Khối công đoạn + Khối cổng hiện có trong docs/review-prompt.md, chỉ điền thông tin trung tính. Giữ vai trò; người làm nhận prompt đáp phản biện, người phản biện nhận prompt kiểm độc lập. Vẫn soạn khi đề xuất dừng để Minh chọn gửi hay dừng; không tự gửi.

Công đoạn: người phản biện kiểm lại phản hồi và sửa.
Tự soát yêu cầu và đầu ra gốc trước; sau đó đọc phản biện, phản hồi và các thay đổi được duyệt. Kiểm cả ý kiến phản bác reviewer; không mặc định phản hồi hoặc bản sửa đúng.
Đối chiếu từng điểm với bằng chứng hiện tại, quyền sửa và hậu quả. Có điểm đúng nhưng chưa được Minh duyệt sửa thì ghi đúng trạng thái; không tự coi đã xử lý hoặc ép người làm sửa.
Chỉ ghi bản phản biện lượt mới được Minh cho phép theo tasks/_MAU/REVIEW.md, hoặc trả lời trong chat. Giữ lịch sử, không ghi LOG/STATE hay sửa thay người làm. Nêu bất đồng còn lại và soạn prompt để người làm đáp.

Yêu cầu riêng của Minh (nguyên văn, 28/11/2026): "tôi muốn có sự thuận tiện nhất có thể, dễ dàng return, back, move mà tối thiểu hóa việc sửa, tính đúng đắn vẫn ưu tiên trên hết"; và "giờ tôi cần 1 nơi sạch đẹp để demo, tạm demo trên oracle".

Không dùng subagent (Minh dặn ngày 24/11).
```
- 29/11 — Codex lượt 2 22:06:34Z–22:12:26Z **hỏng**: hết usage (thử lại sau 05:18 giờ VN), không ghi file (so `git status` 4 repo). Thread `01a22432-23b0-7992-a4b8-d77cbee3af21` để chạy tiếp (`codex exec resume`).
- 29/11 — Minh "Chạy tiếp sau 05:18": `codex exec resume 01a22432…` 22:21:31Z–22:25:33Z, chỉ ghi `REVIEW-2.md` (N1–N5, đều CHẶN; giữ 11 title mới và sửa mã T-070). **Lệch §5.7:** đọc kết luận rồi kiểm. Kiểm N4: `g1_b.py:195–201` không in danh sách file; `sau_v082.py:105–134` ghi 5 nhóm file theo ca. N1–N5 đúng.
- 29/11 — Minh "Duyệt cách tách": sửa N1, N2 ngay (README T-077 §3–§4) để triển khai T-077; N3–N5 (runbook T-076 bước 10) sửa khi chốt runbook trước bước 10, cùng SHA thật và cặp DEMO/HOAN-TAC.
- 29/11 — **Sửa N1, N2:** `results/T-077/README.md` §3 bản 3 (bước 0 kiểm HEAD + cây sạch cả ba máy, ghi đích lui từng máy; bước 7 Minh xác nhận URL `bo-nhan-nhe` + Test khi hai bộ còn chạy, rồi bước 8 dừng bộ cũ, bước 9 Test lại; bước 11 xử lý máy lỗi; k6 bằng `docker ps -q`), §4 (b), (c) dựng lại đích cũ + Test trước khi gỡ bộ mới. Điền bảng phản hồi `REVIEW-2.md` (N3–N5 ghi "chưa sửa, theo quyết định tách").
  - **Chờ Minh:** duyệt push lab `ba1e4cb` và triển khai lên 3 máy theo `results/T-077/README.md` §3 bản 3 (Minh cần phiên Grafana cho bước 7, 9); commit repo RCA.
  - Lệnh cuối: kiểm cấu trúc §3–§4 README.
- 29/11 — Minh "Duyệt triển khai". Push lab `c1da15f..ba1e4cb`; RCA `424503a..d6a5d33`. Triển khai theo README §3 bản 3, nhật ký `results/T-077/trien-khai.md`. Bước 0–5 đạt. **Bước 6 lỗi:** Grafana không đọc được `rules.yaml` (quyền 600) — **lỗi của người làm**: `umask 077` ở bước 2 cùng phiên shell với `git checkout` bước 4. Lui theo §4 (b): checkout G trong phiên mới, restart Grafana; Grafana chạy lại 23:44:30Z (gián đoạn ~2,5 phút), provisioning alerting đạt, bộ nhận cũ chạy suốt, không còn file 600. app, máy tải chưa đổi.
  - **Chờ Minh:** bấm Test integration (URL cũ `t072-bo-nhan`) để hoàn tất §4 (b), rồi gỡ `flash-ticket-bo-nhan-nhe`; duyệt sửa quy trình (umask trong subshell, kiểm quyền file sau checkout) và triển khai lại.
- 29/11 — Minh "tôi đã mở sẵn grafana trong app rồi, bạn tự thao tác giúp tôi". Claude dùng trình duyệt của app (Grafana `127.0.0.1:13000`, phiên của Minh): URL integration là đích cũ `http://t072-bo-nhan:9172/t072`; bấm Test lúc 23:48:43Z → `webhook.jsonl` có dòng `TestAlert` 23:48:43.914Z. Gỡ `flash-ticket-bo-nhan-nhe` 23:48:56Z. §4 (b) xong; obs về trạng thái trước triển khai (HEAD `c1da15f`, cây sạch). Nhật ký: `results/T-077/trien-khai.md`.
  - **Chờ Minh:** duyệt sửa hướng dẫn (bản 4: `umask` trong subshell; kiểm quyền file sau checkout) và triển khai lại (lần 2).
- 29/11 — Minh "triển khai" (sau kế hoạch A/B/C): làm phần A — sửa hướng dẫn bản 4 (`umask` trong subshell ở bước 2–3; kiểm quyền file sau checkout ở bước 4) và triển khai lại lần 2; không chạy thêm lượt Codex cho bản 3–4 (đề xuất của người làm, Minh chọn triển khai).
- 29/11 — **Triển khai lần 2 đạt** (00:06–00:09Z; `results/T-077/trien-khai.md` "Lần 2"). Bước 0–11 đạt; kiểm quyền file sau checkout đạt; Grafana chuyển đích không lỗi provisioning; Claude xác nhận URL `bo-nhan-nhe` và bấm Test trên Grafana (trình duyệt trong app, theo lời Minh) khi hai bộ còn chạy và sau khi dừng bộ cũ (dòng `TestAlert` 00:07:54Z, 00:08:55Z); 11 luật hiện tên mới. obs, app, máy tải cùng `ba1e4cb`, cây sạch; không còn container tên `t072`/`t073`, `receiver.env` không còn biến cũ hay đường `/srv/rca-lab`.
  - Năm tiêu chí "sạch" của SPEC: (1) không còn đường dẫn/giữ chỗ/endpoint cũ trên máy và repo — đạt; (2) cây lab sạch, đã push, ba máy cùng commit — đạt; (3) tên người xem thấy đọc được — đạt cho bộ nhận và luật (contact point giữ tên theo quyết định Minh); (4) định danh giữ lại có lý do trong `docs/name-map.md` — đạt (R7); (5) bộ nhận nhẹ không gián đoạn — đạt ở lần 2 (lần 1 Grafana gián đoạn ~2,5 phút do lỗi umask, đã ghi).
  - Còn: N3–N5 sửa trong runbook T-076 trước bước 10; Minh nghiệm thu T-077; commit repo RCA.
  - Lệnh cuối: kiểm cuối trên obs (container, project, `receiver.env`).

# Phản biện T-076 — Runbook RCA trực tuyến bản 4

- **Người phản biện** Codex. **Người làm** Claude. **Ngày** 29/11/2026. Kiểm phản hồi và bản sửa ở P9/P10, ngoài G0–G4. Bản lượt được Minh dành riêng là REVIEW-9.
- **Bản đã kiểm** SPEC 6, runbook bản 3 tại `4ba7e52` và bản 4 trong cây làm việc (Git blob `89c886c0b`). Repo lab dùng các commit `eca2064 → 1bd83dc → a7393bc`. Bản ghim ứng dụng là đầu PR `401a177`.
- **Tự soát độc lập** Đọc yêu cầu nguồn, SPEC, phần bàn giao cuối LOG, runbook, bản ghim, cấu hình và code lab. Đối chiếu E5, Q4, tệp bước 9 và tính hash trước khi kiểm kết luận và bảng đáp của REVIEW-7, T-077 REVIEW/REVIEW-2 và phần liên quan ở REVIEW-11 đến REVIEW-13. Các số dưới đây lấy từ tệp trên laptop. Đường dẫn bắt đầu bằng `buoc-9/` nằm trong `results/T-076/exp-app/`. Đường dẫn mã lab ở `eca2064` trừ khi ghi revision khác.

## Kết luận chung

**Đề xuất Minh giữ cặp commit lab và yêu cầu sửa runbook trước khi duyệt bước 10.** Hai commit đổi và trả đúng nguồn dashboard, có chỉ thị gỡ đúng integration. Bản 4 vẫn có đường chấm nhầm lỗi hạ tầng thành bỏ sót, đường dừng nhầm container và các chỗ chưa đủ để vận hành, bảo toàn bằng chứng theo SPEC. Tiêu chí 4 cần chính lượt diễn tập trên `t076b` và hồ sơ `demo.md`. E5 chứng minh tuyến trên bản cũ.

## Các điểm

### R1. B13 có thể chấm bỏ sót trước khi biết lượt có hợp lệ hay không — CHẶN chấm C6

B9 kiểm **trước** tiêm. B13 và §5 dòng 176 coi B9 đạt + tiêm thành công + không có sự cố trong cửa sổ là “bỏ sót”. B14 sau đó mới đọc trạng thái cuối của k6. Phản ví dụ: đúng container đã chạy ở B9 nhưng chết giữa cửa sổ, hoặc Grafana ngừng đánh giá sau B10. Cả hai đều có thể cho sổ tiêm hợp lệ và thư mục sự cố rỗng. Ngược lại, Grafana có thể đã phát cảnh báo nhưng bộ điều phối đang bận ca nền. `orchestrator.py::vong` đọc spool rồi chạy cả ca đồng bộ. Offset bằng số byte ở B9 cũng có thể giữ nguyên khi bộ đọc đã chết và spool chưa có tin mới. Nhật ký `nhat-ky.jsonl` ghi mốc bắt đầu/kết thúc sự cố. Chi tiết từng bước B11 nằm ở `su-co/<mã>.json#/buoc`.

Quy tắc đã có ở `results/T-073/khai-truoc-e5.json#/ca_nghiem_thu/so_lan` và `results/T-073/bang-o-e5.md` §5, gồm k6 dừng giữa chừng, mất quan sát đúng cửa sổ, dịch vụ dừng do hạ tầng. **Đề xuất** giữ hai giờ giao diện ở B12, chốt B13 sau B14. Khi thiếu ca, đối chiếu đúng ID/giờ chạy và kết quả tải, lịch sử luật, hai bộ nhận, offset/dòng spool và trạng thái điều phối. Với khoảng không có t̂, xét mất quan sát trong [tiêm, tiêm + 600 s). Có cảnh báo trong cửa sổ thì lần tới khâu gom/xử lý/hiển thị và ghi quá N hoặc lỗi theo E5. Khi thiếu dữ liệu để phân xử, giữ kết quả lần đầu cùng phần chưa chấm được. Chỉ lặp theo lý do hạ tầng có chứng cứ. Không coi request lỗi do chính Payment bị pause là k6 hỏng. Chi phí là đọc lại đầu ra của chính lượt, không cần thêm ca.

Một nhánh kết quả cũng cần ghi rõ ở B13: ca mở đúng hạn nhưng `trung_sha=false` thì trượt điều kiện lặp lại của C6. `src/m1_ft/chay_ca.py` tính cờ so hai hash rồi ghi summary và thoát bình thường; file local khớp dòng 115 của `results/T-073/kiem/ban-chup-b0f79a4d-exp-obs.sha256`. `orchestrator.py::ket_thuc` lưu cờ này, nên `xong` vẫn có thể đi cùng `false`. Giữ hai đầu ra và báo cờ trượt; không quy thành lỗi hạ tầng để lặp.

### R2. Nhánh lỗi vẫn có lệnh dừng theo tag sau khi mất xác minh ID — CHẶN xử lý lỗi B8–B9

B8, B9.1 và B14 đã kiểm ID đúng ý N5. Nhưng B9 dòng 135 gộp cả lỗi mục 1 vào lệnh `stop --tag`, còn bảng §5 dòng 173 nói “dừng tải” cho cả B8–B9. Trong `tai_linux.py::stop`, CLI chọn container đang chạy theo **tên**. Hàm không đối chiếu ID lưu từ `start`; tham số `--container-id` được xử lý cho `receive`. Nếu `start` từ chối một tag đã dùng hoặc tên trỏ sang container khác, lệnh dọn theo bảng có thể dừng tải của lượt khác. Đây là hai chỉ dẫn mâu thuẫn, chưa có bằng chứng đã dừng nhầm.

**Đề xuất** cho nhánh thiếu/lệch ID thoát ngay khỏi mọi lệnh điều khiển container theo tag, giữ bằng chứng và vẫn hoàn tác phần Grafana/bộ nhận của chính lượt theo trạng thái đã đạt. Nếu đã xác minh và cần dừng sớm, tác động đúng ID đầy đủ đã lưu, hoặc để lượt có thời hạn tự kết thúc. Hai cách đổi giữa thời gian chờ và thao tác được Minh duyệt. Giữ `receive --container-id` ở B14. Sửa được trong tài liệu.

### R3. Obs chưa có bước nhận hai commit, còn quyền đọc của Grafana phụ thuộc phiên checkout — CHẶN dùng nguyên A4/C2

§3.1 ghi hai commit chỉ có trên laptop, sẽ push sau D4. A4 lập tức checkout DEMO trên obs. Push tới origin không đưa đối tượng Git vào bản sao trên obs. Ngay cả khi checkout thành công, HEAD và cây sạch chưa chứng minh Grafana đọc được các tệp vừa được ghi. Ở `results/T-077/trien-khai.md`, lần 1, bước 4–6, HEAD đúng nhưng shell mang `umask 077`, tệp provisioning thành 600, Grafana lặp khởi động. Lần 2 tách shell ghi env và kiểm quyền trước restart. T-076 cũng tạo env rồi checkout. Đây là lỗi đã xảy ra ở T-077 và nguy cơ ở T-076. Biên nhận đồng bộ D3 lúc 04:56Z chỉ ghi umask của phiên đó.

**Đề xuất** sau khi Minh duyệt push, đưa nhánh đã duyệt vào checkout obs bằng fetch và xác minh **cả hai** đối tượng cùng quan hệ cha trước A2/A3. Ở A4/C2, chỉ restart sau khi checkout thành công, HEAD đúng, status của đúng repo sạch và các tệp dashboard/provisioning được tạo lại đọc được bởi Grafana. Dùng cách đã chạy ở T-077. Nếu thiếu SHA thì dừng khi hệ thống còn ở cấu hình ban đầu. Không cần đồng bộ DEMO lên app/máy tải, tạo commit mới hay thay mode trong Git.

### R4. A1/C3 chưa bảo toàn hiện trạng theo đúng nội dung SPEC mà D4 xin duyệt — CHẶN duyệt phạm vi bằng chứng

SPEC §Phạm vi ghi, dòng 81 yêu cầu lưu JSON trước/sau của contact point và sao lưu dashboard hiện tại. A1 lưu ảnh và hash tệp nguồn D3. C3 kiểm Test và mở một ca dev. B12 lưu phản hồi của **panel danh sách ca**. Các bằng chứng này trả lời đường đang phục vụ có dùng được, nhưng không thay thế bản cấu hình trước/sau và bản sao dashboard đang phục vụ. §3 mô tả đổi cách **ghi** Grafana qua file, dòng 62 nói không dùng API. Chưa trình rõ có thay cả hai đầu ra bằng chứng hay không. Một SHA sạch của laptop không xác nhận UID/URL/provenance của toàn bộ integration đang nạp trên obs.

**Đề xuất** giữ provisioning là đường thay đổi duy nhất. Cho phép đọc và lưu phần cấu hình cần so trước/sau bằng GET hoặc xuất từ giao diện, giữ UID, đích webhook, nguồn dashboard và bản sao dashboard liên quan, loại trường bí mật. E5 đã đọc lại đúng các loại dữ liệu này (`results/T-073/e5/hoan-tac/s5-4-kiem-sau-restart.txt`). Nếu Minh chọn chỉ dùng ảnh và Git, xin duyệt rõ phần thay thế cùng giới hạn khôi phục. Không cần thử nhánh API ghi.

### R5. C1b lấy chính chỉ mục cần kiểm làm danh sách các ca đã công bố — CHẶN xác nhận bảo toàn ở A2 lần sau

C1b là tiến bộ so với B12 bản 3. Nó kê trên đĩa sau C1, bao cả ca nền và ca muộn. Tuy nhiên tập mã chỉ lấy từ chênh lệch `chi-muc-ban.json`. Nếu một ca khác đã hoàn tất G1 trong lượt nhưng bị mất mục ở cả hai chỉ mục trước C1b, ca đó vắng cả trong danh sách kỳ vọng của lần sau. B12 liên kết mã cho ca tiêm, chưa bao ca nền/ca muộn. `g1_b.py::main` ghi hai chỉ mục bằng hai thao tác riêng. Có thể còn file hoặc chỉ mục thứ nhất nếu dừng giữa hai thao tác. `orchestrator.py::xu_ly` và `ket_thuc` đã lưu `ma_ca_m1`, bước `g1` và trạng thái ở OUT của từng sự cố.

**Đề xuất** tại C1b đối chiếu ba tập theo bản V082: ID có bước G1 hoàn tất trong hồ sơ sự cố của lượt, mục mới trong từng chỉ mục, file bất biến có chính ID đó. Ghi riêng xuất dở/lệch và giữ dữ liệu. Lập hai đường file theo **từng service kỳ vọng**, vì glob chỉ thấy file còn tồn tại. Đồ thị thành công có cả `<ca>.json` **và** `<ca>.status.json`; lỗi có thể cũng có cả hai nhưng nội dung đồ thị là chú thích lỗi. Kiểm `service_graph.py::write_graphs/error_graph`. A2 sửa con trỏ từ B12 sang C1b và giữ cả giới hạn đã ghi nếu lần trước thiếu file. Một lần đọc sau khi dừng, ngoài phép đo N.

Phạm vi cũng cần gọi đúng tên. Trong manifest đã kiểm của ca E5, nhóm G1 có 37 tệp `du-lieu`, 2 tệp đồ thị, 3 `nguon-dev3`, 1 `cache-dev3`, 1 `kiem/dev3` (đếm phần đường dẫn sau `t073-e5-001/`). Hai thư mục theo service có 17 tệp mỗi thư mục, khớp `services` của ca. Các bản chứng minh/trung gian do `g1_export.py::dev3_template` ghi dưới cùng gốc G1. Nếu cam kết “mọi file” như A2 thì phải kê cả phần đó. Nếu mục tiêu chỉ là mở lại giao diện, đề xuất ghi rõ tập tệp phục vụ giao diện và khai các ghi còn lại ở §3.2. Không cần chép thêm gói ca về laptop.

### R6. Ví dụ làm ấm bỏ khoảng ghép và đợt p95 Payment kế tiếp — KHÔNG CHẶN quy tắc B9.4, cần đính chính ví dụ

B9 dòng 136 ghi “resolved cuối” nhận 02:55:48Z, rồi đối chiếu với giây 600. `buoc-9/c5/lay-obs.out`, khối `canh-bao-29-11`, cho `endsAt=02:55:40Z` ở đợt đầu. Theo WHY-109 và `incidents.py::_max_het/nhan`, giây nguyên đầu ngoài biên ghép của đợt này là **03:00:41Z**, khoảng giây 778 từ `StartedAt=02:47:43.42684005Z` (`buoc-9/tai-get-receive-2.out`, dòng 1). Payment cháy lại 02:58:40Z, hết 02:59:10Z, nhận resolved 02:59:28Z. Nếu đưa chuỗi đã lưu vào quy tắc ghép, đợt sau nằm trong biên của đợt đầu, mốc thành **03:04:11Z**, khoảng giây 988, vượt 900. Đợt sau xảy ra **sau khi lượt tải 600 s đã dừng** lúc 02:57:44.735749221Z. Chưa có dữ liệu cho biết nó có tái diễn dưới tải duy trì 2.100 s hay không.

**Đề xuất** ghi hai đợt, tách giờ nhận khỏi `endsAt`, giữ quyết định tại B9 dựa trên dữ liệu của lần phát thực. Không dùng ví dụ này để nới 900 s, chọn lại ngưỡng hay mặc định phải dời demo.

### R7. B9.6 mới loại trừ pause Payment, còn D6 không nhận diện k6 đang chạy — CHẶN kết luận nền của một ca tiêm sạch

`pgrep` ở D6 tìm các tiến trình điều khiển. `tai_linux.py::start` chạy k6 tách nền rồi thoát. Vì vậy D6 có thể đạt trong khi một container tải cũ còn chạy. B8 có `assert_idle` và sẽ từ chối, nhưng khi đó A4 đã restart Grafana và A7 đã phát bộ điều phối. B9.6 ghi “không can thiệp tồn dư”, chỉ kiểm hạn pause và Payment chưa bị pause. Một toxic còn trong Toxiproxy hoặc lease hook chưa hết vẫn có thể tồn tại khi không có tiến trình `inject.py` nào. Kiểm nền 10 phút có lưu lượng và luật đang bình thường không phân biệt được trường hợp đó. E5 đã có K7/K9/K10 và `e5_luot.sh` kiểm môi trường sạch trước chu kỳ.

**Đề xuất** tái dùng kiểm container tải ở T-077 bước 0 (đúng máy, có quyền đọc và mã thoát thành công) trước khi động Grafana. Trước tiêm, kiểm đọc các nguồn mà `inject.py::trang_thai_sach` xét, gồm toxic, lease, tiến trình đốt CPU, PID và trạng thái Payment. Kết quả không đọc được phải được ghi riêng. Giữ cách tránh `verify` tự unpause ở B9. Khi xác nhận tải mua vé, so hạn bán tới hết phần tải cần dùng và số vé còn cho đúng fixture theo K7. D5 chỉ kiểm thời điểm bắt đầu. `purchase-journey.js` phải tạo được đơn mới gọi Payment, và `buoc-9/don-db-2.out` cho thấy lượt trước đã làm thay đổi số vé/đơn. Không có bằng chứng hiện còn lỗi cũ hoặc đã hết vé. Các phép đọc này có thể gộp vào D5/D6 và B9 sẵn có.

### R8. B13 chưa nói cách xác nhận phủ cho các kênh đầu dò V082 — KHÔNG CHẶN chức năng C6, chặn nhận định đủ phủ

B13 dẫn WHY-111, nhưng kết quả tự động `du_lieu_loi.phu` của `check_core_input.py` chỉ tính các hàng đầu vào cơ sở đã đọc/dựng lại. `orchestrator.py::bo_sung` còn xuất gói bổ sung đưa vào V082. WHY-111(d) ghi rõ cần tính cả `live-down` và `live-ms`. Với E5, `results/T-073/dap-cx21/so-hang-metric.json#/duong_v082/so_nguon_metric` là 77, phần cơ sở là 61 tại `#/p7_so_nguon_metric`. Hiệu 16 chỉ áp dụng cho ca E5. Cờ `trung_sha` đo hai đầu ra V082 trùng nhau và không trả lời câu hỏi phủ.

**Đề xuất** khi viết kết quả, dùng lại cách đối chiếu gói bổ sung ở `dinh-chinh-e5-2.md` §1 trên **ca mới** để kết luận mức phủ tương ứng. Nếu chỉ có kết quả tự động, ghi rõ phần cơ sở đã kiểm, các kênh bổ sung chưa phân xử. Đây là phép đọc dữ liệu sau lượt, không đổi tiêu chí đã khóa hay đòi chạy lại.

## Đối chiếu các lượt trước

| Điểm | Đánh giá phản hồi của người làm và bản sửa |
|---|---|
| REVIEW-7 R1 | **Đúng về lỗi gốc.** B9 đã có Running/ID, hai truy vấn tải, đọc hết dòng spool và biên 300 s. Q4 chỉ có giờ nhận resolved ở dòng 14. Phần nền còn R7, ví dụ mới còn R6. |
| REVIEW-7 R2 | **Đúng.** B10/B13 đã lấy `fault-start.inj.t`; B12 ghi riêng giờ thấy ID và mở đúng ca. Để thực thi nguyên văn, B10 nên ghi tag ngay trong bản ghi thành công hoặc chỉ rõ phép nối qua file sổ riêng của lượt và `mark.tag_tai`. Mẫu `fault-start` dòng 141 chưa có tag và E5 lưu `inj` dưới dạng chuỗi JSON. Đồng hồ phát `inj.t` là **app**, còn `mark` là obs. Với trường hợp sát biên, dùng bằng chứng đồng bộ theo K9. Log hẹn giờ chỉ chứng minh đã gọi gỡ: `inject.py::stop` cũng thành công khi Docker trả “is not paused”. Nếu thiếu sự kiện Docker có giờ pause/unpause, chỉ báo cận thời gian. R1 còn chặn chấm lỗi sau tiêm. |
| REVIEW-7 R3 | **Đúng, sửa được việc tách lượt.** OUT/spool/tag/sổ theo lần, bộ hiển thị giữ cố định. `g1_b.khoi_tao` kiểm dấu tạm trước `da_co`. Ảnh E5 dự phòng có mặt trong manifest. Đường dùng lại sau công bố còn R5. |
| REVIEW-7 R4 | **Đúng về số học, đúng một phần về dự toán hoàn tất.** Ba công thức ở §2 cho 60:56, 70:00 và 75:00 phút. B14 còn chờ kết thúc tải và nhận/kiểm file trước C1. Dự toán theo `max(hạn N, hết tải thực) + nhận/kiểm + phần C` kể từ cùng gốc, tách thời gian chuẩn bị và phần chờ ca đang xử lý. Cho phép gối phần nhận khi phù hợp. Profile cho `gracefulStop=90s`. Giữ 75 phút là ước lượng kèm các phần chưa đo, không trình như trần. E5 chỉ cho mốc của lượt cũ trong `e5/luot/{DA-XONG,nhat-ky.jsonl}`. |
| REVIEW-7 R5 | **Đúng, xử lý phần đường cấu hình.** File provisioning và file gỡ dùng cùng UID, A5/C3 có Test thực. Còn R3/R4 trước khi duyệt thủ tục đi/lui và phần bằng chứng. |
| REVIEW-7 R6 | **Đúng về tài liệu sửa.** `mo-rong-may-84.md` §2 chỉ đúng StatefulSet Discovery, đường CA/SAN, truy vấn Tempo và datasource cần sửa khi triển khai. |
| REVIEW-7 R7 | **Đúng về tài liệu sửa.** §4–5 của hồ sơ mở rộng giữ điều kiện biên lọc B16 và mặc định tắt agent. Quyết định bật thật trên 84 thuộc giai đoạn sau. |
| REVIEW-7 R8 | **Đúng về giới hạn.** Hồ sơ mở rộng §3–4 phân biệt requests/limits và guard từng service. Chưa đo đủ RAM hoặc xác định lịch rollout cho máy thật. R6–R8 của lượt cũ không chặn C6. |
| REVIEW-7 R9 | **Đúng, đã bổ sung các vùng ghi chính.** §3.2 có sổ, preflight, token, DB, cases/outputs/bổ sung/V082/G1; `orchestrator.py` dùng root cho stage/G1, user rca cho P7/V082. Ghi thêm các loại file G1 như R5 và bằng chứng Grafana như R4 khi trình D4. |
| T-077 REVIEW-2 N3, tiếp REVIEW R5 | **Đúng, đã xử lý.** C2 → C3 → C4 → C6 đưa obs về đúng D3 trước A1 trong cả hai nhánh. Diff HOAN-TAC so D3 chỉ còn chỉ thị xóa đã có hiệu lực. |
| T-077 REVIEW-2 N4, tiếp REVIEW R6 | **Đúng, sửa một phần.** Kê trên đĩa sau C1 đúng; nguồn ID độc lập, phạm vi file và con trỏ A2 còn R5. |
| T-077 REVIEW-2 N5 | **Đúng, sửa một phần.** B8/B9/B14 ghép ID từ chính `start` đến `get/receive`. Nhánh dọn còn R2. |

**Phần giao với REVIEW-11 đến REVIEW-13.** REVIEW-11 R2/R6 đúng về D1/D3: demo chạy từ đầu PR, lượt tải 002 dùng lab `ba1e4cb`, hai biên nhận `lab-eca2064-{obs,tai}.out` ghi đồng bộ sau đó. `git rev-list --count ba1e4cb..eca2064` trả 3, diff có 6 tệp thuộc `test-environment/`. R7 đúng về đợt p95 thứ hai, bản ghim đã sửa, ví dụ runbook còn R6. REVIEW-11 R4/R5 đã phân biệt `http_req_failed.value` với trường vắng và quyền SQL với đường ứng dụng Payment. REVIEW-12 R2 đúng về kiểm kê đích lui (7/7 tag mỗi đích tại `c5/dich-lui-doi-chieu.json`). R3 đúng về bốn thời điểm của WHY-112. REVIEW-11 R3 → REVIEW-12 R4 → REVIEW-13 R2 đã thu hẹp phục hồi DB, tách dữ liệu sau dump và index mất theo bảng. R1 của ba lượt cùng N1 của REVIEW-12 là đường CD trước merge. Giữ quyết định dừng phần này của Minh. Không coi kết luận phần PR hay T-077 đã triển khai là duyệt cho RCA trực tuyến ở D2.

## Tuân thủ quy trình

LOG T-076 ngày 28/11 ghi Minh duyệt sửa bản 3. LOG T-077 ngày 29/11 ghi duyệt tách N3–N5. LOG T-076 mục 04:56Z ghi phạm vi chuẩn bị bản 4 và cặp commit local; mục cuối ghi dừng PR/bước 9. SPEC, STATE, người giao và tên lượt phù hợp. Hai LOG tự ghi đã đọc kết luận cũ trước khi tự soát (§5.7); bảng đồng ý của người làm vì thế không phải bằng chứng độc lập thứ hai. Việc kiểm trên blob, mã và dữ liệu ở lượt này không dựa vào số điểm hai bên đồng ý.

Các sửa đề xuất đều tập trung vào `results/T-076/exp-app/runbook-online.md`. Dò tên runbook/REVIEW-9 trong manifest, plan và danh sách hash liên quan T-076/T-077/E5/Q4 không thấy khóa hash của hai tài liệu này. Sửa runbook sẽ đổi bản trình D4. Hai commit lab, manifest E5/Q4 và SPEC bản 6 có thể giữ nguyên. Không thấy căn cứ để ghi vi phạm quyền do việc chuẩn bị hai commit local đã được Minh cho làm.

## Điều đã kiểm và thấy đúng

- **Toàn vẹn.** Tính SHA-256 từng đường trong `results/T-073/e5/SHA256SUMS` (52/52), `results/T-073/e5/ca-7577dd5b.SHA256SUMS` (58/58), `results/T-070/don/q4/SHA256SUMS` (12/12). Hash đầy đủ của bản khai E5 và kế hoạch triển khai khớp mốc trong LOG T-073. Hai bản sao `build-manifest.json` và `t076b-trien-khai-1.tsv` khớp `c5/sha256-tren-may.txt`. Danh sách này còn có tệp chỉ trên máy chủ, không xác nhận lại các tệp đó.
- **Cặp commit.** Đọc ba diff D3→DEMO, DEMO→HOAN-TAC, D3→HOAN-TAC. Sinh với chính `build_dashboards.py` của D3, lấy đầu vào qua `git show ab1c52c:…`, giữ byte đầu ra trong RAM. Khớp 4/4 dashboard D3 với `dev`, 4/4 dashboard DEMO với `online-demo-001`. Ba blob thay có 2, 28, 13 chỗ đổi nguồn. HOAN-TAC trả đủ 4/4 blob về D3. Cấu hình có hiệu lực của file thêm so với E5 khác UID và URL; phần chú thích cũng đổi. File gỡ chỉ định đúng UID demo. Digest Grafana trong Compose của E5 và D3 trùng. Hai compose bộ nhận cùng mạng, khác service, đích và thư mục ghi. T-077 README §2 đã có phép POST/health thật ở laptop, nên §7 của runbook ghi “mới kiểm biên dịch và cú pháp” là thông tin cũ. Test trên **obs** với cặp này vẫn ở A5.
- **D1/D5/D7/D8.** Ghép theo service trong manifest → dòng END → `container.txt` cho 7/7 ID khớp, restarts 0 tại thời điểm chụp. Đếm đệ quy khóa `ket_qua` trong `kiem-tin-hieu-2.json` được 38 `dat`. `#/metric/httpcheck/nhan_mau/http_url` có URL 8083. Tên container đích lấy từ `inject.py::PAY`. Hạn bán D5 có ghi ở LOG bước 8; D8 có đường script trong Git và LOG ghi đã thử sudo. Không tìm được đầu ra SQL hạn bán và dòng kiểm quyền user ledger ngày 29/11 trong bộ `buoc-9/` được giao. Xếp hai giá trị lịch sử ấy theo mức ghi nhận của người làm. D5/D7/D8 sẽ phân xử trên trạng thái lúc mở lượt bằng chính phép đọc đã dự kiến. Hồi quy hai ca dùng `v082-so-chuan.out`; `v082-hoi-quy.out` giữ cả lần so bằng glob lỗi.
- **Giới hạn nghiên cứu.** Webhook cấp `startsAt`, bộ gom phát mã sự cố, stage lấy trace/log/metric theo t̂, V082 dùng bản và cấu hình đã ghim. G1 chuyển `entity_ranking`, vùng và cạnh từ đầu ra phương pháp sang giao diện. Đồ thị dịch vụ của panel 40 dùng trace gốc để hiển thị. Sổ tiêm thuộc người chấm sau lượt; không thấy tag tải, ô tiêm hoặc mốc sổ truyền vào lệnh tính hạng. WHY-109 giải thích biên ghép. WHY-111 khai giới hạn phủ. WHY-112/113 phân biệt lựa chọn trước/sau quan sát và hệ quả lệch production. C6 dùng pause Payment, không dựa vào hook pool. Không có đối chứng bỏ quan hệ, thay đổi phương pháp hay số đo xếp hạng mới trong cặp commit này.

## Báo cáo lượt và đề xuất tiếp tục

1. Đã kiểm bản sửa, cặp commit và các phản hồi thuộc lượt này. Tiêu chí SPEC 1–2 còn phụ thuộc merge và theo dõi trên 84. Tiêu chí 3 có bằng chứng bản đang chạy và điều kiện bắt đầu lui; hành vi sau lui chưa được diễn tập. Tiêu chí 4 chờ bước 10. Tiêu chí 5 là hồ sơ mở rộng có điều kiện. P9/P10 mới có bằng chứng chuẩn bị tích hợp trên bản mới. RQ5, độ đúng của vùng/hạng và phần LLM trong demo đầy đủ vẫn thuộc các gói đánh giá/tích hợp tương ứng.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-9.md`.
3. Kiểm cục bộ bằng Git, hash, JSON, số học thời gian và tái sinh dashboard trong bộ nhớ. Không kết nối máy triển khai, chạy thực nghiệm, mở dữ liệu khóa, commit hay push.
4. **Đề xuất tiếp tục một lượt Claude đáp.** Giữ hai SHA, ưu tiên sửa đường chấm, dừng tải, nhận commit và đối chiếu trạng thái. Đề xuất giữ nhánh provisioning, bộ G1 cố định và khung giờ linh hoạt có tính cả B14. Cách này dùng lại kết quả đã kiểm, đổi lại cần hai lần restart và còn thời gian nhận/chờ chưa đo. Nếu Minh phải giữ trần một giờ cho từng phiên, tách chuẩn bị/hoàn tác như §2 hoặc dời lượt. Chưa cần phát thử để xử lý các điểm trên. Sau phản hồi, Minh quyết nội dung sửa, các lệch SPEC, thời lượng và quyền phát. Hiệu lực trên obs, độ trễ thực tới trang và C6 chỉ phân xử được ở lần diễn tập được duyệt. Kết quả C6 và giới hạn dữ liệu khi đó mới đưa vào hồ sơ demo chính thức.

## Prompt bàn giao cho người làm

Minh có thể chuyển nguyên khối dưới đây cho Claude.

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/SPEC.md bản 6, runbook-online.md bản 4 và cặp commit lab DEMO/HOAN-TAC.
- Công đoạn: người làm đáp phản biện REVIEW-9.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude là người làm, Codex là người phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, results/T-076/exp-app/{runbook-online.md,ban-ghim-demo.md,buoc-9/}, results/T-076/mo-rong-may-84.md, results/T-073/{khai-truoc-e5.json,bang-o-e5.md,trien-khai-e5.md,e5/}, results/T-070/don/q4/, results/T-077/{README.md,trien-khai.md}, docs/{MRP.md,WHY.md,DECISIONS.md,LESSONS.md}, DT18 và hướng dẫn của cô; git diff 4ba7e52 -- results/T-076/exp-app/runbook-online.md.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW-7.md, tasks/T-077-don-lab-truoc-demo/{REVIEW.md,REVIEW-2.md}, tasks/T-076-pr17-otel-may-84/{REVIEW-11.md,REVIEW-12.md,REVIEW-13.md,REVIEW-9.md}.
- Code và kết quả liên quan: D:/Project/flashticket-rca-lab, eca2064, 1bd83dc, a7393bc, 81a9273, 1bb40ca; D:/Project/flash-ticket-platform tại 401a177; các manifest kết quả E5, Q4 và bằng chứng bước 9 trên laptop; chỉ đọc cục bộ, không vào máy 84, exp-app, obs hoặc máy tải.
- Phạm vi ghi được Minh cho phép trong lượt này: theo quyền Minh xác nhận cho lượt đáp. Khi được phép, chỉ điền bảng Phản hồi của người làm trong tasks/T-076-pr17-otel-may-84/REVIEW-9.md, nối LOG.md của task và cập nhật đúng dòng T-076 trong docs/STATE.md theo quyền. Khi chưa được phép ghi thì chỉ trả lời trong chat.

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

Công đoạn: người làm đáp phản biện. Giữ vai trò người làm, không là người phản biện chính thức của chính task.
Tự soát yêu cầu và mọi file đầu ra gốc cần để trả lời các câu hỏi như một người chưa từng làm task, TRƯỚC khi mở kết luận các bản phản biện. Ghi danh sách điểm tự tìm được vào LOG trước khi mở các kết luận ấy nếu được phép ghi; phiên chỉ đọc ghi nhận xét trong chat.
Sau đó kiểm từng điểm phản biện trên file/code/dữ liệu thật; chạy lại khi rẻ và được phép. Kết luận đúng / đúng một phần / sai / chưa kiểm được với bằng chứng riêng. Reviewer có thể sai, nói quá hoặc đề xuất sửa có mặt trái.
Nếu được Minh cho phép: điền bảng Phản hồi của người làm ở cuối đúng bản phản biện; thêm N1, N2… cho điểm tự tìm được với CHẶN/KHÔNG CHẶN; để trống cột Minh quyết; nối LOG đủ mục 7 của AGENTS, gồm đề xuất sửa gom theo file; chỉ cập nhật dòng task trong STATE khi được phép. Không sửa nội dung hay prompt của reviewer hoặc tự sửa báo cáo/code.
Nếu chưa có quyền ghi các phần này, trình phản hồi và đề xuất trong chat. Soạn prompt bàn giao cho người phản biện kiểm độc lập.
```

## Phản hồi của người làm (người làm điền sau)

| Điểm | Ý kiến người làm (đúng / đúng một phần / sai / chưa kiểm được) và mức | Lý do, bằng chứng, hậu quả và phần còn thiếu | Minh quyết |
|---|---|---|---|
| R1 | **Đúng**; CHẶN chấm C6 | B13 bản 4 chấm "bỏ sót" chỉ dựa vào B9 trước tiêm. Đã sửa (bản 5, Minh duyệt 29/11): B13 làm **sau** B14; bước 1 kiểm lượt hợp lệ theo `bang-o-e5.md` §5 / `khai-truoc-e5.json#/ca_nghiem_thu/so_lan` (tải đúng `<ID>`, quan sát không khởi động lại và Grafana còn đánh giá, hai bộ nhận, tiến trình/offset/`su-co/<mã>.json#/buoc` của bộ điều phối), request lỗi do Payment pause không tính là k6 hỏng; thiếu dữ liệu → chưa chấm được; thêm nhánh `trung_sha=false` trượt C6, không lặp; §5 dòng "bỏ sót" sửa tương ứng. | |
| R2 | **Đúng**; CHẶN xử lý lỗi B8–B9 | `tai_linux.py::stop` chọn container theo tên (`tai_linux.py:296–298`). Đã sửa B8, B9, §5: ID thiếu/lệch → không chạy lệnh nào tác động container theo tag, vẫn hoàn tác Grafana/bộ nhận; ID đã xác minh mà cần dừng → `sudo -n docker stop --time 90 <ID>` trên máy tải hoặc để tự hết (Minh chọn trước khi chạy). | |
| R3 | **Đúng**; CHẶN dùng nguyên A4/C2 | Hai commit chỉ có trên laptop; T-077 lần 1 đã hỏng vì umask. Đã sửa: thêm A0 (push `t076-demo` sau D4, `fetch` trên obs, `cat-file -e` hai SHA, kiểm cha) dừng khi còn ở D3; A4/C2 trong phiên shell mới, `checkout --detach`, kiểm HEAD, `status --porcelain` rỗng và quyền đọc other của mọi file trong diff trước restart (như T-077 lần 2); D4 gồm việc push. | |
| R4 | **Đúng**; CHẶN duyệt phạm vi bằng chứng | SPEC Phạm vi ghi (dòng 81) đòi lưu JSON trước/sau. Đã sửa A1, C3: xuất chỉ đọc qua phiên Grafana của Minh contact point `t072-bo-nhan-nhe` và JSON 4 dashboard (UID `t065-l5-muc-luc`, `flashticket-he-thong`, `t065-l8b-rca`, `t065-l8b-phat-lai`), lọc trường bí mật, lưu `demo-<L>/{truoc,sau}/` và so UID, đích webhook, nguồn dashboard; ghi cấu hình vẫn chỉ qua provisioning; §3.2 thêm dòng đọc Grafana và nơi lưu. | |
| R5 | **Đúng**; CHẶN xác nhận bảo toàn ở A2 lần sau | `g1_b.py` ghi hai chỉ mục bằng hai thao tác riêng; `orchestrator.py` lưu `ma_ca_m1` và bước `g1` (dòng 175, 203). Đã sửa C1b: đối chiếu ba tập (bước `g1` hoàn tất trong `su-co/*.json`, mục mới trong từng chỉ mục, file ca trên đĩa), lệch → "xuất dở/lệch"; kê theo từng service kỳ vọng trong `services`; đồ thị gồm `.json` và `.status.json` (`service_graph.py::write_graphs/error_graph`); gọi tên "tập phục vụ giao diện", file khác của `g1_export.py` khai ở §3.2; A2 trỏ C1b kèm giới hạn. | |
| R6 | **Đúng**; KHÔNG CHẶN | Đã sửa ví dụ B9 theo `startsAt`/`endsAt` (`c5/lay-obs.out`): đợt 1 `endsAt` 02:55:40Z → tiêm được từ 03:00:41Z (giây ~778); đợt 2 Payment 02:58:40–02:59:10Z nếu ghép → 03:04:11Z (giây ~988); đợt 2 sau khi tải dừng 02:57:44.74Z; không dùng để nới giây 900 hay đổi ngưỡng. | |
| R7 | **Đúng**; CHẶN kết luận nền sạch | `inject.py::trang_thai_sach` (283–300) kiểm toxic, pause, luồng đốt, lease, tiến trình gia hạn; D6 bản 4 không thấy container k6. Đã sửa: D6 thêm `sudo -n docker ps -q --filter name=rca-tai-` có mã thoát, kiểm trước A3/A4; B9.6 gọi `trang_thai_sach()` qua import (chỉ đọc; import chỉ tạo `inject-state/` nếu thiếu) phải `[]`, thêm `curl …:8474/proxies`, không đọc được → "chưa xác minh sạch", không tiêm; D5 kiểm hạn bán tới hết tải và vé còn (K7). | |
| R8 | **Đúng**; KHÔNG CHẶN chức năng C6 | Đã sửa B13: phủ V082 đối chiếu gói bổ sung trên ca mới như `dinh-chinh-e5-2.md` §1 (gồm `live-down`, `live-ms`); chỉ có kết quả tự động → "phần cơ sở đã kiểm, kênh bổ sung chưa phân xử"; số 77/61 của E5 không áp cho ca mới; `trung_sha` không trả lời phủ. | |
| N1 | **Điểm phụ của bảng đối chiếu** (REVIEW-7 R2, R4, §7); KHÔNG CHẶN | Đã sửa: B10 ghi `tag_tai` trong bản ghi `fault-start`, giữ `inj` nguyên chuỗi, ghi `inj.t` theo đồng hồ app và `mark` theo obs, độ lệch NTP khi sát biên; thời lượng pause lấy từ `docker events` (log hẹn giờ chỉ chứng minh đã gọi gỡ); §2 dự toán gồm B14 và `gracefulStop`: ~63,5/72/77 phút, nhận/kiểm 120 s là giả định chưa đo, khung là ước lượng không phải trần; §7 sửa câu bộ nhận `/canh-bao` (đã thử POST/health ở T-077 README §2). | |

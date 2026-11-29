# Phản biện T-076 — Kiểm bản 5 của runbook RCA trực tuyến

- **Người phản biện** Codex. **Người làm** Claude. Ngày 29/11/2026.
- **Công đoạn** Kiểm lại phản hồi và sửa sau REVIEW-9. P9/P10, ngoài G0–G4. Minh cho ghi riêng REVIEW-15.
- **Bản đã kiểm** SPEC bản 6. Đối chiếu trực tiếp blob bản 4 `89c886c0b` với file làm việc bản 5 `728d2325a`. `git show 4ba7e52:results/T-076/exp-app/runbook-online.md` mở ra bản 3. Lab có ba mốc D3 `eca2064` → DEMO `1bd83dc` → HOAN-TAC `a7393bc`.
- **Tự soát độc lập** Đọc luật, STATE, SPEC, đề bài ở cuối LOG, DT18, hướng dẫn của cô, MRP P9/P10, LESSONS, DECISIONS và WHY-109, 111–113. Đọc bản ghim demo, đầu ra bước 9, runbook, khai trước và hồ sơ E5, Q4, tài liệu T-077. Lần theo lệnh trong hai repo và ghi nhận vấn đề trước khi đối chiếu kết luận REVIEW-7, REVIEW-9, T-077 REVIEW/REVIEW-2, T-076 REVIEW-11…13 và bảng đáp. Đường dẫn mã lab dưới đây tính từ gốc repo lab tại D3. Số dòng runbook tính trên bản 5.

## Kết luận chung

**Đề xuất tiếp tục phản biện và chưa phát bước 10 bằng bản 5.** Có thể giữ cặp commit lab. Các sửa về ID tải, xuất cấu hình Grafana, ví dụ nền và phạm vi phủ V082 có căn cứ. Hướng dẫn vẫn có thể cho tiêm khi chưa đọc được trạng thái, báo xuất dở cho một lượt G1 hoàn toàn bình thường, hoặc đưa hai chỉ dẫn trái nhau cho cùng một lỗi. Tiêu chí xong số 4 của SPEC cần một lượt thực đạt C6 và `demo.md`. Bản nháp hiện chỉ cung cấp bằng chứng chuẩn bị tích hợp.

## Các điểm

### R1. B9.6 có thể báo sạch khi phép đọc thất bại — CHẶN quyết định tiêm

Dòng 136 yêu cầu kết quả `[]` và dừng nếu một nguồn không đọc được. Trong `faults/injectors/docker/inject.py:53,283–300`, phép đọc trạng thái pause trả riêng stdout và bỏ mã lỗi. Phép đếm luồng đốt đổi stdout rỗng thành `0`. Lỗi đọc hoặc giải mã JSON của hai lease (lệnh can thiệp còn hạn) bị bắt rồi bỏ qua. Đọc thêm Toxiproxy và thư mục PID không khôi phục được kết quả của các phép đọc đó.

**Phản ví dụ đã kiểm trong RAM.** Trích nguyên hàm bằng `ast.parse` tại D3, chỉ thay nguồn I/O. Khi Docker trả `false` và `0`, hai lease trả `{"action":"off"}`, hàm trả `[]`. Khi Docker trả stdout rỗng và hai file lease chứa JSON sai, hàm vẫn trả `[]`. Hai nhánh dùng cùng danh sách proxy và PID rỗng. Đây là lỗi của bằng chứng tiền điều kiện. Chưa có quan sát cho thấy máy app của Minh đang có can thiệp.

Cũng ở B9.6, `sudo ... import inject` thực thi `STATE.mkdir(...)` tại dòng 21. Nếu thư mục thiếu, một bước ghi là “chỉ đọc” có thể tạo thư mục thuộc root. B10 chạy bằng người dùng thường, gọi pause ở dòng 119, ghi hạn ở 120 rồi mới tạo tiến trình hẹn gỡ ở 149–151. Nếu thiếu quyền ghi, thao tác có thể dừng sau khi Payment đã bị pause. B10 đã có đường gỡ trường hợp tiêm dở.

**Sửa tối thiểu.** Ở B9.6, đọc trực tiếp các nguồn đã liệt kê và giữ kết quả từng phép đọc. Xác minh giá trị pause, số luồng đốt và nội dung/hạn lease. Phân biệt trạng thái vắng bình thường theo cách hook vận hành với lỗi truy cập, lỗi Docker và JSON hỏng. Kiểm đường dẫn, quyền ghi của người sẽ tiêm mà không tạo thư mục khi kiểm. Khi thiếu bằng chứng thì dùng chính nhánh “chưa xác minh sạch” đã có. Chỉ cần sửa chỉ dẫn và phần đọc B9, không cần sửa injector hay tiêm thử.

### R2. Ba tập C1b không cùng phạm vi thời gian — CHẶN xác nhận giữ được ca và dùng lại A2

Ở dòng 109–116 và 170–173, tập (a) chỉ gồm ca có bước G1 thành công của lượt này. Tập (b) lấy phần mới của hai chỉ mục so với A2. Tập (c) lấy các mã có file ca trên đĩa. Bộ hiển thị đã chép ca từ `dev` và còn giữ ca của các lượt trước. Giới hạn cùng bản V082 vẫn giữ những ca cũ đó.

Ví dụ nếu A2 đã có ca X và lượt mới công bố ca Y, hai tập đầu đều là `{Y}`, tập đĩa là `{X,Y}`. Lượt không sinh ca thì hai tập đầu rỗng, tập đĩa vẫn có X. Đây là phản ví dụ ngay trên đường thành công. `results/T-073/e5/s47-dashboard.txt` ghi mở được ca V082 cũ `eb48d6b3` trước tiêm, minh họa đúng mục đích giữ ca ở A2. Mặt khác, `sau_v082.py:105–108` ghi file ca trước khi `g1_b.py:191–198` nối từng chỉ mục. Nếu lọc tập đĩa bằng danh sách G1 thành công thì một file ca mới xuất dở có thể bị giấu.

**Sửa tối thiểu.** Tại A2 ghi tập mã file ca trực tiếp của đúng bản, loại `chi-muc.json`. Tại C1b so (a) với phần mới của *từng* chỉ mục và với `mã trên đĩa sau C1 − mã trên đĩa ở A2`. Báo riêng mã cũ biến mất. Trong `chi-muc-ban.json`, `ban` là mảng, chọn phần tử có trường `ban` bằng tên bản rồi đọc `cac_ca` như `g1_b.py:194–197`. Giữ danh sách file theo `services` và trạng thái đồ thị như bản 5. Chi phí là một lần liệt kê tên cùng bước đọc A2, ngoài thời gian đo N.

### R3. B13 và bảng xử lý lỗi đưa ra hai kết quả cho cùng bằng chứng — CHẶN chấm C6 và quyết định lặp

Dòng 155 cho phép lặp cùng ô nếu có bằng chứng hạ tầng. Dòng 191 có cả nhánh “chưa chấm được (hạ tầng)” nhưng cột chạy lại ghi “không lặp” cho cả hàng. Ví dụ Grafana ngừng trong cửa sổ, tiêm thành công và không có cảnh báo. B13 và bảng dẫn đến hai quyết định khác nhau.

Dòng 190 cũng chấm “lỗi xử lý” cho một bước lỗi. Dòng 161 đã dẫn ngoại lệ P7. Tại `orchestrator.py:177–206`, lỗi P7 đã nhận diện được lưu `ok=false` rồi tuyến tiếp tục qua V082 và G1. Khai trước `results/T-073/khai-truoc-e5.json#/tieu_chi/ket_qua_chuc_nang/loi_xu_ly` cho phép tuyến đạt nếu các điều kiện còn lại đạt. Vì vậy chỉ thấy một dòng `ok=false` chưa đủ để chấm trượt.

**Sửa tối thiểu.** Cho các dòng 190–192 dùng kết quả B13. Bỏ sót/quá N trong lượt hợp lệ được giữ làm kết quả. Lỗi phương pháp được giữ riêng. Lỗi P7 đã nhận diện xét tiếp theo V082/G1. Lỗi hạ tầng có bằng chứng xử lý đúng `bang-o-e5.md` §5, giữ lượt đầu, tối đa ba chu kỳ và trình Minh nếu chính hạ tầng của ô làm không tiêm được hai lần. Bằng chứng chưa tách được nguyên nhân thì giữ trạng thái chưa chấm. Không đổi tiêu chí E5.

### R4. B13 thiếu cách định vị gián đoạn trong cửa sổ khi lịch sử có nhiều lần khởi động — CHẶN kết luận hạ tầng hay bỏ sót trong trường hợp đó

Dòng 150–155 đã đặt đúng hai cửa sổ xét và có nhánh thiếu dữ liệu. Tuy nhiên `StartedAt` ở cuối lượt cho lần khởi động gần nhất, còn số lần khởi động lại là số đếm. Giả sử Collector khởi động lại hai lần và lần cuối sau cửa sổ. Lần đầu có thể ở trong hoặc trước cửa sổ. Cùng ID, cùng giá trị cuối của hai trường vẫn cho hai kết quả khác nhau theo E5 §5. Lịch sử đánh giá luật của Grafana bổ sung bằng chứng cho Grafana. Nó không xác định giờ khởi động lại của Collector. Cũng cần đối chiếu tin theo cùng cảnh báo và `startsAt`. Hai bộ nhận im lặng trong cửa sổ có thể do luật không phát, còn tin gửi trễ có thể mang `startsAt` trong cửa sổ.

**Sửa tối thiểu.** Khi số cuối chưa phân xử, dùng lịch sử sự kiện/dòng log có giờ của đúng container, đối chiếu với cửa sổ và các bản tin của đúng luật. Nếu nhật ký không còn, áp dụng nhánh thiếu bằng chứng ở dòng 155. Có thể dùng các thông tin sẵn có sau lượt. Không yêu cầu phải có tin khi không có cảnh báo, cũng không yêu cầu lặp để bù nhật ký thiếu.

### R5. Lệnh Git chỉ đúng khi shell tình cờ đứng trong repo lab — CHẶN dùng nguyên văn A0, A4 và C2

Dòng 107 đặt `-C /opt/flashticket-rca` cho `fetch`. Tùy chọn đó chỉ áp dụng cho một lệnh. Các lệnh `cat-file` và `rev-parse` tiếp theo dùng thư mục hiện hành. A4 và C2 (122, 174) chủ động mở shell mới, rồi dùng `git diff --name-only` để chọn file kiểm quyền. Tên do Git trả về cũng phải được giải theo gốc lab. Kiểm cục bộ cùng một đối tượng bằng `git cat-file -e '1bd83dc^{commit}'` trả 128 ở repo RCA, trả 0 ở repo lab. Hai object và quan hệ cha trong repo lab đều đúng.

**Sửa tối thiểu.** Đầu mỗi shell nói trên, vào gốc lab và chỉ đi tiếp khi thành công, hoặc đặt `git -C` cho từng lệnh và ghép tiền tố gốc cho các đường dẫn đem `stat`. Dừng khi lệnh liệt kê lỗi. Kiểm bit đọc của other trên file còn tồn tại trước restart. `results/T-077/trien-khai.md` ghi hậu quả thực ở lượt chuyển trước khi Grafana không đọc được file. Lượt T-076 chưa làm checkout nào trên obs.

### R6. A7 và B11 yêu cầu đọc trường ở sai file — CHẶN xác nhận A7 theo đúng câu lệnh, ảnh hưởng chẩn đoán B11

A7 (125) yêu cầu thấy sự cố mới “lớp quan-sat từ dòng Test” trong `nhat-ky.jsonl`. B11 (147) theo dõi các bước xử lý trong cùng file. `orchestrator.py:64–67,101–112,216–225` ghi sự kiện tạo với `ma` là danh sách mã và `spool_seq`. Trường `lop` và danh sách `buoc` nằm trong `su-co/<mã>.json`. B13 dòng 154 đã chỉ đúng nguồn cho phần sau tiêm.

Kiểm bằng bản ghi E5 đã đối hash: `e5/s48-dieu-phoi.txt` dòng 28 có `ma=["bfa21268f6"]` và `spool_seq=1`. Mở `e5/su-co/bfa21268f6.json` thấy `#/lop=quan-sat`, `#/canh_bao_dau/ma_luat=TestAlert`, `#/trang_thai=khong_chay_rca`. Ở ca hệ thống `e5/su-co/bbc0a6d44f.json#/buoc` mới có các bước stage, P7, bổ sung, V082, kiểm đầu vào và G1.

**Sửa tối thiểu.** Tại A7, nối dòng Test A5 và số thứ tự trong spool tới từng mã sự cố rồi đọc lớp/trạng thái từ file sự cố. Tại B11, đọc `buoc[].ten/ok` của mã tương ứng. Khi so sát biên B13 dùng `t_hat` của sự cố, lưu `startsAt` gốc riêng. `incidents.py:100–104,193–207` làm tròn xuống giây và có thể ghép nhiều cảnh báo. Ghi độ lệch đồng hồ app/obs ở B10 trước tiêm như K9: đến khi biết có ca sát biên thì mốc “ngay trước tiêm” đã qua. Nếu thiếu số đo mà sai số có thể đổi kết quả thì ghi giới hạn của chính ca ấy.

### R7. Lỗi nhận đầu ra B14 chưa có đường hoàn tác phần đã bật — CHẶN dùng nhánh B14 thất bại

Ở dòng 165, ID lệch hoặc `receive` từ chối thì “dừng, trình Minh”. B13 lại cần B14. Bảng §5 có đường hoàn tác khi mất ID ở B8/B9 nhưng không có hàng B14. Tại thời điểm B14, checkout DEMO, integration, bộ nhận và bộ điều phối có thể đều đang hoạt động. Lỗi xác minh container tải không tự làm các thành phần này trở về dev. `tai_linux.py:303–325` xác nhận có đường từ chối trước khi xuất và giữ dữ liệu.

**Sửa tối thiểu.** Giữ bằng chứng và dừng phần nhận/chấm phụ thuộc vào ID. Nếu chỉ lỗi chuyển tệp, có thể nhận lại từ bản xuất đã đóng của đúng ID theo `receive`. Nếu ID lệch, giữ nguyên container và bản xuất. Chỉ tiếp tục các bước C áp dụng cho thành phần của lượt đã xác minh, trừ khi Minh đã chọn giữ demo theo §C. Mặt trái của việc giữ nguyên toàn bộ chờ Minh là Grafana tiếp tục phục vụ cấu hình demo và spool tiếp tục nhận tin. Không xếp lỗi nhận muộn tự động thành lỗi hạ tầng *trong cửa sổ* hoặc lý do tiêm lại.

## Đối chiếu các lượt trước

Đánh giá dưới đây áp cho phản hồi “đã sửa” trong bảng REVIEW-9. Các lỗi gốc trên bản 4 có căn cứ.

| Điểm REVIEW-9 | Đánh giá phản hồi trên bản 5 | Phần kiểm độc lập |
|---|---|---|
| R1 | **Đúng một phần** | B13 sau B14, giữ nhánh thiếu chứng cứ, phân biệt request lỗi do pause, và xử lý `trung_sha=false`. `chay_ca.py` so hash hai đầu ra, `orchestrator.py:208–214` vẫn có thể ghi `xong`. Còn R3, R4, R6 và nhánh nhận lỗi R7 ở trên. |
| R2 | **Đúng** | B8/B9 lấy ID đầy đủ từ `start`, so qua `get`. B14 đưa ID vào `receive`. B9 và §5 không còn lệnh dừng theo tag khi mất ID. `tai_linux.py:295–313` xác nhận khác biệt giữa chọn theo tên và xác minh ID. |
| R3 | **Đúng một phần** | A0 đã thêm fetch và kiểm cha. A4/C2 kiểm trước restart. Còn thư mục thực thi ở R5. |
| R4 | **Đúng** | A1/C3 xuất contact point và bốn UID dashboard từ Grafana, lưu bản trước/sau khi đã lọc thông tin bí mật. §3.2 khai chỗ lưu. Đối chiếu nguồn G1 trên các dashboard thực sự dùng G1. Quyền áp thay đổi vẫn chờ D4. |
| R5 | **Đúng một phần** | Danh sách file theo từng service và hai file đồ thị khớp `sau_v082.py:102–134`, `service_graph.py:382–418`. Đồ thị chú thích lỗi vẫn có thể có file và nút, cần đọc trạng thái và ảnh ca thật theo B12. Còn sai phạm vi tập (c) ở R2. |
| R6 | **Đúng** | Tính từ `buoc-9/c5/lay-obs.out` dòng 49–51 và `tai-get-receive-2.out` dòng 1. Hai mốc `endsAt + 301 s` là 03:00:41Z và 03:04:11Z, xấp xỉ giây 778 và 988 từ lúc tải bắt đầu. Đợt hai sau khi tải đã kết thúc. Chỉ là ví dụ, chưa biết nền của lượt 2.100 s. |
| R7 | **Đúng một phần** | D6 đã kiểm container tải kèm mã thoát trước khi đổi Grafana. D5 xét hạn và vé đến hết lượt theo K7. Phần trước tiêm còn R1. |
| R8 | **Đúng** | Tái tính trong RAM bằng `so_hang_metric.py` trên ca E5 đã kiểm hash, JSON trùng bản lưu: 61 nguồn cơ sở, 77 nguồn trên đường V082 (`dap-cx21/so-hang-metric.json#/p7_so_nguon_metric` và `#/duong_v082/so_nguon_metric`). B13 yêu cầu xét phần bổ sung trên ca mới, tách khỏi kết quả chức năng. |
| N1, các điểm phụ | **Đúng một phần** | B10 đã lưu tag, chuỗi `inj` và phân biệt thời điểm gọi gỡ với thời lượng pause. §7 ghi đúng POST/health trên laptop theo T-077 README §2. Còn mốc đo đồng hồ ở R6. Tổng §2 lần lượt `(900 + {2190,2700,3000} + 120 + 600)/60` = 63,5 / 72 / 77 phút. D10 dòng 20 và câu dẫn §3 dòng 52 còn ghi khoảng 75 phút, trong khi §2, §3 dòng 60 và LOG trình khoảng 80 phút cộng phần chờ. **KHÔNG CHẶN tính C6**, cần thống nhất con số trình D10. |

Các điểm giao ở bảng REVIEW-9 cũng được đối chiếu. REVIEW-7 R1–R5, R9 và T-077 REVIEW-2 N3–N5 được phản ánh ở bảng trên. C6 của phần hoàn tác đưa obs về D3 trước lần phát sau trong cả hai nhánh. Đừng nhầm bước hoàn tác C6 với tiêu chí demo C6 của SPEC. REVIEW-7 R6–R8 liên quan kế hoạch máy 84. REVIEW-11…13 liên quan PR và bản ghim bước 9. Các lượt đó giải thích xuất xứ bản demo ở D1 và gốc lab D3, không cung cấp lượt chạy cho tiêu chí xong số 4. Giữ trạng thái riêng của các quyết định merge, rollback và nghiệm thu máy 84.

## Tuân thủ quy trình

Quyền “Duyệt ghi và sửa” ngày 29/11 ứng với runbook bản 5, bảng cuối REVIEW-9, mục LOG và dòng T-076 trong STATE. Bản sửa ghi NHÁP. Hai commit đã chuẩn bị local. Chưa có quyết định D4 cho việc push hoặc dùng trên obs. LOG dòng 2059 xác nhận người làm đã thấy tóm tắt của Minh trước khi đọc đủ REVIEW-9. LOG ghi đã kiểm các đường dẫn/hàm và một số hành vi, nhưng không có danh sách tự tìm trước khi nhận tóm tắt. Vì vậy không dùng sự đồng ý của hai bên làm xác nhận độc lập rằng các nhánh lỗi đã được sửa.

So đúng blob bản 4 với bản làm việc cho thấy các thay đổi mô tả trong LOG có mặt. Repo còn nhiều thay đổi từ các lượt trước. Không có commit riêng đóng gói bốn file để quy mọi thay đổi trong `git status` cho riêng lượt đáp. Không thấy bằng chứng cụ thể về việc ghi ngoài quyền của lượt đó. Dò manifest, plan và danh sách hash liên quan trong T-076/T-077/E5/Q4 không thấy khóa hash runbook hoặc REVIEW-15. Đề xuất chỉ sửa chỉ dẫn trong `results/T-076/exp-app/runbook-online.md` khi Minh duyệt. Sửa sẽ đổi bản trình D4. Các finding không đòi thay commit lab, đầu ra E5 hoặc tiêu chí khóa.

## Điều đã kiểm và thấy đúng

- **Toàn vẹn.** Tính SHA-256 từng đường dẫn từ `results/T-073/e5/SHA256SUMS` (52/52), `e5/ca-7577dd5b.SHA256SUMS` (58/58) và `results/T-070/don/q4/SHA256SUMS` (12/12). Hai file khai trước/triển khai E5 khớp hash đầy đủ đã khóa ở LOG T-073. `src/m1_ft/chay_ca.py` và adapter đọc lại khớp bản chụp `b0f79a4d`. Hai file build/triển khai có bản sao ở `buoc-9/c5` khớp `sha256-tren-may.txt`. Bản trích `lay-obs.out` không có hash riêng trong danh sách đó. R6 xác nhận phép tính trên bản trích và cách lấy cột trong `lay-obs.sh`, không xác thực lại nhật ký máy chủ. `tai-get-receive-2.out`, kết quả đính chính E5 dùng ở đây và tài liệu triển khai T-077 có blob khớp HEAD cục bộ.
- **Cặp commit.** Kiểm ba diff Git và quan hệ cha. Sinh bốn dashboard với `build_dashboards.py` của D3 đọc `ab1c52c`, hứng toàn bộ đầu ra trong RAM. Bộ `dev` khớp 4/4 blob D3. Bộ `online-demo-001` khớp 4/4 blob DEMO. HOAN-TAC khôi phục 4/4 blob dashboard D3. `git diff --name-status eca2064 a7393bc` chỉ còn thêm `t076-demo-go.yaml`. Luật không đổi. Ở §3.1 dòng 79, “khác file E5 đúng hai dòng” **chỉ đúng cho phần cấu hình có hiệu lực** (UID và URL). So cả tệp còn khối chú thích khác. KHÔNG CHẶN D4 về nội dung cấu hình.
- **Phạm vi khoa học.** Dịch vụ nhận cảnh báo lấy `startsAt`, bộ gom phát mã sự cố. Stage nhận mã ca mờ và t̂ để lấy dữ liệu. V082 nhận cấu hình ghim cùng gói bổ sung. G1 xuất thứ hạng và bằng chứng từ đầu ra phương pháp. Đồ thị dịch vụ trên dashboard dùng span cha–con ở cửa sổ ca để hiển thị cạnh. Sổ tiêm nằm ở phía người chấm. Trong đường lệnh `orchestrator.py:117–155` không thấy thời điểm tiêm, tên ô hay đáp án được truyền vào tính hạng. Cặp commit chỉ đổi đường hiển thị và đích nhận. Không có đối chứng bỏ đồ thị hoặc kết quả mới về lợi ích quan hệ. WHY-109 giải thích khoảng ghép, WHY-111 phân biệt độ phủ, WHY-112/113 nêu cả thời điểm quyết định và giới hạn của bản demo. Không thấy có lựa chọn thuật toán mới cần ghi WHY trong lượt này.
- **Mục tiêu nguồn.** DT18 và hướng dẫn của cô yêu cầu tích hợp và đánh giá vai trò đồ thị. Một lượt mở ca đúng hạn trên bản FlashTicket mới sẽ trả lời câu hỏi tích hợp của SPEC/P9–P10 trong kịch bản này. Chất lượng xếp hạng, lợi ích đồ thị, các kịch bản tải/lỗi khác và phần diễn giải trong demo đầy đủ cần phép đánh giá tương ứng của MRP. Chúng không phải lý do đòi chạy thêm trong lượt soát tài liệu.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. Đã kiểm phản hồi R1–R8/N1, bản sửa thực và các nhánh phát, chấm, giữ ca, hoàn tác. Đề xuất **tiếp tục một lượt đáp tập trung vào các điểm còn chặn**.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-15.md`. Giữ các bản phản biện cũ.
3. Đã chạy đối chiếu Git, hash, tái sinh dashboard, tính giờ và kiểm logic bằng dữ liệu cục bộ. Không truy cập bốn máy, mở dữ liệu khóa, phát lượt thực nghiệm, commit hoặc push.
4. **Minh quyết** có duyệt cho người làm sửa tiếp runbook hay không. Đề xuất giữ cặp commit, sửa các chỉ dẫn nêu trên rồi mới xét D4. Chi phí là sửa tài liệu và kiểm cục bộ, không cần đặt thời gian máy. Phê duyệt ngay sẽ để thao tác viên tự chọn giữa các nhánh mâu thuẫn khi có lỗi. Khi trình lại D10, đề xuất dùng duy nhất ước lượng khoảng 80 phút cộng thời gian chờ, ghi rõ 120 giây nhận file chưa đo. Nếu Minh cần giữ một giờ, phương án đã nêu ở §2 là tách phần chuẩn bị/hoàn tác hoặc dời lịch. D2 vẫn cần kết luận của Minh về RCA trực tuyến. Sau khi đủ quyền, chính lượt diễn tập mới phân xử được nền có sạch trước giây 900, Grafana có chuyển đích và mở đúng ca trước N hay không, cùng thời gian nhận file thực. Nếu tuyến sống chưa chạy, bản phát lại E5 dùng được để trình bày và phải ghi rõ xuất xứ.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/, SPEC.md bản 6. Đầu ra là results/T-076/exp-app/runbook-online.md bản 5 và cặp commit lab DEMO/HOAN-TAC.
- Công đoạn: người làm đáp REVIEW-15 về bản sửa sau REVIEW-9.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude là người làm, Codex là người phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, results/T-076/exp-app/{runbook-online.md,ban-ghim-demo.md,buoc-9/}, results/T-073/{khai-truoc-e5.json,bang-o-e5.md,trien-khai-e5.md,e5/,dap-cx21/}, results/T-070/don/q4/, results/T-077/{README.md,trien-khai.md}, các phần liên quan của MRP, WHY, DECISIONS, LESSONS và hai tài liệu đề tài trong docs/reference/sources/.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW-7.md, tasks/T-077-don-lab-truoc-demo/{REVIEW.md,REVIEW-2.md}, tasks/T-076-pr17-otel-may-84/{REVIEW-9.md,REVIEW-11.md,REVIEW-12.md,REVIEW-13.md,REVIEW-15.md} và các bảng phản hồi đã có.
- Code và kết quả liên quan: D:/Project/flashticket-rca-lab tại eca2064, 1bd83dc, a7393bc, nhánh local t076-demo. Xem ba diff giữa các mốc và mã rca/online/, rca/batch/, rca/lib/, load/controller/, faults/injectors/docker/, observability/. Repo RCA có src/m1_ft/chay_ca.py, manifest E5/Q4 và bản chụp mã T-073. Runbook bản 4 nằm ở blob 89c886c0b, bản 5 ở file làm việc. Chỉ đọc cục bộ, không vào máy 84, exp-app, obs hay máy tải.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat theo quyền hiện có cho lượt đáp. Minh chưa duyệt ghi bảng của REVIEW-15, LOG, STATE hoặc sửa tiếp runbook.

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

Người làm chỉ điền bảng này và LOG trong quyền được duyệt. Thêm N1, N2… cho điểm tự tìm được. Để trống cột Minh quyết. Prompt của lượt đáp nằm trong mục LOG mới hoặc trong chat theo quyền ghi.

| Điểm | Ý kiến người làm (đúng / đúng một phần / sai / chưa kiểm được) và mức | Lý do, bằng chứng, hậu quả và phần còn thiếu | Minh quyết |
|---|---|---|---|
| R1 | **Đúng**; CHẶN quyết định tiêm | `inject.py:53` `sh(check=False)` trả stdout, bỏ mã lỗi; đếm luồng đốt đổi rỗng thành `0`; lease lỗi bị `except: pass` (283–300); `import inject` tạo `inject-state/` (dòng 21). Đã sửa B9.6 (bản 6, Minh duyệt 29/11): bỏ gọi `trang_thai_sach()`; đọc trực tiếp pause, luồng đốt, lease (không có file = bình thường; JSON hỏng/không đọc được = lỗi), Toxiproxy (`curl -f`), `inject-state/` (đã tồn tại, không pid, không hạn pause, người tiêm ghi được, không tạo mới), ghi mã thoát từng phép; lỗi bất kỳ → "chưa xác minh sạch", không tiêm. | |
| R2 | **Đúng**; CHẶN xác nhận giữ ca và A2 | Tập (c) đếm cả ca cũ. Đã sửa: A2 ghi ba tập riêng (`chi-muc-ban.json` phần tử `ban` có tên bản → `cac_ca`; `<bản>/chi-muc.json` `su_co[].ma`; mã có file ca trên đĩa); C1b so (a) với phần mới của từng chỉ mục và với (mã trên đĩa sau C1 − mã ở A2), nêu lý do file ca có mà chỉ mục thiếu là xuất dở (`sau_v082.py:105–108`, `g1_b.py:191–198`), báo riêng mã cũ biến mất. | |
| R3 | **Đúng**; CHẶN chấm C6 và quyết định lặp | Hai dòng §5 mâu thuẫn với B13; lỗi P7 đã nhận diện chạy tiếp V082/G1 (`orchestrator.py:177–206`). Đã sửa: §5 dẫn B13; hạ tầng có bằng chứng → lặp cùng ô theo `bang-o-e5.md` §5 (tối đa 3; hai lần không tiêm được vì hạ tầng của ô → trình Minh); B13 thêm nhánh "Lỗi P7 đã nhận diện" xét tiếp điều kiện Đạt; "Lỗi xử lý" chỉ cho bước khác làm tuyến dừng. | |
| R4 | **Đúng**; CHẶN kết luận hạ tầng/bỏ sót khi có nhiều lần khởi động | Đã sửa B13 bước 1: `StartedAt`/restarts chỉ đủ khi số lần không đổi so với A1; nếu đổi, định vị bằng `docker events` (start/die/restart) hoặc log có giờ của đúng container; hai bộ nhận đối chiếu theo từng luật và `startsAt`, nêu im lặng có thể do luật không phát; không còn nhật ký → nhánh thiếu bằng chứng, không lặp để bù. | |
| R5 | **Đúng**; CHẶN dùng nguyên văn A0/A4/C2 | Đã sửa: mọi lệnh git của runbook có `git -C /opt/flashticket-rca` (A0, A4, C2, C6, D3, §3.2); `stat` ghép gốc lab vào tên do `diff --name-only` trả; mã thoát khác 0 → dừng. | |
| R6 | **Đúng**; CHẶN xác nhận A7, ảnh hưởng B11 | `nhat-ky.jsonl` chỉ có `ma`, `spool_seq` (`orchestrator.py:221`); `lop`, `buoc`, `t_hat` ở `su-co/<mã>.json`. Đã sửa A7 (nối dòng Test qua `spool_seq`, đọc `lop`, `canh_bao_dau.ma_luat`, `trang_thai` như E5 `bfa21268f6.json`), B11 (`buoc[].ten/ok/loai_loi`), B13 (t̂ = `t_hat` của sự cố, lưu `startsAt` gốc riêng), B10 (luôn đo lệch NTP trước `mark`). | |
| R7 | **Đúng**; CHẶN dùng nhánh B14 thất bại | Đã sửa: B14 trỏ dòng mới của §5 — giữ bằng chứng, dừng phần phụ thuộc ID; lỗi chuyển tệp → nhận lại bằng `receive --container-id` (`tai_linux.py:303–325`); ID lệch → giữ nguyên, không nhận; vẫn hoàn tác §C trừ khi Minh chọn giữ demo, nêu mặt trái; lỗi nhận muộn không là lỗi hạ tầng trong cửa sổ, không là lý do tiêm lại. | |
| N1 | **Điểm phụ của bảng đối chiếu**; KHÔNG CHẶN | Đã sửa: D10 và câu dẫn §3 thống nhất "ước lượng ~80 phút (không phải trần; gồm 120 s nhận B14 chưa đo)"; §3.1 ghi "khác file E5 đúng hai dòng" chỉ về phần cấu hình có hiệu lực, chú thích cũng khác. | |

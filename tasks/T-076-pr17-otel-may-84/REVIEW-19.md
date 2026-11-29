# Phản biện T-076 — Kiểm phản hồi REVIEW-18 và runbook bản 9

- **Người phản biện** Codex. **Người làm** Claude. Ngày 29/11/2026. SPEC bản 6, P9/P10, ngoài G0–G4. Minh cho ghi REVIEW-19.
- **Bản đã kiểm** Runbook bản 8 → 9, blob `c5e24437c` → `a8b6241cf`. Script bản này `601eb55c6`, bộ thử `284336afd`. SHA-256 của ba file khớp các mốc ở LOG dòng 2407. Git local không có hai blob cũ `4bf30710a`, `ad5ebfc6f` (`git cat-file -t` báo “Not a valid object name”). So được diff đầy đủ của runbook. Với hai file Python, kiểm hành vi bản 9 đối với các đầu vào đã biết ở bản 8.
- **Tự soát độc lập** Đọc luật repo, STATE, SPEC và yêu cầu cuối LOG. Đọc runbook, các hàm, bộ thử, bản chụp, khai trước và kết quả gốc trước bảng đáp mới. Lần theo bộ nhận → bộ gom → điều phối → xuất G1 ở lab `1bd83dc`. Xét việc trộn cảnh báo có và thiếu UID cùng với điều kiện gửi TERM, sau đó mới đối chiếu R1–R3/N1 của Claude. Nguồn nghiên cứu gồm DT18, hướng dẫn của cô, MRP P9/P10, WHY-109/111–113 và quyết định stage của Minh.

## Kết luận chung

Ba phản ví dụ chính ở REVIEW-18 đã có cách xử lý đúng. Riêng B13 còn một lỗi tái lập được khi hai cảnh báo có thông tin hiển thị khác nhau cùng xuất hiện. **Đề xuất tiếp tục đúng phần đối chiếu hai bộ nhận.** Chưa có lượt bước 10 hoặc `demo.md` để kết luận đạt C6.

## Các điểm

### R1. Cùng hai cảnh báo, kiểm riêng đạt nhưng kiểm chung mất kết quả — CHẶN kết luận B13 trong cửa sổ có cả hai kiểu UID

**Ở đâu.** `results/T-076/exp-app/kiem/kiem_demo.py:438–445,481–484` và B13 dòng 159 của runbook. Danh tính để so là bộ ba (fingerprint, startsAt, trạng thái). UID luật chỉ để người đọc nhận ra luật. Script cho phép UID hiển thị rỗng, rồi lại dùng UID làm trường thứ nhất để sắp xếp các dòng xuất. Python không so thứ tự được `None` với chuỗi.

**Bằng chứng.** Gọi `bo_nhan` của bản 9 với hai nguồn đọc được, cửa sổ giây epoch `[10,20)`, nhận lúc giây 16. Hai alert đều có `startsAt=1970-01-01T00:00:15Z`, `status=resolved`. A có `fingerprint=aa, labels={}`. B có `fingerprint=bb, labels={"t072_uid":"t072-live"}`. Dùng `unittest.mock.patch` chỉ để cấp danh sách file và nội dung đọc. Gọi cả `main(['bo-nhan','o','10','20'])` trong tiến trình Python riêng với thân dạng chuỗi ở bộ nhận nhẹ và object ở spool.

| Dữ liệu trong cửa sổ | Kết quả thực trên laptop |
|---|---|
| Hai nguồn cùng chứa riêng A, hoặc cùng chứa riêng B | Mỗi lần mã 0, `khop`, `ca_hai` có 1 dòng |
| Hai nguồn cùng chứa A và B | CLI thoát 1, stdout 0 byte, stderr có `TypeError` khi so chuỗi với `NoneType` |
| Chỉ bộ nhận nhẹ chứa A và B | Cùng lỗi sắp xếp, không xuất được hai cảnh báo lệch |

Test mới `BoNhan.test_liet_ke_va_than_sai_cau_truc` chấp nhận một cảnh báo có UID hiển thị `None`. Bộ 36 test chưa có trường hợp trộn đó với một UID có chữ. Ở ca E5 đã lưu, quét `results/T-073/e5/su-co/*.json#/canh_bao/*/nhan` cho 4 cảnh báo trong 2 file, cả 4 có `t072_uid` hoặc `alertname`. Đây là lỗi của công cụ đã tái lập bằng dữ liệu kiểm thử. Chưa có bằng chứng nó đã xảy ra trên hệ thống.

**Hậu quả và sửa tối thiểu.** Mã 1 trong §4 vốn biểu thị trạng thái chặn đã xác định. Ở đây chưa có kết quả để nói hai nguồn lệch hay khớp. Cũng chưa có căn cứ chấm bỏ sót hoặc lặp lượt. Đề xuất sắp theo chính bộ ba dùng để so rồi mới gắn UID khi xuất dòng. Giữ giá trị UID rỗng trong JSON. Thử lại hai hàng có A+B ở bảng trên. Không cần đổi cách khớp cảnh báo, ngưỡng cảnh báo hoặc code lab.

### R2. Không thể suy ra bộ gom đã bỏ qua mọi bản tin mà script gắn cờ — KHÔNG CHẶN chạy phép kiểm B13

**Ở đâu.** B13 dòng 159 và phần đáp R3 dẫn `incidents.py:94–100`. Nhận định “bộ gom bỏ các alert này” đúng với trạng thái lạ. Nếu áp cho cả danh sách ví dụ ở cùng câu, kết luận về nguyên nhân có thể sai.

**Bằng chứng.** Gọi `BoGom.nhan` từ `git show 1bd83dc:rca/online/incidents.py`, dùng bộ nhớ cho nơi lưu. Với `alerts=null` hoặc một phần tử có `status=bad`, hàm trả danh sách ca mới rỗng. Với `alerts=[1]`, hàm ném `AttributeError`. Với một alert firing có startsAt hợp lệ, thiếu fingerprint và có `labels={}`, hàm tạo một ca `khong_chay_rca`. Ở `orchestrator.py:216–228`, lời gọi nhận spool nằm ngoài khối bắt lỗi chạy RCA của từng ca. Một tiến trình dừng do đầu vào sai dạng là một giải thích khác với mất kết nối hoặc luật im.

**Hệ quả.** Script trả mã 2 cho các đầu vào chưa xác minh ở trên. Nhánh giữ chứng cứ của B13 đã bảo vệ việc chấm. Đề xuất giới hạn câu dẫn về bộ gom vào đúng trường hợp trạng thái lạ. Nếu gặp thực sự, dùng `orchestrator.out`, offset và file ca để phân xử. Riêng lỗi phân tích không đủ căn cứ xếp hạ tầng để lặp. Không cần sửa bộ gom trong T-076.

## Đối chiếu các lượt trước

| Ý kiến và phản hồi REVIEW-18 | Kết luận độc lập |
|---|---|
| R1 — thư mục không liệt kê được, file spool đã đọc nay mất | **Đúng, đã xử lý về chức năng.** `liet_ke` dùng `os.scandir` và truyền lỗi ra ngoài. Giả `PermissionError` cho spool/sự cố cho mã 2. Một file đã mất có offset 22 cho `spool_da_doc_mat=[{"file":"canh-bao-A5.jsonl","offset":22}]`, mã 2. Spool đọc được và không có file/offset là trường hợp riêng. LOG dòng 2405 ghi nhầm vị trí bổ sung: điều kiện `spool_da_doc_mat` được viết ở **A7 dòng 125**. B9.3 dòng 133 đã gọi cùng hàm và đòi mã 0, nên sai vị trí dẫn không làm mất điều kiện trước tiêm. |
| R2 — C1 còn có thể TERM khi ca đang ghi | **Đúng, đã xử lý.** Ca giả STOP + file sự cố không đọc được + `71 python3 g1_b.py` cho mã 2, `dang_chay=[]` và danh sách con vẫn có tiến trình đó. Nhánh (a) hiện giữ STOP. Với trạng thái đọc được, hết việc, chỉ còn STOP thì mã 1, `chan=["co_STOP"]`, danh sách lỗi và tiến trình con rỗng. Dòng 178 yêu cầu kiểm lại đủ điều kiện ngay trước TERM. Cách này cũng hoãn hoàn tác nếu chỉ hỏng sổ offset. Runbook đã nêu có thể chờ rồi trình Minh, không quy lỗi offset thành bằng chứng G1 đang ghi. |
| R3 — thân và phần tử sai dạng, trạng thái thiếu, đếm dòng trước cửa sổ | **Đúng với các phản ví dụ cũ, đúng một phần về toàn bộ phép xuất kết quả.** Thiếu mảng, mảng null, phần tử không phải object và trạng thái ngoài firing/resolved trong cửa sổ cho mã 2. Hai nguồn đọc được và im cho `0/khop`. Dòng hỏng nhận ở giây 9 trước cửa sổ cho `0/khop` và bộ đếm của nguồn tăng 1. Điểm phụ đã xử lý. Còn trường hợp UID hỗn hợp ở R1 lượt này. Hành vi bộ gom được giới hạn ở R2. |
| N1 — nguồn file trên đĩa tại A2 | **Đúng.** Hai chỉ mục có mã X và đọc được, nhưng liệt kê thư mục bản ném lỗi: gọi `g1_a2` và `g1_c1b` đều trả 2. Khi có dữ liệu, `file_tren_dia` vẫn được lập từ tên file trực tiếp. Điều này bảo vệ cả mốc A2 lẫn phần so sau C1. |

Các sửa được chuyển từ REVIEW-7/9/15/16/17 và T-077 vẫn có đường dùng trong bản 9: tải theo ID ở B8/B14, cửa sổ ghép ở B9.4, danh tính PID ở A7/C1, ảnh chụp quan sát ở B13, tập mới của G1 ở C1b và hoàn tác Git/Grafana ở C2–C6. Minh đã dừng phần PR và bước 9 sau REVIEW-11–13. Bản ghim bước 9 giúp xác định cấu hình của lượt tới.

## Tuân thủ quy trình

Claude là người làm, Codex là người phản biện. STATE và LOG giao đúng lượt. LOG dòng 2401 ghi Claude nhận tóm tắt trước khi tự soát, nên việc hai bên đồng ý không được tính là hai lần phát hiện độc lập. Đã so toàn bộ 32.089 byte của REVIEW-18 gốc đến hết đầu bảng đáp với bản hiện có. Tiền tố khớp SHA-256 đã ghi nhận khi tạo REVIEW-18, phần nối thêm là 4 dòng R1–R3/N1. Có bằng chứng giữ nguyên nhận xét và prompt cũ. Không thấy căn cứ quy thay đổi ngoài phạm vi cho lượt sửa bản 9. Không cần commit để thực hiện lượt kiểm này. Commit bản 9 bây giờ cũng không khôi phục được hai blob Python bản 8 đã thiếu.

Đã rà tên các file định đề xuất sửa trong manifest, plan, bản ghim và SHA256SUMS của T-076 cùng nguồn E5/Q4 liên quan. Không thấy vân tay job nào trong phạm vi đó ghim `kiem/kiem_demo.py`, `kiem/test_kiem_demo.py` hoặc `runbook-online.md` dưới `results/T-076/exp-app/`. Sửa nội dung sẽ đổi hash của chính file sửa, gồm bản script truyền qua stdin. Kết quả thử đã lưu vẫn thuộc phiên bản đã sinh ra chúng.

## Điều đã kiểm và thấy đúng

- `py -3 -B -W always::ResourceWarning -m unittest results/T-076/exp-app/kiem/test_kiem_demo.py` báo **36/36 OK**, không có ResourceWarning. Tính lại SHA-256 theo `results/T-073/e5/SHA256SUMS`, `e5/ca-7577dd5b.SHA256SUMS` và `results/T-070/don/q4/SHA256SUMS`: **52/52, 58/58 và 12/12 khớp**. Hai bản sao build manifest và TSV trong `buoc-9/c5/` khớp `sha256-tren-may.txt`. Tám JSON của `kiem/thu-tren-may/` đọc được. Không thấy manifest truyền nhận riêng cho nhóm này. `bo-nhan-buoc9.json#/chi_bo_nhan_nhe` có 10 mục theo bản script cũ, chưa kiểm được hai bộ nhận hoạt động đồng thời trên bản 9.
- Trong lab, `git log -3 --format="%h %p" t076-demo` xác nhận `eca2064 → 1bd83dc → a7393bc`. `git diff --name-status eca2064 a7393bc` chỉ còn file gỡ contact point. Chưa có căn cứ mới để đổi cặp commit.
- Dữ liệu vào lõi đi từ t̂ do cảnh báo sinh ra, mã ca mờ, trace/log quanh t̂ và metric. V082 chạy cấu hình ghim. `src/m1_ft/chay.py:143–166` áp các thành phần lên đầu vào, chạy lõi rồi xử lý bản ghi hạng. `g1_b.py` xuất hạng đã tính. `service_graph.py` dựng cạnh dịch vụ từ span cha–con và thuộc tính DB/messaging để hiển thị. Script sửa ở lượt này đọc chứng cứ vận hành. Không thấy đường từ UID hiển thị, tên ô tiêm hoặc sổ tiêm vào điểm bất thường, tập ứng viên hay hạng. Không có đối chứng bỏ đồ thị ở bước 10. `trung_sha` chỉ phân xử tính lặp. WHY-109/111 giải thích ghép ca và độ phủ. WHY-112/113 ghi thời điểm chọn cấu hình demo và hook. Sửa mã kiểm không tạo lựa chọn phương pháp mới.
- Phần C6 của SPEC áp tiêu chí đã khóa ở `khai-truoc-e5.json#/tieu_chi/ket_qua_chuc_nang`. Stage tự hồi phục chấm theo quyết định Minh ở `docs/DECISIONS.md:809`. DT18 và hướng dẫn của cô còn yêu cầu đánh giá chất lượng phát hiện, hạng nguyên nhân và vai trò quan hệ. Một ca demo chỉ trả lời phần tích hợp. Riêng P9b, `stage_b.py:137–163` lấy trace/log từ file Collector. Demo tuyến này không xác nhận đọc hai nguồn đó qua API Tempo/Loki. SPEC T-073 dòng 18, 67 đã dành câu hỏi đó cho P9b. Đề xuất giữ kết luận ở đúng tuyến đã dùng. Việc xác nhận tuyến API cần hồ sơ đầu vào của chính tuyến ấy, ngoài lượt phản biện cục bộ này.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. Đã đối chiếu bản sửa và từng phản hồi R1–R3/N1. Phần chuẩn bị có tiến bộ. Tiêu chí xong số 4 của SPEC vẫn cần diễn tập đạt C6 và `results/T-076/exp-app/demo.md` của chính lượt. Các tiêu chí merge, máy 84, bước 9 và tài liệu mở rộng không được nghiệm thu lại ở đây.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-19.md`. Giữ nguyên các bản cũ. Prompt bên dưới để Minh chuyển cho Claude nếu chọn tiếp tục.
3. Đã chạy bộ thử và phản ví dụ trên laptop, kiểm hash, quan hệ commit và phạm vi diff. Không vào máy 84, exp-app, obs hoặc máy tải. Không mở dữ liệu khóa, không phát thực nghiệm, commit hoặc push.
4. **Đề xuất tiếp tục một lượt đáp hẹp về R1.** Nếu Minh duyệt sửa, ưu tiên đổi phép sắp và thêm ca hỗn hợp vào hai file Python, đồng thời giới hạn lời giải thích ở B13 nếu cập nhật runbook. Việc này mất vài giây kiểm cục bộ. Phương án khác là đọc trực tiếp hai nhật ký khi CLI thoát mà không in JSON. Cách đó giữ được chứng cứ nhưng tốn công so từng khóa trong lúc demo. Không cần chạy lại E5 hoặc bước 9. Nếu Claude đồng ý và phép thử hỗn hợp xuất đúng cả khi khớp lẫn khi lệch, đề xuất dừng phần phản biện này.

Đề xuất giữ quyết định phát bước 10 cho Minh sau D2 (kết luận về lab), D4 (phạm vi áp/hoàn tác, cặp commit và push) và D10 (lịch). Dùng cặp commit đã kiểm giúp giữ được đích hoàn tác. Khung khoảng 80 phút cộng phần phải chờ trong §2 là ước lượng. Nếu lịch không đủ, đề xuất dời lượt, giữ nguyên cửa sổ chấm. Khả năng phát hiện và thời điểm mở ca trên bản demo cần chứng cứ của lần phát được duyệt: lịch sử luật, spool, file sự cố và hai mốc B12 mới tách được luật im, tin đến chậm và xử lý/hiển thị chậm. Lượt này không quyết D2, D4, D10 hoặc việc nghiệm thu P9/P10.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/, SPEC.md bản 6. Đầu ra gồm results/T-076/exp-app/runbook-online.md bản 9, kiem/kiem_demo.py, kiem/test_kiem_demo.py và kiem/thu-tren-may/ trong cùng thư mục, cùng cặp commit lab DEMO/HOAN-TAC.
- Công đoạn: người làm đáp REVIEW-19 về phản hồi và bản sửa sau REVIEW-18.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude là người làm, Codex là người phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, results/T-076/exp-app/{runbook-online.md,kiem/,ban-ghim-demo.md,buoc-9/}, results/T-073/{khai-truoc-e5.json,bang-o-e5.md,trien-khai-e5.md,e5/,dap-cx21/}, results/T-070/don/q4/, results/T-077/{README.md,trien-khai.md}, docs/{STATE,MRP,WHY,DECISIONS,LESSONS}.md và các nguồn đề tài trong docs/reference/sources/.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW-7.md, tasks/T-077-don-lab-truoc-demo/{REVIEW.md,REVIEW-2.md}, tasks/T-076-pr17-otel-may-84/{REVIEW-9.md,REVIEW-11.md,REVIEW-12.md,REVIEW-13.md,REVIEW-15.md,REVIEW-16.md,REVIEW-17.md,REVIEW-18.md,REVIEW-19.md} cùng các bảng phản hồi đã có.
- Code và kết quả liên quan: D:/Project/flashticket-rca-lab ở eca2064, 1bd83dc và a7393bc, xem rca/online/, rca/batch/, rca/lib/, observability/, faults/injectors/docker/ và load/controller/. Repo RCA có src/m1_ft/chay_ca.py, các manifest E5/Q4 và blob runbook bản 8 là c5e24437c. Lệnh laptop từ gốc repo là py -3 -B -m unittest results/T-076/exp-app/kiem/test_kiem_demo.py. Không vào máy 84, exp-app, obs hoặc máy tải.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat theo quyền hiện có cho lượt đáp REVIEW-19. Minh chưa duyệt ghi bảng REVIEW-19, LOG, STATE hoặc sửa các file trong lượt đáp.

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

Người làm chỉ điền bảng này và LOG trong quyền được duyệt; không sửa nhận xét hay prompt của người phản biện. Thêm N1, N2… cho điểm tự tìm được, nêu CHẶN/KHÔNG CHẶN và bằng chứng. Để trống cột Minh quyết. Prompt của lượt đáp nằm trong mục LOG mới hoặc chat.

| Điểm | Ý kiến người làm: đúng / đúng một phần / sai / chưa kiểm được; mức | Lý do, bằng chứng, hậu quả và phần còn thiếu | Minh quyết |
|---|---|---|---|
| R1 | **Đúng**; CHẶN | Tái lập trên laptop với bản 9 (A không UID, B có `t072_uid`, cùng `startsAt`, `resolved`): chỉ A hoặc chỉ B → 0/`khop`; A+B ở cả hai bộ nhận hoặc chỉ ở bộ nhận nhẹ → `TypeError` khi sắp `None` với chuỗi ở `kiem_demo.py:481`, không in JSON. Mã thoát của tiến trình khi đó không phải kết quả so. Đã sửa: sắp theo khóa so (`fingerprint`, `startsAt`, `status`), gắn UID khi xuất, giữ `null`. Sau sửa: A+B cả hai → 0/`khop` (2 dòng), chỉ ở bộ nhận nhẹ → 1/`lech` (2 dòng). Test `BoNhan.test_uid_tron_null_va_chu`. Cách khớp, các khóa và code lab không đổi; chỉ thứ tự dòng xuất đổi (theo fingerprint). | |
| R2 | **Đúng**; KHÔNG CHẶN | `incidents.py:94–100` chỉ cho thấy bộ gom bỏ alert không `firing`. Câu B13 bản 9 "bộ gom bỏ các alert này" áp cho cả danh sách dạng sai là quá căn cứ: theo REVIEW-19, alert `firing` thiếu `fingerprint` vẫn mở ca, phần tử không phải object gây lỗi trong vòng đọc. Script không đổi (các dạng đó vẫn mã 2). Đã sửa câu B13 ở bản 10: chỉ nêu điều đã biết, các khả năng khác, cách phân xử (`orchestrator.out`, offset, file ca) và việc lỗi đọc đầu vào không tự là hạ tầng để lặp. | |
| N1 | Tự ghi nhận; KHÔNG CHẶN | Cùng câu quá căn cứ nằm trong bảng phản hồi của người làm ở `REVIEW-18.md` (R3: "bộ gom bỏ các alert này"). Không sửa bản cũ; đính chính ở đây và trong LOG: điều đã kiểm chỉ đúng cho `status` ngoài `firing`. | |

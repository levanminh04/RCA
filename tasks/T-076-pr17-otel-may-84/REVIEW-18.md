# Phản biện T-076 — Kiểm bản sửa runbook 8 trước bước 10

- **Người phản biện** Codex. **Người làm** Claude. Ngày 29/11/2026. SPEC bản 6, P9/P10. Minh cho ghi REVIEW-18.
- **Bản đã kiểm** Runbook từ blob bản 7 `04e68d843` tới bản 8 `c5e24437c`. Script hiện tại `4bf30710a`, kiểm thử `ad5ebfc6f`. Hai mã script và kiểm thử bản 7 ghi trong REVIEW-17 không có trong kho đối tượng Git local (`git cat-file -t 6fe5dab10` và `git cat-file -t f5d755e54` báo “Not a valid object name”). Vì vậy phần kiểm thay đổi hai file này dựa vào tình huống cũ có bằng chứng và hành vi thực của bản mới. Không xác nhận được một diff đầy đủ từng dòng của hai bản script.
- **Tự soát độc lập** Đọc AGENTS, STATE, SPEC, runbook, script, bộ thử và đầu ra gốc. Lần theo hai bộ nhận, bộ gom, điều phối, V082, xuất G1 và đường hoàn tác ở revision lab của demo. Đối chiếu khai trước E5, Q4, bản ghim bước 9, T-077, MRP P9/P10, DT18, hướng dẫn của cô và các lý do, quyết định liên quan. Xác định các trường hợp rỗng, mất nguồn và điều kiện dừng trước khi xét bảng đáp REVIEW-17. Sau đó đối chiếu từng phản hồi và nhật ký.

## Kết luận chung

**Đề xuất tiếp tục phản biện trước khi Minh duyệt dùng bản 8 để chạy bước 10.** Cả 30 kiểm thử đạt. Quy tắc chấm stage tự hồi phục đã có quyết định của Minh. Còn ba trường hợp ảnh hưởng trực tiếp tới việc cho tiêm, dừng bộ điều phối hoặc chấm một lượt là bỏ sót. Các phản ví dụ dưới đây tái lập được trên laptop. Chưa có sự cố tương ứng được ghi nhận trên máy demo.

## Các điểm

### R1. Không liệt kê được nguồn vẫn có thể cho kết quả đạt — CHẶN B9.3, B13 hoặc C1b khi mất nguồn

`kiem/kiem_demo.py:240–260, 305–307, 359–369, 420–435` kiểm thư mục tồn tại rồi dùng `glob`. Thư mục có thể còn nhưng thao tác liệt kê báo lỗi. Python bỏ lỗi này trong `glob`. Riêng phép kiểm offset chỉ duyệt các file tìm được, dù `spool-da-doc.json` còn ghi tên file đã đọc. Bộ đọc thật ở `rca/online/incidents.py:116–130` giữ offset theo tên. Sau Test A5/A7, ít nhất đã có dòng spool của Test.

**Kiểm trên chính các hàm.** Dùng `unittest.mock.patch('os.scandir', side_effect=PermissionError('EACCES'))`. Giữ `isdir=True`, PID/OUT/starttime khớp, không STOP, nguồn đối chiếu khác đọc được. Kết quả:

| Hàm và dữ kiện còn lại | Mã và trường đầu ra |
|---|---|
| `dieu_phoi`, offset lưu `{"canh-bao-A5.jsonl":110}` | 0, `dat`, `spool_chua_doc=[]`, `su_co={}` |
| `bo_nhan`, nhật ký nhẹ không có tin trong cửa sổ | 0, `khop`, `ca_hai=[]` |
| `g1_c1b`, hai chỉ mục và danh sách file ca không tăng so A2 | 0, `dat`, `g1_hoan_tat=[]` |

Đổi lỗi quyền thành **liệt kê thành công nhưng không còn file** có tên trong offset ở phép thử đầu cũng cho `0/dat`. B9.4 còn yêu cầu đếm file sự cố. Phép đếm đó không phát hiện file spool đã mất. C1b chạy bằng sudo nên ít gặp lỗi quyền cục bộ hơn. Lỗi I/O khi liệt kê vẫn khác với một thư mục đã đọc và thực sự rỗng. Khi bản 8 gặp các điều kiện trên, mã 0 không chứng minh được việc đã đọc hết, hai bộ nhận cùng im hay không có ca mới.

**Sửa tối thiểu đề xuất.** Liệt kê trực tiếp các thư mục làm nguồn cho phép kết luận, giữ lỗi hệ thống và trả mã 2 kèm đường dẫn khi liệt kê hỏng. Với `dieu-phoi`, báo thiếu tên trong sổ offset khi file đó đã có byte được đọc nhưng nay mất. Vẫn chấp nhận không sinh ca mới khi đã đọc đủ nguồn. Dùng lại các tình huống trong bảng để thử cục bộ. Không đòi mỗi cửa sổ phải có cảnh báo.

### R2. C1 có thể dừng đúng PID trong lúc một bước còn ghi — CHẶN gửi TERM và chuyển sang C1b trong nhánh chưa xác minh

Runbook C1 dòng 178 yêu cầu thấy đúng tiến trình và chờ danh sách `dang_chay` rỗng. Khi PID còn sống, câu ngay trước `kill` chỉ yêu cầu kiểm lại `cua_luot=true`. Yêu cầu chờ tiến trình con được viết cho nhánh PID đã chết hoặc đổi chủ. Trong `kiem_demo.py:257–273`, file sự cố đọc hỏng không được đưa vào `dang_chay`. Danh sách tiến trình con được in riêng.

**Phản ví dụ.** Gọi `dieu_phoi` với STOP của OUT, đúng PID/OUT/starttime, một file `su-co/bad.json` không giải mã được và `pgrep` trả `71 g1_b.py`. Hàm trả **2**, `cua_luot=true`, `dang_chay=[]`, `tien_trinh_con=["71 g1_b.py"]`, `chua_xac_minh=["su-co:bad.json"]`. Script đã báo đúng sự thiếu bằng chứng. §4 giải thích mã 2 là chưa xác minh và C1 nói mã 1 là dự kiến. Người vận hành dừng ngay ở mã 2 sẽ tránh được lỗi. Tuy vậy, điều kiện gửi TERM trong nhánh (a) chỉ dựa vào danh tính và danh sách ca rỗng. Nếu áp điều kiện nhánh (a) nguyên văn, vẫn có thể gửi TERM trong khi G1 chưa xong. `g1_b.py:180–200` ghi file ca, hai chỉ mục rồi mới xuất đồ thị. C1b lúc đó có thể chụp giữa các lần ghi.

**Sửa tối thiểu đề xuất.** Dùng chính kết quả C1 đang có. Mã 1 do STOP là dự kiến. Khi chưa đọc được trạng thái ca hoặc còn tiến trình con đang ghi cho lượt, giữ STOP, hoãn TERM và C1b. Chờ phần ghi kết thúc hoặc trình Minh nếu nguồn cần để phân xử vẫn hỏng. Kiểm danh tính ngay trước TERM như bản 8. Mã 2 do một nguồn khác, chẳng hạn offset, tự nó không chứng minh có tiến trình đang ghi. Không buộc chờ một file sự cố tự đổi sau khi bộ điều phối đã chết.

### R3. Thân webhook là JSON hợp lệ nhưng thiếu cấu trúc cảnh báo có thể bị tính là im lặng — CHẶN dùng kết quả đó để chấm B13

`kiem_demo.py:392–413, 423–449` đã phát hiện chuỗi hỏng và `than=null`. Nhưng khi thân là object, hàm mặc định `alerts` vắng thành danh sách rỗng và chấp nhận trạng thái cảnh báo bằng `None`. Nguồn thật cho phép phân biệt các trường hợp này. Bộ nhận nhẹ lưu nguyên thân. Bộ nhận chính lưu giá trị trả về từ `json.loads` vào `than`. Việc ghi thành công không xác nhận định dạng cảnh báo (`observability/alert-receiver/bo_nhan.py:21–31`, `rca/online/webhook_receiver.py:83–99`). Bộ gom bỏ qua cảnh báo không có trạng thái firing hoặc resolved (`incidents.py:94–100, 176–188`).

**Kiểm trong RAM.** Gọi `bo_nhan` với cửa sổ epoch `[10,20)`, giờ nhận 16 ở cả hai nguồn. Với `than={}`, kết quả là `0/khop`, `ca_hai=[]`. Với `than={"alerts":null}`, hàm ném `TypeError` trước khi in JSON. Với một cảnh báo có fingerprint `f`, startsAt ở giây 15 và thiếu status, kết quả là `0/khop`, khóa ghi trong `ca_hai` có trạng thái `null`. Việc hai nơi lưu cùng một thân có thể chứng minh giao nhận thân đó. Nó không chứng minh hai nơi cùng im hoặc có một cảnh báo mà bộ gom xử lý được. Đọc lịch sử luật ở B13 vẫn có thể phân xử một lượt cụ thể.

**Sửa tối thiểu đề xuất.** Giữ riêng lỗi cấu trúc khi thiếu mảng cảnh báo, phần tử sai dạng hoặc thiếu trạng thái để đối chiếu. Dùng quy tắc giờ nhận đã có để trả mã 2 cho phần có thể thuộc cửa sổ. Vẫn cho hai nguồn đọc được, thực sự không có bản tin trong cửa sổ, trả kết quả rỗng hợp lệ. Bản 8 còn nói “nhận trước đầu cửa sổ ... chỉ ghi lại”, nhưng dòng 439–442 chỉ xuất nhóm có liên quan. Có thể ghi số dòng cũ bị loại, hoặc sửa câu mô tả. Chi tiết này **KHÔNG CHẶN** chấm cửa sổ.

## Đối chiếu các lượt trước

| REVIEW-17 | Đánh giá phản hồi trên bản 8 | Bằng chứng riêng và giới hạn |
|---|---|---|
| R1, hai loại hạ tầng và stage tự hồi phục | **Đúng** về quyết định chấm | B13 dòng 156, 169 và §5 dòng 200 phân biệt gián đoạn quan sát trong cửa sổ với dịch vụ dừng trước kết quả. Stage đầu lỗi, stage-lại đạt và tuyến chạy hết thì trượt theo tiêu chí bước, ghi riêng kết quả phục hồi, không lặp. Khớp `DECISIONS.md:809`, `khai-truoc-e5.json#/tieu_chi/ket_qua_chuc_nang/loi_xu_ly` và `bang-o-e5.md` §5. Câu “một bước lỗi ... là loại (ii)” ở dòng 160 cần đọc với điều kiện dịch vụ dừng ở dòng 156 và ngoại lệ rõ ở 169. **KHÔNG CHẶN** quyết định stage. |
| R2, trạng thái container | **Đúng** | `so_chup` dòng 90–112 từ chối bản chụp lỗi hoặc thiếu tên bắt buộc, so status và báo container bắt buộc đã ngừng. Hai test của lớp SoChup về exited/thiếu thành phần đạt. Chạy đúng hai danh sách tên ở B13 trên từng bản chụp có sẵn so với chính nó cho 0 ở obs và app. Muốn biết sự kiện xảy ra trong cửa sổ nào vẫn cần giờ sự kiện của lượt. |
| R3, đúng tiến trình và đọc đủ OUT | **Đúng một phần** | A7/B9.3/C1 dùng PID, OUT và trường 22 của stat. Các test cùng G1 khác OUT, starttime đổi và thiếu file offset phân biệt đúng. C1 đã bỏ lệnh dừng theo mẫu tên. Phần không liệt kê được, file đã ghi offset bị mất và điều kiện TERM còn R1, R2 ở trên. Lần so trường 22 trên obs chỉ có ghi nhận trong LOG, thiếu đầu ra gốc. Ca thử cục bộ xác nhận bộ tách chứ chưa xác nhận PID thật của lượt tương lai. |
| R4, đối chiếu hai bộ nhận | **Đúng một phần** | Test hai đầu dò cùng luật/cùng giờ nhưng khác fingerprint phát hiện đúng bản tin thiếu. Thân hỏng dạng chuỗi hoặc null trong cửa sổ trả 2. Còn R1 và R3. Bộ gom nối khoảng cháy theo fingerprint và giây t̂ làm tròn xuống, rồi xử lý firing/resolved riêng. Khóa ở B13 còn giữ nguyên chuỗi startsAt và trạng thái để so bản tin giữa hai bộ nhận. |
| R5, bảo toàn G1 | **Đúng một phần** | A2 khác bộ/bản và thư mục sự cố vắng trả 2. Test trạng thái đồ thị JSON hỏng trả 2, trạng thái lỗi đọc được trả 1 kèm nguyên nhân. Test xuất dở phát hiện file ca có mà thiếu chỉ mục. Còn trường hợp thư mục tồn tại nhưng liệt kê hỏng ở R1. B12 mới là bằng chứng ca mở được. |
| R6, hạn pause và người thực hiện | **Đúng** | Dòng 175–189 đòi số hữu hạn. Test deadline `nan` và phép đọc ném lỗi trả 2. B9.6 chỉ định cùng người dùng B10. `thu-tren-may/sach-app-ban2.json#/nguon/inject_state` ghi uid 1001, ghi được và không có file hạn hỏng. Đó là trạng thái lúc chụp. |
| N1, chữ Việt trên laptop Windows | **Đúng** | Gọi CLI `so-chup` trên hai bản sao cùng `chup-obs.json` với `PYTHONIOENCODING=cp1252`. Kết quả mã 0, stdout giải mã UTF-8 thành một dòng JSON, `ket_luan=khong_doi`, stderr rỗng. Xác nhận đường stdout thật của CLI. |

Các điểm chuyển tiếp từ REVIEW-7/9/15/16 và hai lượt T-077 còn đối chiếu được trên runbook. B8/B14 ràng buộc ID tải. B9.4 dùng thời gian kết thúc cảnh báo và khoảng ghép. A0/A4/C2 có đích Git, kiểm quyền đọc và hoàn tác theo file đã đổi. A1/C3 lưu cấu hình đang phục vụ. A7 cho phép Test mở mới hoặc ghép. B13 báo riêng độ phủ đầu vào bổ sung. A2/C1b so phần tăng thêm của từng chỉ mục. Ba finding trên nêu cụ thể giới hạn còn lại. REVIEW-11–13 thuộc PR và bước 9. Bản ghim và chứng cứ bước 9 xác định cấu hình đã dựng, không thay kết quả diễn tập.

## Tuân thủ quy trình

SPEC, STATE và mục cuối LOG thống nhất vai trò và lượt REVIEW-18. LOG dòng 2309 ghi người làm đã thấy tóm tắt REVIEW-17 trước khi tự soát. Vì vậy không coi sự đồng ý của hai bên là hai lượt kiểm độc lập. LOG ghi phạm vi Minh duyệt, kiểm thử, tệp chạy thử mới và giới hạn khi thử starttime. Quyết định stage đã được Minh duyệt ghi riêng ở cuối LOG và `docs/DECISIONS.md`. Không còn chờ ghi quyết định này. Chưa thấy căn cứ gán một thay đổi ngoài phạm vi cho lượt sửa. Có nhiều thay đổi chưa commit từ các lượt khác nhau.

Trước khi đề xuất sửa tiếp, đã rà các manifest, SHA256SUMS, bản ghim và plan của T-076 cùng nguồn E5/Q4 liên quan. Không thấy chúng ghim ba file đề xuất sửa dưới `results/T-076/exp-app/`: `runbook-online.md`, `kiem/kiem_demo.py`, `kiem/test_kiem_demo.py`. Sửa nội dung sẽ đổi mã blob của đúng file đó và thay bản script chạy qua stdin. Đầu ra chạy thử cũ vẫn thuộc bản đã sinh chúng. Các đề xuất không đòi đổi lab, đầu vào V082 hoặc manifest E5. Quyền sửa các file trong một lượt tiếp theo thuộc Minh.

## Điều đã kiểm và thấy đúng

- `py -3 -B -W always::ResourceWarning -m unittest results/T-076/exp-app/kiem/test_kiem_demo.py` báo **30/30 OK**, không có ResourceWarning. Đọc 8 JSON dưới `kiem/thu-tren-may/`. Đếm `#/container` được 6 tên ở obs, 14 ở app. Đối chiếu đủ ba danh sách `#/tap` của từng `g1-a2-dev-*.json` được 28 mã ở p7, 28 ở V071 và 53 ở V082, các danh sách trong từng bản bằng nhau. `bo-nhan-buoc9.json#/chi_bo_nhan_nhe` có 10 mục của bản kiểm cũ. Không thấy manifest truyền nhận riêng cho nhóm 8 file. Đó là nội dung bản sao local, chưa chứng minh hai bộ nhận của lượt mới chạy đồng thời.
- Tính lại SHA-256 từng đường dẫn trong `results/T-073/e5/SHA256SUMS`, `e5/ca-7577dd5b.SHA256SUMS` và `results/T-070/don/q4/SHA256SUMS` được **52/52, 58/58, 12/12** khớp. Bản khai trước khớp hash khóa ở LOG T-073 dòng 154. Hai bản sao `buoc-9/c5/{build-manifest.json,t076b-trien-khai-1.tsv}` khớp `sha256-tren-may.txt`. Trong lab, `git log -3 --format="%h %p" t076-demo` cho đúng D3 → DEMO → HOAN-TAC. `git diff --name-status eca2064 a7393bc` chỉ còn tệp gỡ contact point. Thay đổi trên DEMO nằm trong provisioning và dashboard.
- Trên đường gọi thật, Grafana phát cảnh báo, bộ gom lấy t̂ từ startsAt. Stage lấy gói bằng mã ca mờ và t̂. V082 dùng cửa sổ, tín hiệu và cấu hình đã ghim. G1 đọc hạng đã có rồi bổ sung đồ thị để hiển thị. Sổ tiêm được dùng khi chấm. Không thấy script kiểm hay nhãn ô đi vào tập ứng viên hoặc điểm xếp hạng qua đường này. `e5/su-co/bbc0a6d44f.json#/ket_qua/trung_sha` xác nhận tính lặp của ca E5. Nó không đo độ đúng của hạng hoặc mức đóng góp của quan hệ đồ thị. Lượt sửa không chọn thuật toán mới. WHY-109 giải thích ghép ca, WHY-111 tách độ phủ, WHY-112/113 phân biệt cấu hình chọn trước build với các sửa chọn sau quan sát. Tiêu chí E5 đã khóa trước kết quả. Minh xác nhận cách áp dụng cho stage ở demo trước bước 10.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. Đã kiểm đầu ra gốc, đường thực thi, tiêu chí SPEC và bảy phản hồi R1–R6/N1. Tiêu chí xong số 4 của SPEC còn cần diễn tập đạt C6 và `results/T-076/exp-app/demo.md`. Hiện chưa có file đó. Tiêu chí 1–2 liên quan tới merge và máy 84. Tiêu chí 3 có bản ghim và hồ sơ bước 9. Tài liệu của tiêu chí 5 đã có ở `results/T-076/mo-rong-may-84.md`. Lượt này không nghiệm thu lại các phần đó.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-18.md`. Bảng đáp dành cho Claude. Prompt bên dưới để Minh chuyển thủ công.
3. Đã kiểm bộ thử, các phản ví dụ trong RAM, bản chụp, hash và diff Git trên laptop. Không truy cập máy 84, exp-app, obs, máy tải hay dữ liệu khóa. Không phát thực nghiệm, commit hoặc push.
4. **Đề xuất Minh tiếp tục một lượt đáp tập trung vào R1–R3 và hoãn duyệt phát bước 10.** Nếu Minh đồng ý với bằng chứng, đề xuất sửa ba file đã nêu. Các sửa phân biệt được bằng ca cục bộ trong vài giây. Mặt trái là nguồn gián đoạn có thể khiến một lượt phải chờ hoặc để chưa chấm. Phương án hẹp hơn là Minh giữ bản script và yêu cầu người vận hành đọc trực tiếp ba nguồn khi gặp lỗi. Tuy nhiên ở R1 và R3 mã 0 có thể che luôn dấu hiệu để kích hoạt cách xử lý đó.

D2 thuộc Minh sau đối chiếu T-077. Đề xuất giữ hai commit local cho tới khi Minh quyết D2/D4 và duyệt phạm vi §3, §3.2. D10 nên dùng khung thời gian ước lượng có phần chờ như §2. Nếu lịch không đủ thì dời lượt, không rút cửa sổ chấm. Nhánh chạy thật, độ trễ hiển thị và hoàn tác còn phụ thuộc dữ liệu của chính lần phát. Nền không phát cảnh báo, mất thông tin ở bộ nhận và ca xếp hàng chậm có hậu quả khác nhau. Chỉ nhật ký luật, spool, tiến trình, file ca và hai mốc B12 của lượt được duyệt mới phân xử được. Chi phí lượt sống theo §2 khoảng 80 phút cộng thời gian chờ. Không cần lặp E5 hoặc bước 9 để kiểm ba lỗi cục bộ. DT18 và hướng dẫn của cô còn yêu cầu đánh giá chất lượng phát hiện, chẩn đoán và tác dụng của đồ thị. Một lượt diễn tập chỉ có thể xác nhận phần tích hợp trên cấu hình demo.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/, SPEC.md bản 6. Đầu ra gồm results/T-076/exp-app/runbook-online.md bản 8, kiem/kiem_demo.py, kiem/test_kiem_demo.py và kiem/thu-tren-may/ trong cùng thư mục, cùng cặp commit lab DEMO/HOAN-TAC.
- Công đoạn: người làm đáp REVIEW-18 về phản hồi và bản sửa sau REVIEW-17.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude là người làm, Codex là người phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, results/T-076/exp-app/{runbook-online.md,kiem/,ban-ghim-demo.md,buoc-9/}, results/T-073/{khai-truoc-e5.json,bang-o-e5.md,trien-khai-e5.md,e5/,dap-cx21/}, results/T-070/don/q4/, results/T-077/{README.md,trien-khai.md}, docs/{STATE,MRP,WHY,DECISIONS,LESSONS}.md và các nguồn đề tài trong docs/reference/sources/.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW-7.md, tasks/T-077-don-lab-truoc-demo/{REVIEW.md,REVIEW-2.md}, tasks/T-076-pr17-otel-may-84/{REVIEW-9.md,REVIEW-11.md,REVIEW-12.md,REVIEW-13.md,REVIEW-15.md,REVIEW-16.md,REVIEW-17.md,REVIEW-18.md} cùng các bảng phản hồi đã có.
- Code và kết quả liên quan: D:/Project/flashticket-rca-lab ở eca2064, 1bd83dc và a7393bc, xem rca/online/, rca/batch/, rca/lib/, observability/, faults/injectors/docker/ và load/controller/. Repo RCA có src/m1_ft/chay_ca.py, các manifest E5/Q4 và blob runbook bản 7 là 04e68d843. Lệnh laptop từ gốc repo là py -3 -B -m unittest results/T-076/exp-app/kiem/test_kiem_demo.py. Không vào máy 84, exp-app, obs hoặc máy tải.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat theo quyền hiện có cho lượt đáp REVIEW-18. Minh chưa duyệt ghi bảng REVIEW-18, LOG, STATE hoặc sửa các file trong lượt đáp.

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
| R1 | **Đúng**; CHẶN | Tái lập trên laptop với bản 8: giả `os.scandir` lỗi quyền thì `glob` trả `[]`, `bo_nhan` mã 0 `khop`; xóa file spool còn tên trong `spool-da-doc.json` (offset > 0) thì `dieu_phoi` không báo gì (`spool_chua_doc=[]`, `chua_xac_minh=[]`). Đã sửa: hàm `liet_ke` gọi thẳng `os.scandir`, không nuốt lỗi; lỗi liệt kê → mã 2 kèm tên thư mục, ở cả 6 chỗ từng dùng `glob` (`dieu_phoi` ×2, `tim_test`, `ba_tap`, `g1_c1b`, `bo_nhan`); `dieu_phoi` báo `spool_da_doc_mat` → mã 2. Thư mục rỗng thật với sổ offset rỗng vẫn mã 0. Test `DieuPhoi.test_liet_ke_loi`, `test_file_spool_da_doc_mat`, `TimTest.test_liet_ke_loi`, `G1.test_liet_ke_loi`, `BoNhan.test_liet_ke_va_than_sai_cau_truc`. Runbook B9.3 nêu điều kiện mới. | |
| R2 | **Đúng**; CHẶN | Script đã trả mã 2 cho phản ví dụ (STOP + `su-co/bad.json` + `g1_b.py` còn chạy), nhưng runbook C1 nhánh (a) chỉ đòi `cua_luot` và hết `dang_chay` trước TERM. Bộ điều phối vẫn đọc spool khi có STOP (`orchestrator.py:216–228`); `g1_b.py:180–200` ghi file ca, hai chỉ mục rồi mới xuất đồ thị. Đã sửa runbook: chỉ TERM khi lần `dieu-phoi` ngay trước đó trả mã đúng 1, `chan` = [`co_STOP`], `chua_xac_minh` rỗng, `tien_trinh_con` rỗng, `cua_luot` = true; mã 2 → giữ STOP, không TERM, không C1b, chờ rồi chạy lại, nguồn vẫn hỏng thì trình Minh. Script không đổi ở điểm này; test `DieuPhoi.test_c1_con_ghi` ghi cả phản ví dụ và trạng thái được dừng. | |
| R3 | **Đúng**; CHẶN (ý phụ về "chỉ ghi lại": đúng, KHÔNG CHẶN) | Tái lập với bản 8: `than={}` → 0/`khop`; `{"alerts":null}` → `TypeError` trước khi in JSON; alert thiếu `status` → 0/`khop` với trạng thái `null`. Đã sửa `tin_trong`: thân thiếu mảng `alerts` hoặc `alerts` không phải danh sách, phần tử không phải object, `status` không phải `firing`/`resolved` (bộ gom bỏ các alert này, `incidents.py:94–100`) → nhóm không xác định, theo quy tắc giờ nhận đã có; `bo_nhan` thêm dòng JSON không phải object, `labels` sai kiểu; thêm trường đếm `bo_qua_truoc_cua_so_<nguồn>` để khớp câu "chỉ đếm" ở B13. Hai nguồn đọc được và không có tin → mã 0. Test `BoNhan.test_liet_ke_va_than_sai_cau_truc` (5 thân sai, dòng không phải object, trường hợp hợp lệ) và câu cuối `test_lech_va_khop`. | |
| N1 | Tự tìm; CHẶN cùng R1 | `ba_tap` (dòng 305 bản 8) liệt kê file ca G1 bằng `glob`; lỗi liệt kê cho A2 ghi `file_tren_dia=[]` mà vẫn `dat`, làm hỏng mốc so của C1b (C1b khi đó ra lệch, không ra đạt giả). Đã sửa cùng R1: `ba_tap` dùng `liet_ke`, lỗi → mã 2 ở cả `g1-a2` và `g1-c1b`. Test `G1.test_liet_ke_loi`. `sach` dùng `os.listdir` (ném lỗi), không bị ảnh hưởng. | |

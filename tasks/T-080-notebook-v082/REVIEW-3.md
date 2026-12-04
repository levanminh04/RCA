# Phản biện T-080 — lượt 3

- **Người phản biện:** Codex — **Ngày:** 04/12/2026.
- **Công đoạn:** kiểm lại phản hồi và sửa; P9/P10, ngoài G0–G4; bản `REVIEW-3.md`.
- **Mốc đã đọc:** HEAD `5ff906174`; SPEC bản 3 và working tree hiện tại.
- **Đã đọc:** AGENTS, STATE, SPEC, các mục phiên 1 trong LOG; phần liên quan của MRP, WHY, DECISIONS, LESSONS; DT18, hướng dẫn của cô; mẫu REVIEW và prompt bàn giao. Đã đối chiếu bản chụp `goc-12/src/{m1,m1_ft,p3}`, mã trong repo, nguồn T-044/T-064/T-066/T-078/T-079, hai bản phản biện và bảng phản hồi.
- **Tự soát độc lập:** đọc nguồn, mã và đầu ra gốc; kiểm manifest, phụ thuộc, đường dựng đầu vào và luồng tính toán trước khi đọc kết luận hai lượt trước.

## Kết luận chung

**Không có lỗi đáng kể mới. Hai điểm CHẶN của lượt 2 đã được xử lý đúng ở mức kế hoạch trong SPEC bản 3. Tôi đề xuất dừng phản biện SPEC.**

Notebook, môi trường và gói T-080 chưa được tạo. Vì vậy, chưa xác nhận đạt các tiêu chí thực thi hoặc tái lập trên laptop/Kaggle. Phạm vi trình bày phù hợp yêu cầu Minh và phần minh họa của DT18/cô; không bổ sung bằng chứng về hiệu quả phương pháp hay trả lời xong RQ3/RQ5.

## Các điểm

Không có finding mới cần Minh duyệt sửa.

## Đối chiếu các lượt trước

| Điểm | Đánh giá hiện tại | Bằng chứng và trạng thái |
|---|---|---|
| Lượt 1, R1 — thiếu phụ thuộc | **Đúng; đã xử lý ở mức kế hoạch.** | SPEC khai đủ `p3`, thư viện ghim và môi trường riêng. Đã lần chuỗi nhập `m1_ft.chay` → `m1.chuoi` → `e3`/`hop_dong` → `drain3`, `p3.ban_ghi`, `p3.nezha`, `p3.selector`. Chưa xác nhận nạp thành công trong môi trường mới. |
| Lượt 1, R2 — SHA tuyệt đối và chỉ so thứ hạng | **Đúng; đã xử lý ở mức kế hoạch.** | SPEC giữ báo SHA, đồng thời so cờ, lớp, kế thừa, tầng, nhóm hòa, thứ tự và số thực. Phản hồi ban đầu suy x86 không thể trùng byte là mạnh hơn bằng chứng; bản 3 đã thu hẹp đúng thành các lượt lệch đã quan sát. Mặt trái của phương án được chọn: chỉ xác nhận tương đương theo trường, không xác nhận trùng byte hoặc nguyên nhân sai khác. |
| Lượt 1, N1 — lấy thêm dữ liệu khi H8 dựng lại đầu vào | **Đúng một phần ở bản trước; hiện đã xử lý.** | Ý về phụ thuộc đúng; tên trường ban đầu sai. SPEC hiện dùng `#/h8_adapter/doi_goi` tại cả hai vị trí. `chay_ca.py` dùng điều kiện này để chuyển sang đường `doi_moc.dung_dau_vao`, đọc manifest, dữ liệu thô và cấu hình P7. Chưa biết ca nào trong sáu ca cần nhánh này; bước 1 đã khai phép kiểm. |
| Lượt 1, N2 — kiểm summary trước khi dùng mốc so | **Đúng; đã bổ sung.** | Bước 1 kiểm `trung_sha`, mã nguồn, cấu hình và hash đầu ra. Đây vẫn là việc phải làm trên sáu gói, chưa phải bằng chứng các gói đã hợp lệ. |
| Lượt 1, N3 — nguồn T-078 | **Đúng; đã sửa.** | SPEC dẫn trực tiếp `results/T-078/ket-qua-kiem.md`; file tồn tại và có đầu ra kiểm đi kèm. |
| Lượt 2, R1 — phạm vi kết luận trên Kaggle | **Đúng; đã xử lý.** | [SPEC.md:124](D:/RCA-flashticket/tasks/T-080-notebook-v082/SPEC.md:124) tách laptop và Kaggle. Nhánh Kaggle có lệch ghi rõ “không xác nhận tái lập trên Kaggle”. Mục C báo kết quả thực tế, không ấn định trước rằng không trùng byte. Nhánh bản trình bày có giới hạn được giữ theo duyệt sửa bản 3 trong LOG. |
| Lượt 2, R2 — sai tên trường summary | **Đúng; đã xử lý.** | Bản chụp `m1_ft/chay_ca.py` ghi `tom['h8_adapter'] = h8a`. Summary T-066 đã kiểm hash có `#/h8_adapter/doi_goi`, không có khóa ngoài cùng `h8a`. SPEC không còn định vị cũ. |

Đã tính lại ví dụ số học của hai lượt trước:

- Hai file dưới `results/T-064/cham/dau-ra-dev2/V061-V032+H8a/46aab4be/` và `results/T-064/kiem/luot5/laptop-kiem/out/dev2/d0/V061-V032+H8a/46aab4be/`, cùng tên `method-output-1.json`, đều khớp `manifest-3.json`.
- Duyệt JSON đệ quy: **11 giá trị số lệch**, không có sai khác cấu trúc hoặc giá trị rời rạc. Sai số tương đối đối xứng lớn nhất là `3.5697827244962694e-14`.
- Tại `#/blocks/2/key/2`: `0.17025408739383704` và `0.17025408739383707`.

Kết quả này hỗ trợ việc dùng phép so theo trường. Nó không chứng minh trước kết quả sáu ca T-080.

## Tuân thủ quy trình

- Vai trò Claude làm, Codex phản biện khớp SPEC và STATE.
- LOG ghi Minh duyệt sửa bản 3; nội dung hiện tại khớp gói sửa R1/R2 đã ghi. Không thấy thay ngưỡng hoặc đổi phương pháp trong bản sửa này.
- Người làm giữ lịch sử các lượt, nối LOG và chỉ điền bảng phản hồi; cột “Minh quyết” còn trống.
- Chưa có notebook hoặc kết quả thực hiện T-080. Không coi việc chưa có các đầu ra ấy là lỗi hiện tại.
- Các thay đổi có sẵn trong working tree giữ nguyên qua phiên. Không có bằng chứng đủ để quy chúng cho việc ghi vượt quyền của T-080.
- Quyết định T-080 chưa có mục trong DECISIONS, đúng như LOG đã khai. Nội dung duyệt đang có trong SPEC/LOG; việc lưu chính thức vẫn cần người làm xử lý theo quyền được Minh cho phép.
- Lượt này không sửa LOG/STATE, bản phản biện cũ hoặc mã; không chạy thực nghiệm, tải dữ liệu hay đọc dữ liệu khóa.

## Điều đã kiểm và thấy đúng

**Toàn vẹn nguồn.** Phép kiểm chỉ đọc bằng Node.js cho kết quả:

```text
Bản chụp: 58/58 file Python khớp manifest; gồm 56 file ngoài tests.
Hash cây m1 + m1_ft: khớp bản phương pháp SPEC viện dẫn.
6/6 file nguồn T-044/T-064 được đối chiếu: khớp manifest.
10/10 mục trong SHA256SUMS của T-066/e2e-001: khớp.
```

Sáu file nguồn gồm requirements, freeze, cấu hình V082, đáp án dev3, hồ sơ chọn và báo cáo kiểm tuyến laptop. Không có lệch hash trong phần được dùng làm bằng chứng.

**Đường tính toán.** E1 dùng quan hệ cha–con để tính thời gian tự thân; E2 tạo và gán bằng chứng cạnh; E5 dùng cạnh cùng lớp kênh để chuyển từ `F_raw` sang `F_I` trước xếp hạng. Tập ứng viên dựa vào inventory và kênh quan sát được. H5 hậu xử lý thứ hạng theo điều kiện liveness. Đây là vai trò tính toán của quan hệ, chưa phải bằng chứng quan hệ cải thiện hiệu quả.

Đã đọc cách xử lý đơn vị thời gian, span gốc/rỗng, bản lặp, alias metric, giá trị không hữu hạn và điều kiện H5/H8. API phương pháp không nhận nhãn. Chưa có notebook để kiểm việc đọc nhãn ở ô chấm; tiêu chí này còn phải kiểm khi triển khai.

**Sổ ca và số dẫn.** Tái đếm các dòng `A`/`B` trong `results/T-079/kiem/tien-do-1.out`, ghép theo cửa sổ đã khai, được 10 ô lỗi, 8 sự cố trong cửa sổ và 4 trường hợp hạng 1 đúng. Số **4/10** khớp bảng đang được SPEC dẫn. Phép đếm này dùng hạng 1, không dùng trường `verdict` rỗng của transcript.

Bốn mã ca trực tuyến có trong transcript. Hai mã ca chế độ (a) được đối chiếu tại `results/T-079/simplerca/a-ket-qua.jsonl`, nối theo `t` với các dòng `A`: `59bb0a34` → PAUSE-PAYMENT; `4622d5ce` → BINH-THUONG. Đây là đối chiếu sổ đã lưu, không thay kiểm gói gốc và hash hai đầu ở bước 1.

**Căn cứ lựa chọn.** DECISIONS ghi Minh chọn V082; WHY phân biệt lựa chọn trên dev với yêu cầu của DT18/cô. Ngưỡng H5/H8 và giới hạn của chúng không phải yêu cầu trực tiếp từ giảng viên. Bản notebook chính không cần bổ sung đối chứng để trình bày cơ chế đã chốt; nó cũng không thay nghĩa vụ đánh giá đã nêu trong MRP.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. **Đã làm:** tự soát nguồn và kế hoạch; kiểm từng phản hồi cùng bản sửa; lần phụ thuộc, đầu vào, đồ thị và thứ hạng; đối chiếu số lịch sử.
2. **File:** không sửa file bằng công cụ, không commit. Câu trả lời này dành để lưu vào `tasks/T-080-notebook-v082/REVIEW-3.md` qua `codex exec -o`.
3. **Kiểm:** hash manifest, hash cây mã, so JSON lịch sử, tái đếm transcript và đối chiếu sáu mã ca đều cho kết quả nêu trên. Python venv không khởi động được trong môi trường công cụ hiện tại; không coi đây là lỗi phương pháp. Không chạy notebook hoặc phương pháp mới.
4. **Còn mở và điều cần Minh quyết:**
   - **Đề xuất dừng phản biện SPEC bản 3.** Hai điểm CHẶN đã được sửa; không còn phản đối chưa xử lý ảnh hưởng quyết định triển khai kế hoạch. Mặt trái là dừng ở mức kiểm kế hoạch, chưa xác nhận chạy được. Tiếp tục review giấy không thay các đầu ra còn thiếu.
   - Khả năng tái lập sáu ca còn thiếu môi trường, gói đầu vào và đầu ra chạy lại. Các khả năng là đạt, lệch số thực trong ngưỡng hoặc lệch vượt tiêu chí. Bước 0–1, 4–6 đã khai sẽ phân xử; đề xuất thực hiện đúng kế hoạch, không chạy thêm ngoài phạm vi.
   - Soát dữ liệu nhạy cảm và xác nhận Kaggle chưa làm. Đề xuất giữ các bước duyệt/kiểm đã có trong SPEC; chưa có dữ kiện để chọn che hay giữ nguyên dữ liệu.
   - Nguyên nhân lệch số học lịch sử chưa tách được thư viện/build khỏi nền máy vì các yếu tố này cùng khác giữa hai phía. Đọc thông tin build đã lưu có thể thu hẹp giải thích; muốn quy nguyên nhân còn cần phép so kiểm soát môi trường, chưa đủ dữ kiện ước lượng chi phí. Đề xuất chỉ báo sai khác quan sát được, không mở phép chạy ấy trong T-080 vì kết luận theo trường không phụ thuộc việc quy nguyên nhân.

Minh quyết dừng hoặc tiếp tục. Dừng phản biện không tự nghiệm thu T-080, đóng task hay mở dữ liệu.

## Prompt bàn giao cho người làm

Phạm vi lượt đáp dưới đây là chỉ đọc và trả lời trong chat; không suy quyền ghi thêm từ prompt bàn giao.

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md (bản 3).
- Công đoạn: người làm đáp phản biện.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md (bản 3), tasks/T-080-notebook-v082/LOG.md (phiên 1, tiếp, tiếp 2, tiếp 3).
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md, tasks/T-080-notebook-v082/REVIEW-2.md và tasks/T-080-notebook-v082/REVIEW-3.md, theo thứ tự thời gian.
- Code và kết quả liên quan: bản chụp mã D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft,p3}; src/m1, src/m1_ft trong repo; results/T-044/requirements-m1.txt; results/T-044/freeze-m1.txt; results/T-044/manifest.json; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-064/kiem/luot5/laptop-kiem/; results/T-064/manifest-3.json; D:/RCA-archive/hash-lists/exp-obs-m1ft-inputs.sha256; results/T-078/ket-qua-kiem.md; results/T-079/; results/T-066/e2e-001/v082-summary.json; results/T-066/e2e-001/SHA256SUMS. Môi trường dự kiến: D:/RCA-ext/envs/T-080-nb (chưa dựng).
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat; không sửa file nào.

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
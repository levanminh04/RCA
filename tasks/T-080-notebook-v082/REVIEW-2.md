# Phản biện T-080 — lượt 2

- **Người phản biện:** Codex — **Ngày:** 04/12/2026.
- **Công đoạn:** kiểm lại phản hồi và sửa; P9/P10, ngoài G0–G4; bản `REVIEW-2.md`.
- **Mốc đã đọc:** HEAD `5ff906174`; SPEC bản 2 và working tree hiện tại.
- **Đã đọc:** AGENTS, STATE, SPEC, LOG hai mục phiên 1; MRP phần mục tiêu và phạm vi liên quan; LESSONS; WHY và DECISIONS liên quan đến P7/V082; DT18, hướng dẫn của cô; mẫu REVIEW và prompt bàn giao. Đã lần mã chụp `goc-12/src/{m1,m1_ft,p3}`, cấu hình và hồ sơ T-064, bằng chứng T-066, T-078, T-079.
- **Tự soát độc lập:** kiểm nguồn, mã, manifest và đầu ra gốc trước khi đọc `REVIEW.md` cùng bảng phản hồi. Không dùng LOG thay bằng chứng trên file.

## Kết luận chung

Bản 2 đã xử lý thiếu phụ thuộc và bổ sung phép so theo trường phù hợp hơn phép so SHA tuyệt đối. Còn hai điểm cần chỉnh: phạm vi kết luận khi Kaggle có sai khác, và tên trường dùng để quyết định lấy dữ liệu dựng lại đầu vào.

Hai điểm này chưa chứng minh notebook chạy sai. Notebook và môi trường T-080 chưa được tạo; chưa có căn cứ nghiệm thu các tiêu chí thực thi.

## Các điểm

### R1. Nhánh chấp nhận sai khác trên Kaggle vẫn dẫn tới kết luận tương đương — CHẶN kết luận tái lập trên Kaggle

- **Ở đâu:** [SPEC.md:122](/D:/RCA-flashticket/tasks/T-080-notebook-v082/SPEC.md:122), câu kết tại dòng 124; đối chiếu mục Kiểm đúng đắn tại dòng 106–111.
- **Sai gì:** tiêu chí 5 cho phép hai nhánh:
  > “6/6 tương đương theo trường, **hoặc** phần lệch đã được báo Minh và ghi rõ trong notebook.”

  Nhưng câu sau lại kết luận rằng đạt các tiêu chí nghĩa là notebook trình bày đúng bản đã chạy “ở mức tương đương theo trường”, không giới hạn môi trường.

- **Bằng chứng và phản ví dụ:** giả sử laptop đạt 6/6, còn Kaggle lệch một cờ và notebook báo rõ. Nhánh sau của tiêu chí 5 vẫn được đáp ứng. Tuy nhiên, đầu ra Kaggle không đạt tiêu chí trường rời rạc phải bằng nhau tại dòng 107. Việc báo sai khác không chứng minh tương đương.
- **Phần có thể phản bác:** dòng 110 đã yêu cầu dừng khi trường rời rạc lệch hoặc số thực vượt ngưỡng. Quy định này giúp ngăn tiếp tục khi so không đạt. Nhưng tiêu chí 5 và câu kết vẫn chưa phân biệt giao bản có giới hạn với xác nhận tái lập trên Kaggle.
- **Bước và quyết định chịu ảnh hưởng:** mâu thuẫn trong điều kiện kết luận khi nghiệm thu bước 6. Không chặn dựng môi trường hay lấy dữ liệu.
- **Đề xuất sửa tối thiểu:** giữ nhánh báo sai khác mà Minh đã duyệt, nhưng ghi rõ:
  > “Laptop chỉ được kết luận tương đương khi đạt tiêu chí 1. Kaggle chỉ được kết luận tương đương khi đạt phép so 6/6. Nếu Kaggle có sai khác được báo, đó là bản trình bày có giới hạn; không xác nhận tái lập trên Kaggle.”

  Phần C phải báo kết quả đo thực tế, thay vì ấn định trước rằng đầu ra không trùng byte. Câu “Trùng byte không đạt được trên x86” ở dòng 22 cũng nên thu hẹp thành “đã có các lượt x86 lệch byte với obs”.

  Tôi đề xuất cách này vì giữ phạm vi đã duyệt và không đổi ngưỡng. Mặt trái là có thể giao bản trình bày mà chưa xác nhận tái lập trên Kaggle. Phương án khác là bắt buộc Kaggle đạt 6/6 mới xong; đó là lựa chọn Minh cần quyết nếu muốn bỏ nhánh ngoại lệ.

### R2. Điều kiện lấy thêm dữ liệu H8 đọc sai tên trường trong summary — CHẶN bước 1 theo chỉ dẫn hiện tại

- **Ở đâu:** [SPEC.md:45](/D:/RCA-flashticket/tasks/T-080-notebook-v082/SPEC.md:45) và [SPEC.md:92](/D:/RCA-flashticket/tasks/T-080-notebook-v082/SPEC.md:92).
- **Sai gì:** SPEC yêu cầu đọc `h8a.doi_goi` trong `summary.json`. `h8a` là tên biến nội bộ của runner. Trường được ghi ra JSON là `h8_adapter`.
- **Bằng chứng:**
  - Bản chụp `m1_ft/chay_ca.py:139–144` ghi:
    ```python
    if h8a is not None:
        tom['h8_adapter'] = h8a
    ```
  - File đã kiểm hash `results/T-066/e2e-001/v082-summary.json` có `#/h8_adapter/doi_goi`; không có khóa ngoài cùng `h8a`.
  - Lệnh kiểm trên JSON:
    ```text
    summary top has h8a: False
    summary /h8_adapter/doi_goi: False
    ```
  - `m1_ft/doi_moc.py::dung_dau_vao` đọc manifest, raw trace, raw log và cấu hình P7 khi dựng lại. Vì vậy điều kiện này quyết định phần đầu vào cần lấy thêm.
- **Bước và quyết định chịu ảnh hưởng:** lỗi chỉ dẫn trong kế hoạch lấy dữ liệu. Đọc trực tiếp khóa đã khai sẽ lỗi; dùng giá trị mặc định có thể bỏ qua nhánh lấy thêm dữ liệu khi gói đã đổi. **Chưa có bằng chứng ca nào trong sáu ca đang cần nhánh này.**
- **Phần có thể phản bác:** người triển khai có thể nhận ra tên biến khi đọc runner; phép so bước 4 cũng có thể phát hiện sai khác. Điều đó không làm định vị JSON hiện tại đúng.
- **Đề xuất sửa tối thiểu:** tại hai chỗ trên, thay bằng con trỏ `#/h8_adapter/doi_goi`. Không đổi runner hoặc mã phương pháp. Giữ lịch sử nhận xét N1; LOG chỉ nối đính chính sau khi Minh duyệt.

  Tôi đề xuất sửa định vị trong SPEC. Mặt trái chỉ là cần thêm một bản sửa SPEC; tự suy lại điều kiện trong script sẽ để tài liệu được duyệt khác với cách thực hiện.

## Đối chiếu các lượt trước

| Điểm lượt trước | Đánh giá hiện tại | Bằng chứng và trạng thái |
|---|---|---|
| R1 — thiếu `p3` và `drain3` | **Đúng; đã xử lý ở mức kế hoạch.** | Bản 2 đóng gói cả `p3`, khai thư viện ghim và môi trường riêng. Đã lần chuỗi import tới `p3.selector`. Chưa dựng môi trường nên chưa xác nhận chạy độc lập. |
| R2 — SHA tuyệt đối và chỉ so thứ hạng | **Đúng; sửa đúng một phần.** | So cờ, E5, tầng, khối, thứ tự và số thực giải quyết phần chính. Phạm vi kết luận khi Kaggle không đạt còn vướng R1 của lượt này. Nhận định trong phản hồi rằng x86 khiến tiêu chí không thể đạt trên cả laptop/Kaggle mạnh hơn bằng chứng các lượt cũ. |
| N1 — lấy thêm dữ liệu khi H8 dựng lại đầu vào | **Đúng một phần.** | Đường phụ thuộc đã được bổ sung đúng về ý nghĩa; tên trường JSON chưa đúng, theo R2 của lượt này. |
| N2 — kiểm summary trước khi dùng mốc so | **Đúng; đã bổ sung vào kế hoạch.** | Bước 1 kiểm mã, cấu hình, `trung_sha` và hash đầu ra. Đây là kiểm dự kiến, chưa phải bằng chứng sáu gói đã hợp lệ. |
| N3 — nguồn giới hạn T-078 | **Đúng; đã sửa.** | Bản 2 dẫn trực tiếp `results/T-078/ket-qua-kiem.md`. |

Đối chiếu độc lập ví dụ của R2 lượt trước:

- Hai file `results/T-064/cham/dau-ra-dev2/V061-V032+H8a/46aab4be/method-output-1.json` và `results/T-064/kiem/luot5/laptop-kiem/out/dev2/d0/V061-V032+H8a/46aab4be/method-output-1.json` khớp manifest.
- Tại `#/blocks/2/key/2`: `0.17025408739383704` và `0.17025408739383707`.
- Phép duyệt JSON đệ quy bằng PowerShell cho 11 giá trị số lệch, không có sai khác cấu trúc hoặc giá trị rời rạc; sai số tương đối đối xứng lớn nhất khoảng `3,57e-14`, dưới ngưỡng đã khai.

Ví dụ này hỗ trợ phép so theo trường. Nó không chứng minh trước kết quả sáu ca T-080 hoặc nguyên nhân cụ thể của sai khác số học.

## Tuân thủ quy trình

- Vai trò Claude làm, Codex phản biện khớp SPEC và STATE. LOG ghi Minh duyệt sửa SPEC ngày 04/12.
- Người làm có mục tự soát N1–N3 trước phần đáp phản biện. Bảng phản hồi giữ trống cột Minh quyết; LOG có kết thúc và bước tiếp theo.
- Không thấy bằng chứng đủ để quy các thay đổi khác trong working tree cho T-080 hoặc kết luận có ghi vượt quyền.
- Chưa ghi quyết định T-080 vào DECISIONS đã được LOG nêu rõ. Đây là phần hồ sơ còn chờ quyền ghi, không làm mất nguồn duyệt đang ghi trong SPEC/LOG.
- Đề xuất lượt này chỉ sửa tài liệu task sau khi Minh duyệt. SPEC không xuất hiện trong các manifest liên quan đã kiểm. Không cần sửa mã ghim; sửa mã hoặc ký tự xuống dòng của mã sẽ làm đổi hash phương pháp.
- Không ghi LOG/STATE, không sửa bản phản biện cũ, không chạy thực nghiệm hoặc đọc dữ liệu khóa.

## Điều đã kiểm và thấy đúng

- Đối chiếu 56 mục mã Python trong manifest kho lưu trữ: không có mục thiếu hoặc lệch hash. Tính lại hash cây `m1` + `m1_ft` khớp bản ghim.
- Cấu hình V082, đáp án, hồ sơ chọn, báo cáo kiểm x86, requirements và freeze: 6/6 khớp manifest tương ứng. Summary T-066 cũng khớp `SHA256SUMS`.
- E1 dùng quan hệ cha–con để tính thời gian tự thân; E2 gán bằng chứng cạnh; E5 dùng cạnh để phân loại kế thừa trước xếp hạng. Đây là vai trò tính toán, không chỉ hình minh họa.
- Đã đọc nhánh xử lý đơn vị thời gian, span gốc/rỗng, alias metric và điều kiện H5/H8 liên quan. Chưa có đầu vào sáu ca tại T-080 để xác nhận hành vi từng ca.
- Sổ T-079 hỗ trợ số 4/10 đang được dẫn: transcript có tám sự cố trong cửa sổ trên mười ô lỗi, bốn sự cố có hạng 1 đúng. Sáu mã ca có tham chiếu trong hồ sơ T-079. Các gói gốc và hash hai đầu vẫn thuộc bước 1.
- Phạm vi trình bày phương pháp chốt phù hợp yêu cầu Minh và phần minh họa của DT18/cô. Task này không trả lời thêm hiệu quả, lợi ích quan hệ hoặc hoàn tất RQ3/RQ5.
- WHY đã phân biệt lựa chọn V082 trên dev với yêu cầu nguồn; ngưỡng H5/H8 không được trình như yêu cầu của cô.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. **Đã làm:** tự soát nguồn và đầu ra gốc; kiểm từng phản hồi, thay đổi được duyệt và đường thực thi dự kiến.
2. **File:** không sửa file bằng công cụ, không commit. Câu trả lời này dành để lưu vào `tasks/T-080-notebook-v082/REVIEW-2.md` qua `-o`.
3. **Kiểm:** hash manifest, hash cây mã, so JSON lịch sử, định vị trường summary và đối chiếu sổ ca. Không chạy phương pháp mới. Python venv không khởi động được trong môi trường hiện tại; đây là hạn chế công cụ của phiên, không phải lỗi phương pháp.
4. **Còn mở và cần Minh quyết:**
   - Đề xuất duyệt hai chỉnh sửa SPEC nêu trên; người làm nối LOG sau sửa. Không cần đổi mã hoặc chạy bổ sung để xử lý hai điểm này.
   - Khả năng tái lập sáu ca, dữ liệu cần che và khả năng chạy Kaggle chưa được đo vì chưa thực hiện bước 0–6. Các khả năng còn lại là đạt, lệch số thực trong ngưỡng hoặc lệch vượt tiêu chí. Những bước đã khai trong SPEC sẽ phân xử; chưa cần thêm thực nghiệm ngoài kế hoạch.
   - Lịch sử chưa tách nguyên nhân thư viện/build khỏi nền máy. Tôi đề xuất chỉ báo mức sai khác quan sát được. Muốn quy nguyên nhân cần thêm thông tin build và môi trường của hai phía; việc đó không cần để kết luận phép so T-080 đạt hay không.

**Đề xuất tiếp tục một lượt người làm đáp hai điểm trên.** Không chặn riêng bước 0; R2 cần được giải quyết trước khi làm bước 1 theo chỉ dẫn. Chưa đề xuất dừng vì còn định vị đầu vào sai và kết luận nghiệm thu chưa phân rõ phạm vi.

Minh quyết sửa hoặc chấp nhận giới hạn. Lượt này không tự đổi SPEC, đóng task hoặc mở dữ liệu.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md (bản 2).
- Công đoạn: người làm đáp phản biện.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md (bản 2); tasks/T-080-notebook-v082/LOG.md, phiên 1 và phiên 1 tiếp.
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md (kèm bảng phản hồi); tasks/T-080-notebook-v082/REVIEW-2.md.
- Code và kết quả liên quan: D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft,p3}; D:/RCA-archive/hash-lists/exp-obs-m1ft-inputs.sha256; src/m1; src/m1_ft; results/T-044/requirements-m1.txt; results/T-044/freeze-m1.txt; results/T-044/manifest.json; results/T-064/manifest-3.json; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-064/kiem/luot5/laptop-kiem/; results/T-064/cham/dau-ra-dev2/; results/T-078/ket-qua-kiem.md; results/T-078/kiem/; results/T-079/bang-theo-o.md; results/T-079/kiem/; results/T-079/simplerca/; results/T-066/e2e-001/v082-summary.json; results/T-066/e2e-001/SHA256SUMS. Môi trường dự kiến D:/RCA-ext/envs/T-080-nb. Mốc repo của lượt kiểm: 5ff906174, working tree có thay đổi từ trước.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat nếu Minh chưa cấp quyền ghi cụ thể cho lượt đáp; không tự sửa SPEC, code hoặc nội dung nhận xét của các bản REVIEW.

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

| Điểm | Ý kiến người làm: đúng / đúng một phần / sai / chưa kiểm được; mức | Lý do, bằng chứng, hậu quả và phần còn thiếu | Minh quyết |
|---|---|---|---|
| R1 | Đúng; CHẶN kết luận tái lập trên Kaggle | SPEC bản 2 dòng 122 cho nhánh "lệch đã báo", dòng 124 vẫn gọi chung là tương đương. Câu dòng 22/62/109 mạnh hơn bằng chứng: `results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md` dòng 3–4 chỉ ghi 5/5 cặp lệch byte trên laptop `py312-pin`. Ý về phản hồi lượt 1 "nói quá" cũng đúng. Đã sửa ở SPEC bản 3 theo đề xuất tối thiểu: tách phạm vi kết luận laptop/Kaggle; nhánh lệch là "bản trình bày có giới hạn"; mục C báo số đo thực tế. Giữ nhánh ngoại lệ; Minh chưa chọn bắt Kaggle đạt 6/6. | |
| R2 | Đúng; CHẶN bước 1 | `goc-12/src/m1_ft/chay_ca.py` dòng 141–142: `tom['h8_adapter'] = h8a`. `results/T-066/e2e-001/v082-summary.json`: có khóa `h8_adapter` (`doi_goi` false), không có `h8a`. Đã sửa SPEC bản 3 dòng 45 và bước 1 thành `#/h8_adapter/doi_goi`. Không đổi mã. | |

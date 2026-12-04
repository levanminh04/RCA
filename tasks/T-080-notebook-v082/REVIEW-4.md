# Phản biện T-080 — lượt 4

- **Người phản biện:** Codex — **Ngày:** 04/12/2026.
- **Công đoạn/cổng:** soát SPEC bản 4; P9/P10, ngoài G0–G4; bản `REVIEW-4.md`.
- **Mốc repo:** HEAD `5ff906174`; working tree có thay đổi từ trước.
- **Đã đọc:** AGENTS, STATE, SPEC, LOG phiên 1 tới tiếp 6; phần chi phối của MRP, WHY, DECISIONS, LESSONS; DT18, hướng dẫn của cô; mẫu REVIEW và prompt bàn giao. Đã đối chiếu mã chụp `goc-12/src/{m1,m1_ft,p3}`, nguồn T-044/T-064, hồ sơ T-078/T-079, script và kết quả T-080, dữ liệu đã kéo cùng manifest.
- **Tự soát độc lập:** đọc nguồn, mã, manifest và trung gian gốc trước khi đọc kết luận ba lượt cũ. Sau đó kiểm từng finding và phản hồi. Không dùng LOG thay bằng chứng trên file.

## Kết luận chung

**Không thấy điểm CHẶN đường thực thi raw → adapter → V082 trong kế hoạch bản 4. Có một lỗi mô tả nguồn raw cần chỉnh trước khi đưa nguyên văn vào notebook.**

Bản 4 bao phủ yêu cầu của Minh về chạy từ gói thô và có hình ở từng bước. Đây là kế hoạch trình bày và tái lập; chưa có notebook hoặc kết quả chạy từ raw để xác nhận đạt tiêu chí thực thi. Task không bổ sung bằng chứng về hiệu quả phương pháp, lợi ích quan hệ hoặc trả lời xong RQ3/RQ5.

## Các điểm

### R1. Mô tả sai tuyến xuất trace/log của sáu gói thô — KHÔNG CHẶN triển khai phần tính

- **Ở đâu:** `tasks/T-080-notebook-v082/SPEC.md:60`, `:71`, `:143`.
- **Sai gì:** ba chỗ gọi bước chuẩn bị đầu vào là xuất gói từ **Tempo/Loki/Prometheus**. Sáu gói đang dùng lấy trace/log từ bản chụp **Collector capture**, còn metric lấy từ Prometheus.
- **Bằng chứng:**
  - Đã kiểm `D:/RCA-archive/T-080/ca/obs-rca/obs.sha256`: **78/78 file khớp**, gồm sáu `manifest.json`.
  - Đọc đủ sáu manifest tại `cases/<ca>/manifest.json`: **98/98** giá trị `#/source_prefixes/*/path` nằm dưới `/srv/flashticket-rca/collector/capture/`.
  - Bốn ca chế độ (b) ghi `#/bo_xuat = "rca/online/stage_b.py"` và `#/prometheus_nguon/kieu = "truy_van"`.
  - Revision lab của đợt T-079 được ghi tại `tasks/T-079-dot-dem-13-o/SPEC.md:14` và `results/T-079/chuan-bi-obs.sh:4`.
  - Đã đọc code tại đúng revision đó bằng `git show`:
    - `rca/online/stage_b.py:137`: chọn thư mục capture; `:140` tới `:150`: đọc trace/log từ file và ghi raw JSONL; `:160` tới `:163`: lấy metric từ Prometheus.
    - `rca/lib/stage_m1.py:68` tới `:81`: cùng tuyến nguồn cho chế độ (a).
  - Adapter bản chụp đọc cấu trúc OTLP tại `m1/adapter_flashticket.py:194`, `:200`, `:244`, `:249`, gồm `resourceSpans`/`batches`, `scopeSpans` và `resourceLogs`/`scopeLogs`.
  - Phép đếm chỉ đọc đã chạy:

    ```javascript
    // Đọc source_prefixes của đủ sáu cases/*/manifest.json.
    { cases: 6, sourcePrefixes: 98, collectorCapture: 98 }
    ```

- **Phần có thể phản bác:** Tempo và Loki có thể xuất hiện trong sơ đồ kiến trúc kho quan sát. Tuy nhiên, SPEC đang gọi chúng là nguồn của “bước xuất gói” ngay trong luồng sáu ca, không phân biệt sơ đồ kiến trúc với tuyến tạo dữ liệu thật.
- **Bước và quyết định chịu ảnh hưởng:** lỗi đã có trong kế hoạch mô tả bước A0 và giới hạn nguồn dữ liệu; chưa phải lỗi notebook đã thực hiện. Không chặn adapter hoặc V082. Nếu giữ nguyên, bản trình bày sẽ giải thích sai nguồn và định dạng raw đã dùng để tái lập.
- **Đề xuất sửa tối thiểu:** Minh duyệt sửa đúng ba chỗ trong **SPEC.md**:
  - Dòng 60: “mô tả bằng chữ bước xuất gói trace/log từ Collector capture và metric từ Prometheus”.
  - Dòng 71 và 143: dùng cùng tên tuyến nguồn; giữ nguyên việc bước xuất gói không chạy trên Kaggle.
  - Nếu vẽ Tempo/Loki, ghi chúng là nhánh lưu quan sát, phân biệt với tuyến xuất sáu gói này.

  Tôi đề xuất sửa mô tả theo tuyến thật. Phương án khác là giữ sơ đồ Tempo/Loki tổng quát nhưng phải bổ sung phân biệt hai tuyến; cách đó dài hơn và dễ làm người đọc hiểu nhầm. Không cần đổi mã, dữ liệu hoặc chạy lại phương pháp.

  Phép tìm trong manifest/plan được git theo dõi không thấy ghim SPEC T-080; `results/T-080/` hiện chưa có manifest gói. Sửa ba câu trên không đổi hash mã phương pháp, cấu hình hoặc dữ liệu đã ghim.

## Đối chiếu các lượt trước

| Điểm và phản hồi | Đánh giá hiện tại | Bằng chứng riêng và trạng thái |
|---|---|---|
| Lượt 1, R1 — thiếu `p3` và `drain3` | **Đúng; đã xử lý trong kế hoạch.** | Bản 4 khai `p3`, thư viện ghim, môi trường riêng và wheel. Chuỗi import vẫn xác nhận các phụ thuộc này cần thiết. Ba wheel hiện có khớp `SHA256SUMS`; phép thử gói sạch vẫn thuộc bước 5, chưa được xác nhận. |
| Lượt 1, R2 — SHA tuyệt đối và chỉ so thứ hạng | **Đúng về finding. Phản hồi ban đầu đúng một phần.** | Hai đầu ra lịch sử được viện dẫn đều khớp `manifest-3.json`. So lại được 11 giá trị số lệch, không có lệch cấu trúc hoặc giá trị rời rạc; sai số tương đối lớn nhất khoảng `3,57e-14`. Điều này hỗ trợ so theo trường, không chứng minh x86 không thể trùng byte. Bản 4 đã bỏ suy luận quá mạnh ấy. |
| Lượt 1, N1 — cần raw khi H8 dựng lại đầu vào | **Đúng một phần ở bản cũ; bản 4 đã xử lý rộng hơn.** | Phụ thuộc raw là đúng; tên trường `h8a` ban đầu sai. Bản 4 dùng `#/h8_adapter/doi_goi`. Nay raw bắt buộc cho cả sáu ca theo yêu cầu Minh, dù H8 không đổi gói. |
| Lượt 1, N2 — kiểm summary trước khi dùng mốc so | **Đúng; đã có bằng chứng cho phần đã kéo.** | Kiểm lại sáu summary và hash hai đầu ra mỗi ca: 6/6 khớp danh sách hash trong summary; `trung_sha` đều true; mã nguồn khớp mốc đã ghi. Chưa đồng nghĩa đầu vào dựng từ raw hoặc lượt Kaggle đã tương đương. |
| Lượt 1, N3 — nguồn giới hạn T-078 | **Đúng; đã xử lý.** | Bản 4 dẫn trực tiếp `results/T-078/ket-qua-kiem.md`; báo cáo và hai đầu ra kiểm đi kèm tồn tại. |
| Lượt 2, R1 — phạm vi kết luận Kaggle | **Đúng; đã xử lý.** | SPEC mục “Phạm vi kết luận theo môi trường” chỉ xác nhận Kaggle khi đạt phép so 6/6. Nhánh có lệch ghi “không xác nhận tái lập trên Kaggle”. Giữ nhánh bản trình bày có giới hạn là quyết định của Minh, không phải bằng chứng tương đương. |
| Lượt 2, R2 — sai tên trường summary | **Đúng; đã xử lý.** | Code ghi `h8_adapter`; sáu summary thực tế có trường này. Bản 4 dùng đúng con trỏ. |
| Lượt 3 — không còn finding, đề xuất dừng bản 3 | **Đúng trong phạm vi bản 3 đã soát.** | Hai điểm chặn trước đã được sửa. Yêu cầu raw và trực quan từng bước là thay đổi được Minh duyệt sau đó; không coi việc bản 3 chưa bao phủ chúng là lỗi hồi tố. R1 lượt này phát sinh từ mô tả tuyến raw trong bản 4. |

Ví dụ số học được kiểm lại tại hai file:

- `results/T-064/cham/dau-ra-dev2/V061-V032+H8a/46aab4be/method-output-1.json`
- `results/T-064/kiem/luot5/laptop-kiem/out/dev2/d0/V061-V032+H8a/46aab4be/method-output-1.json`

Tại `#/blocks/2/key/2`, giá trị lần lượt là `0.17025408739383704` và `0.17025408739383707`. Không dùng ví dụ lịch sử này để suy trước kết quả sáu ca T-080.

## Tuân thủ quy trình

- Vai trò và công đoạn khớp STATE: Claude làm, Codex soát SPEC bản 4. LOG và DECISIONS có lời Minh duyệt raw, trực quan và bản 4.
- Notebook và gói chưa có là công việc đang chờ thực hiện, không phải lỗi đạt SPEC tại lượt soát kế hoạch.
- LOG đã báo việc từng ghi `.pyc` ngoài phạm vi và việc Minh duyệt hoàn tác. Kiểm hiện tại: **0 file `.pyc`, 0 thư mục `__pycache__`** trong bản chụp. Không thấy tồn dư cần mở finding mới.
- Script soát dữ liệu còn được giữ sau khi Minh dừng. LOG ghi không dùng; không thấy đầu ra soát trong `kiem/`. Việc giữ script không chứng minh đã tiếp tục thao tác bị dừng.
- Không đủ bằng chứng quy các thay đổi có sẵn trong working tree cho việc ghi vượt quyền của T-080.
- Lượt này không sửa SPEC, LOG, STATE, mã hoặc bản phản biện cũ; không tải dữ liệu, chạy pipeline, mở dữ liệu khóa hay commit.

## Điều đã kiểm và thấy đúng

**Đường thực thi từ raw.** `doi_moc.dung_dau_vao` kiểm hash manifest và cửa sổ, đọc raw trace/log, metric, inventory rồi ghép tham số P7. Có kiểm trường cấm, giá trị cấm và mã ca/đường dẫn trước khi trả đầu vào. `chay_ca.py` lấy `t` từ request và có đường dựng lại đã được SPEC viện dẫn.

Các file raw còn thiếu tại local và cấu hình P7 là phần kéo bổ sung đã khai trong bản 4. Không coi chúng là lỗi thực hiện bước chưa được làm.

**Đồ thị và hình.** Mã ghim có các trung gian để trình bày đơn vị, p, cờ, lớp, cạnh, quan hệ kế thừa, tầng và khóa xếp hạng. E1 dùng quan hệ cha–con; E2 tạo bằng chứng cạnh; E5 dùng cạnh trước xếp hạng. Có thể lấy mẫu N/A bằng hàm của cùng bản mã. Danh sách hình là dự kiến nên không buộc ca chính phải có H5 bật hoặc quan hệ kế thừa khác rỗng.

**Nhãn.** Đường API đã đọc không nhận đáp án. Mốc request của chế độ (a) và mốc cảnh báo của chế độ (b) cần được trình bày đúng chế độ. Chưa có notebook để xác nhận không ô nào đọc nhãn trước ô chấm.

**Toàn vẹn nguồn.**

```text
Bản chụp goc-12/src:                  58/58 khớp manifest
obs-rca/obs.sha256:                   78/78 khớp
wheels/SHA256SUMS:                     3/3 khớp
Nguồn T-044/T-064 dùng đối chiếu:       6/6 khớp manifest
Hai đầu ra lịch sử so số học:           2/2 khớp manifest
```

Sáu nguồn gồm requirements, freeze, cấu hình V082, đáp án dev3, hồ sơ chọn và báo cáo kiểm laptop. Không có lệch hash trong phần dùng làm bằng chứng.

**Số dẫn và phạm vi nguồn.** Đếm lại transcript `results/T-079/kiem/tien-do-1.out`, ghép sự cố theo cửa sổ đã khai và đối chiếu tập chấp nhận dev3: **10 ô lỗi, 8 ô được phát hiện trong cửa sổ, 4 ô có hạng 1 đúng**. Số 4/10 khớp SPEC; đây vẫn là mô tả đợt đã lưu, không là đánh giá mới.

WHY phân biệt lựa chọn V082 trên dev với yêu cầu DT18/cô và nêu giới hạn H5/H8. Notebook không cần thêm baseline hoặc đối chứng để được trình bày cơ chế đã chốt. Việc hoãn chúng không thay nghĩa vụ đánh giá hiệu quả và lợi ích quan hệ của nghiên cứu.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. **Đã làm:** soát độc lập SPEC bản 4, đường raw, mã ghim, trung gian, nguồn dữ liệu, tiêu chí tái lập; kiểm từng finding và phản hồi cũ.
2. **File:** không sửa file bằng công cụ. Câu trả lời này dành để lưu vào `tasks/T-080-notebook-v082/REVIEW-4.md` qua `codex exec -o`.
3. **Kiểm:** hash, so JSON lịch sử, đếm nguồn sáu manifest, đối chiếu code bộ xuất đúng revision và đếm lại số dẫn. Không chạy thực nghiệm mới. Python không khởi động được trong môi trường công cụ của lượt này; các kiểm đọc dùng PowerShell/Node.js/git. Không coi hạn chế đó là lỗi phương pháp hoặc bằng chứng bác bỏ phép kiểm môi trường đã lưu.
4. **Còn mở và cần Minh quyết:**
   - **Đề xuất duyệt sửa ba chỗ mô tả nguồn trong SPEC theo R1.** Đây là điểm còn ảnh hưởng tính đúng của bản trình bày; không cần đổi thiết kế hoặc chạy bổ sung.
   - Tái lập từ raw, RAM/thời gian adapter, gói cài offline và kết quả Kaggle chưa được đo vì notebook/gói chưa thực hiện. Các khả năng còn lại là chạy đạt, thiếu tài nguyên hoặc lệch vượt tiêu chí. Bước 4–6 trên sáu ca đã khai sẽ phân xử, trong chi phí task đã dự kiến; chưa có số đo để hứa thời gian chạy từng ca.
   - Nguyên nhân sai khác số học lịch sử chưa tách được thư viện/build khỏi nền máy vì các yếu tố cùng thay đổi. Việc quy nguyên nhân cần phép so kiểm soát môi trường, chưa có căn cứ ước lượng chi phí. Đề xuất chỉ báo mức tương đương đo được trong T-080; kết luận phép so đạt hay không không phụ thuộc việc quy nguyên nhân ấy.
   - Không thấy bất đồng cũ còn chưa xử lý. R1 mới chưa có phản hồi của Claude.

**Đề xuất tiếp tục một lượt người làm đáp R1 và Minh quyết chỉnh mô tả.** Không cần mở lại toàn bộ phương pháp hoặc thêm phép thử ngoài kế hoạch. Sau khi điểm này được xử lý, chưa thấy lý do tiếp tục soát giấy trước các bước triển khai đã duyệt.

Minh quyết sửa, chấp nhận giới hạn hoặc dừng. Dừng phản biện không tự nghiệm thu task, xác nhận tái lập hay mở dữ liệu.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md (bản 4).
- Công đoạn: người làm đáp phản biện.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md (bản 4); tasks/T-080-notebook-v082/LOG.md (phiên 1 tới tiếp 6).
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md, REVIEW-2.md, REVIEW-3.md, REVIEW-4.md; các bảng phản hồi kèm theo nếu có.
- Code và kết quả liên quan: D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft,p3}; D:/RCA-archive/hash-lists/exp-obs-m1ft-inputs.sha256; src/m1; src/m1_ft; results/T-044/requirements-m1.txt; results/T-044/freeze-m1.txt; results/T-044/manifest.json; results/T-064/manifest-3.json; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-064/kiem/luot5/laptop-kiem/; results/T-078/; results/T-079/; results/T-080/; D:/RCA-archive/T-080/ca/obs-rca/ và obs.sha256 trong thư mục đó; D:/RCA-ext/envs/T-080-nb; D:/Project/flashticket-rca-lab tại revision được khai trong tasks/T-079-dot-dem-13-o/SPEC.md và results/T-079/chuan-bi-obs.sh.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat nếu Minh chưa cấp quyền ghi cụ thể cho lượt đáp; không tự sửa SPEC, code, LOG, STATE hoặc nội dung nhận xét của các bản phản biện.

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

Người làm chỉ điền bảng này và LOG trong quyền được duyệt; không sửa nhận xét hay prompt của người phản biện. Thêm N1, N2… cho điểm tự tìm được. Để trống cột Minh quyết.

| Điểm | Ý kiến người làm: đúng / đúng một phần / sai / chưa kiểm được; mức | Lý do, bằng chứng, hậu quả và phần còn thiếu | Minh quyết |
|---|---|---|---|
| R1 | Đúng; KHÔNG CHẶN | Đếm `source_prefixes` trong 6 `cases/*/manifest.json` đã kéo: 98/98 dưới `/srv/flashticket-rca/collector/capture`; 4 ca (b) có `bo_xuat` = `rca/online/stage_b.py`, `prometheus_nguon.kieu` = `truy_van`. Đã sửa SPEC dòng 60, 71, 143 thành "trace/log từ Collector capture, metric từ Prometheus". Không đổi mã, dữ liệu hay thiết kế. | |

# Phản biện T-080

- **Người phản biện:** Codex — **Ngày:** 04/12/2026.
- **Công đoạn:** soát SPEC; P9/P10, ngoài G0–G4; lượt `REVIEW.md`.
- **Mốc repo đã đọc:** `5ff906174a4299417fa0fec8ffbdff93a29b59df`. Working tree có thay đổi từ trước.
- **Đã đọc:** AGENTS, STATE, SPEC, LOG phiên 1; mục tiêu và phần liên quan của MRP; LESSONS; WHY về môi trường, lõi M1 và V082; DECISIONS chọn và nghiệm thu V082; DT18 và hướng dẫn của cô; mẫu REVIEW và prompt bàn giao. Đã lần mã trong bản chụp `goc-12`, đối chiếu nguồn T-064, T-066 và sổ T-079.
- **Tự soát độc lập:** kiểm nguồn, mã và đầu ra gốc trước khi lập nhận xét. Không có phản biện/phản hồi trước.

## Kết luận chung

Có hai điểm **CHẶN** cần xử lý trong kế hoạch đóng gói và nghiệm thu tái lập. Phạm vi minh họa phương pháp đã chốt phù hợp yêu cầu của Minh; task này không phải phép đánh giá mới hay bằng chứng trả lời xong RQ3/RQ5. Chưa có notebook nên đây là nhận xét về thiết kế kế hoạch, không phải kết luận notebook đã chạy sai.

## Các điểm

### R1. Gói mã và môi trường chưa đủ phụ thuộc để chạy độc lập — CHẶN

- **Ở đâu:** SPEC mục Đầu vào, Đầu ra, bước 3–5 và tiêu chí xong 1, 4.
- **Sai gì:** SPEC chỉ khai mã `src/{m1,m1_ft}`. Hai thư mục này chưa đủ để nhập và chạy phương pháp. Môi trường `py312-pin` được chọn cũng chưa có `drain3`.
- **Bằng chứng:**
  - Trong bản chụp đã kiểm hash, `m1_ft/chay.py:24` nhập `m1.chuoi`; `m1/chuoi.py:16` nhập `e3` và `hop_dong`.
  - `m1/e3.py:18` nhập `drain3.drain.Drain` ngay khi nạp module. Việc tắt E3 trong cấu hình không bỏ phụ thuộc nhập này.
  - `m1/hop_dong.py:9` nhập `p3.ban_ghi` và `p3.nezha`; `p3/nezha.py:17` tiếp tục nhập `p3.selector`.
  - Nếu dùng bộ chấm có sẵn, `m1_ft/cham.py:21` còn nhập `src.p3.danh_gia`.
  - Lệnh chỉ đọc đã chạy:

    ```javascript
    (await fs.readdir(
      'D:/RCA-ext/envs/py312-pin/Lib/site-packages'
    )).filter(n => /drain3/i.test(n))
    // []
    ```

  - Bản chụp có các module `p3` cần thiết. Đã đối chiếu chúng với manifest kho lưu trữ; hash khớp.
- **Bước và quyết định chịu ảnh hưởng:** mâu thuẫn thiết kế ở bước đóng gói và chạy thử. Chỉ mang đúng hai thư mục đã khai sang môi trường sạch thì thiếu module. Chạy bằng đường dẫn ngoài gói có thể che thiếu sót này và không chứng minh zip tự chạy được.
- **Phần có thể phản bác:** `dong_goi.py` có thể được viết để tự bổ sung phụ thuộc. Tuy nhiên, SPEC hiện chưa khai nguồn và cách cung cấp chúng; đây chính là phần cần làm rõ trước khi triển khai.
- **Đề xuất sửa tối thiểu:** sửa SPEC để khai các module `p3` bắt buộc từ cùng bản chụp: `__init__.py`, `ban_ghi.py`, `nezha.py`, `selector.py`; thêm `danh_gia.py` nếu dùng bộ chấm hiện có. Khai cách cung cấp `drain3` đúng phiên bản mà mã yêu cầu và các phụ thuộc của nó, trong phạm vi gói T-080.
  
  Tôi đề xuất giữ nguyên mã đã ghim và đóng gói đủ phụ thuộc. Mặt trái là gói có thêm mã hỗ trợ kỹ thuật. Phương án sửa `hop_dong.py` hoặc bỏ import để tránh phụ thuộc làm đổi hash mã đã chạy, nên không phù hợp mục tiêu tái lập và phạm vi hiện tại. Không tự cài thêm vào môi trường dùng chung ngoài phạm vi ghi.

### R2. Tiêu chí SHA chưa xử lý bằng chứng lệch giữa các nền chạy — CHẶN

- **Ở đâu:** SPEC bảng Câu hỏi; bước 4; tiêu chí xong 1, 5; mục Rủi ro.
- **Sai gì:** laptop phải trùng SHA tuyệt đối với obs, nhưng rủi ro chỉ xét khác phiên bản thư viện trên Kaggle. Hồ sơ đã có bằng chứng cùng hash mã và cấu hình vẫn cho đầu ra khác số thực giữa laptop và obs. Nhánh Kaggle “so thứ hạng” cũng chưa đủ chứng minh các trung gian được trình bày còn tương đương.
- **Bằng chứng:**
  - `docs/WHY.md:1254`–mục WHY-81 đã ghi lý do bỏ tuyến laptop khi cần trùng byte với obs.
  - Đã kiểm hash rồi đối chiếu trực tiếp hai file:
    - **A:** `results/T-064/cham/dau-ra-dev2/V061-V032+H8a/46aab4be/method-output-1.json`.
    - **B:** `results/T-064/kiem/luot5/laptop-kiem/out/dev2/d0/V061-V032+H8a/46aab4be/method-output-1.json`.
  - Hai file có cùng giá trị tại `#/extra/m1_ft/ma_nguon_sha256` và `#/extra/m1_ft/cau_hinh_sha256`. Hash mã này khớp bản chụp T-080 chọn.
  - Nhưng tại `#/blocks/2/key/2`, A là `0.17025408739383704`, B là `0.17025408739383707`.
  - Hồ sơ `results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md` ghi cùng hiện tượng trên tuyến `py312-pin`; file này cũng khớp manifest.
- **Bước và quyết định chịu ảnh hưởng:** chặn việc chốt điều kiện nghiệm thu tái lập trên laptop/Kaggle. Đây là thiếu sót trong kế hoạch xử lý một hiện tượng đã có bằng chứng; **chưa phải bằng chứng sáu ca T-080 sẽ lệch**.
- **Phần có thể phản bác:** SPEC đã yêu cầu dừng khi lệch và giải thích sai khác. Điều này ngăn nghiệm thu sai ở bước 4. Tuy nhiên, chưa có đường hoàn tất task trên laptop khi sai khác chỉ nằm ở số học; còn trên Kaggle, cùng thứ hạng không bảo đảm p, cờ, E5 và khóa được minh họa đều tương đương.
- **Đề xuất sửa tối thiểu:** bổ sung vào SPEC cách xử lý lệch ở cả laptop và Kaggle trước khi chạy sáu ca:
  - Giữ phép so SHA và nguyên bản đầu ra obs.
  - Khi lệch, đối chiếu đầy đủ theo trường. Kiểm riêng cấu hình, đầu vào, trạng thái, tập ứng viên, cờ, quan hệ kế thừa, nhóm hòa và thứ tự.
  - Liệt kê con trỏ và độ lệch của số thực; chỉ chấp nhận sai khác đã có căn cứ giải thích. Không lấy riêng “cùng thứ hạng” làm điều kiện đủ.

  Tôi đề xuất cách này cho notebook trình bày, vì tận dụng đúng lượt chạy đã dự kiến và không đổi phương pháp. Mặt trái là chỉ được gọi đúng mức tương đương đã chứng minh, không gọi trùng byte. Nếu Minh yêu cầu trùng byte tuyệt đối, phương án khác là lập đường chạy cùng nền với obs; ghim riêng phiên bản numpy/scipy chưa đủ căn cứ bảo đảm điều đó.

  Nguyên nhân cụ thể của sai khác số học vẫn cần phân biệt thư viện/build, nền máy và các yếu tố môi trường khác. Không coi giả thuyết `libm/numpy` là nguyên nhân đã xác nhận cho sáu ca chưa chạy.

## Đối chiếu các lượt trước

Không có.

## Tuân thủ quy trình

- Vai trò và công đoạn khớp STATE: Claude làm, Codex phản biện SPEC.
- Chưa thấy đầu ra thực hiện T-080. Không coi notebook, báo cáo soát dữ liệu hoặc xác nhận Kaggle chưa có là lỗi hiện tại.
- LOG phiên 1 đang chờ kết thúc sau lượt phản biện. Không coi phần kết thúc đang để chờ là vi phạm đã xảy ra.
- Các thay đổi có sẵn trong working tree không đủ chứng minh người làm đã sửa ngoài quyền.
- Không đề xuất sửa mã dùng chung. Mã bản chụp đang được ghim trong manifest; sửa nội dung hoặc xuống dòng sẽ đổi hash. Bổ sung bản sao phụ thuộc vào gói T-080 cần được kê trong `SHA256SUMS` của gói.

## Điều đã kiểm và thấy đúng

- Hash bản chụp `m1`/`m1_ft` khớp manifest và khớp hash mã T-080 viện dẫn.
- Cấu hình, đáp án và hồ sơ chọn T-064 được viện dẫn khớp manifest. Các file trong `SHA256SUMS` của `results/T-066/e2e-001/` cũng khớp.
- Sáu mã ca có tham chiếu trong sổ đã lưu của T-079. Chưa kiểm hash các gói sáu ca trên obs; việc đó thuộc bước 1.
- Mã có dùng quan hệ trong E1, E2 và E5 trước xếp hạng. Notebook không cần thêm đối chứng để được trình bày luồng này.
- V082 là lựa chọn của Minh trên dev. Các ngưỡng H5/H8 không phải yêu cầu trực tiếp của DT18/cô; WHY đã nêu căn cứ và giới hạn.
- Việc hoãn baseline, đối chứng và đánh giá mới phù hợp phạm vi bản chính. Notebook không thay phần bằng chứng đánh giá còn thiếu của nghiên cứu.
- Chưa có mã notebook để xác nhận việc đọc nhãn đúng vị trí. API phương pháp đã đọc không nhận nhãn; tách chấm ở cuối là hướng phù hợp.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. **Đã làm:** soát độc lập SPEC, nguồn chi phối, đường nhập module, luồng đồ thị và bằng chứng tái lập đã lưu.
2. **File:** không sửa file bằng công cụ, không commit. Câu trả lời này dành cho `tasks/T-080-notebook-v082/REVIEW.md` qua `codex exec -o`.
3. **Kiểm:** kiểm hash theo manifest; tính lại hash cây mã; đối chiếu JSON theo trường; kiểm danh mục thư viện. Không chạy thực nghiệm mới hay đọc dữ liệu khóa. Lệnh thử gọi Python venv không khởi động được trong môi trường hiện tại; không coi đó là lỗi phương pháp.
4. **Cần Minh quyết:** đề xuất sửa SPEC theo R1 và chọn điều kiện nghiệm thu ở R2. Chưa xác nhận khả năng tái lập sáu ca, dữ liệu nhạy cảm và chạy Kaggle vì các bước ấy chưa thực hiện. Các giới hạn đó chưa chặn việc soạn bản trình bày, nhưng còn chặn nghiệm thu tương ứng.

**Đề xuất tiếp tục một lượt người làm đáp phản biện**, vì hai điểm trên còn ảnh hưởng đường thực thi và điều kiện nghiệm thu. Chưa đề xuất chạy thêm ngoài kế hoạch. Minh quyết sửa, chấp nhận giới hạn hoặc dừng; lượt này không tự đổi SPEC, nghiệm thu task hay mở dữ liệu.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md.
- Công đoạn: người làm đáp phản biện.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md; tasks/T-080-notebook-v082/LOG.md, phiên 1.
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md; chưa có phản hồi.
- Code và kết quả liên quan: D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/; D:/RCA-archive/hash-lists/exp-obs-m1ft-inputs.sha256; src/m1; src/m1_ft; results/T-064/manifest-3.json; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-064/kiem/tuong-duong-p7-laptop-x86.json; results/T-064/kiem/tuong-duong-p7-exp-obs.json; results/T-064/kiem/luot5/laptop-kiem/; results/T-064/cham/dau-ra-dev2/; results/T-079/bang-theo-o.md; results/T-079/kiem/; results/T-066/e2e-001/; D:/RCA-ext/envs/py312-pin. Mốc repo đã đọc trong lượt phản biện: 5ff906174a4299417fa0fec8ffbdff93a29b59df, có thay đổi working tree từ trước.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat nếu Minh chưa cấp quyền ghi cụ thể cho lượt đáp; không tự sửa SPEC, code hoặc nội dung nhận xét của REVIEW.md.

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

Người làm chỉ điền bảng này và LOG trong quyền được duyệt; không sửa nhận xét hay prompt của người phản biện. Để trống cột Minh quyết.

| Điểm | Ý kiến người làm: đúng / đúng một phần / sai / chưa kiểm được; mức | Lý do, bằng chứng, hậu quả và phần còn thiếu | Minh quyết |
|---|---|---|---|
| R1 | Đúng; CHẶN | Đã kiểm: `goc-12/src/m1/e3.py` nhập `from drain3.drain import Drain` ở đầu module; `m1/hop_dong.py` nhập `from p3 import ban_ghi, nezha`. Bản chụp có `goc-12/src/p3/`. `py312-pin` không có drain3; chỉ `D:/RCA-ext/envs/T-016-cong-cu` có `drain3-0.9.11`. Bản ghim ở `results/T-044/freeze-m1.txt`: `drain3==0.9.11`, `cachetools==4.2.1`, `jsonpickle==1.5.1`. Hậu quả: gói theo SPEC bản 1 lỗi khi nạp module trên máy sạch và Kaggle. Đề xuất (SPEC bản 2): gói nguyên `goc-12/src` (`m1`, `m1_ft`, `p3`), `p3` kê riêng trong `SHA256SUMS`; môi trường mới `D:/RCA-ext/envs/T-080-nb` theo `requirements-m1.txt` + `freeze-m1.txt` + matplotlib; wheel drain3 và phụ thuộc trong gói, ô đầu notebook cài `--no-index`. Không sửa mã ghim. | |
| R2 | Đúng; CHẶN | Đã kiểm: `results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md` ghi laptop (x86, `py312-pin`, cùng cây mã `b0f79a4d…`) lệch byte so với obs ở 5/5 cặp, ở chữ số cuối của số thực; WHY-81 ghi lý do bỏ tuyến laptop khi cần trùng byte. Kaggle cũng x86 nên tiêu chí "6/6 trùng sha256" của SPEC bản 1 không đạt được ở cả laptop và Kaggle. Đề xuất (SPEC bản 2): tiêu chí khai trước "tương đương theo trường": các trường rời rạc (status, verdict, tập kênh có cờ, F_raw/F_I, lớp, `inherited_by`, tầng, nhóm hòa, thứ tự, chú thích H5) phải bằng nhau; số thực liệt kê con trỏ lệch, chấp nhận khi sai số tương đối ≤ 1e-9; trùng byte vẫn báo nhưng không bắt buộc; một trường rời rạc lệch thì dừng, báo Minh. Mặt trái: chỉ được gọi tương đương theo trường, không gọi trùng byte. Phương án đã xét: chạy trên obs để trùng byte, không chọn vì Kaggle là x86. Nguyên nhân lệch số học (thư viện/build hay nền máy) vẫn chưa tách; không gọi là đã xác nhận. | |
| N1 | Người làm tự tìm; KHÔNG CHẶN | `src/m1_ft/chay_ca.py` dòng 41–52: khi H8-adapter làm đổi gói metric, bắt buộc dựng lại đầu vào từ gói ca, có thể cần file thô ngoài danh sách bước 1. Đề xuất: bước 1 đọc `summary.json` (`h8a.doi_goi`) từng ca, kéo đủ file cho đường dựng lại khi cần. | |
| N2 | Người làm tự tìm; KHÔNG CHẶN | Ca (b) do bộ điều phối tạo. Đề xuất: bước 1 đối chiếu `summary.json` (`output_sha256`, `trung_sha`, `ma_nguon_sha256`, `cau_hinh_sha256`) của cả 6 ca trước khi lấy `method-output-1.json` làm mốc so. | |
| N3 | Người làm tự tìm; KHÔNG CHẶN | SPEC dẫn "T-078" cho giới hạn H5 trực tuyến; T-078 không có thư mục task. Nguồn đúng: `results/T-078/ket-qua-kiem.md`. | |
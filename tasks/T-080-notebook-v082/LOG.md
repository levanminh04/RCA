# Nhật ký T-080

Chỉ người làm ghi file này; phiên phản biện không ghi (AGENTS mục 9). Chỉ ghi thêm vào cuối, không sửa mục cũ. Mỗi phiên một mục. Mục phải đủ để một agent khác, trên máy khác, không có lịch sử chat, làm tiếp được.

---

## Phiên 1 — 04/12/2026 — Claude — laptop — vai trò: người làm

**Mở phiên:** đã đọc AGENTS, STATE, mẫu SPEC/LOG, `docs/review-prompt.md`. Task mới, chưa có đầu ra phiên trước.

**Công đoạn và mục tiêu nguồn:** trình SPEC; gửi Codex soát SPEC qua CLI theo lệnh Minh. Mục tiêu: notebook trình bày luồng V082 cho cô và nhóm (SPEC mục Mục tiêu).

**Diễn biến:**
- 03–04/12 — trao đổi phạm vi trong chat: chỉ phương pháp chốt; bản chính chưa có phần đã tắt; Kaggle.
- 04/12 — kiểm môi trường laptop: `py312-pin` có numpy 1.26.4, scipy 1.14.1, pandas 2.2.3, networkx 2.5, matplotlib 3.10.0, ipykernel; thiếu nbformat/nbconvert.
- 04/12 — kiểm mã: `git archive HEAD src/m1 src/m1_ft` cho hash `fbfef4d1…`. Bản chụp `D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src` cho `b0f79a4d…`, khớp hash ghi trong `results/T-066/e2e-001/v082-summary.json`. `diff -rq --strip-trailing-cr` giữa hai bản: không khác. Kết luận: khác ở ký tự xuống dòng, nên notebook dùng bản chụp.
- 04/12 — xác nhận 6 mã ca trong `results/T-079/kiem/`: `6bb6cab2`, `5d554d05`, `6f3d3659`, `ead7e419` (sổ trực tuyến); `59bb0a34`, `4622d5ce` (SimpleRCA (a)).
- 04/12 — ghi SPEC (Minh duyệt), LOG, dòng STATE.

**Quyết định của Minh trong phiên:**
- "duyệt spec sau đó viết prompt bám theo khung prompt mẫu, gửi cho codex yêu cầu phản biện qua cli" (04/12/2026). Chưa ghi DECISIONS; đề xuất ghi một dòng khi đóng phiên.

- 04/12 06:38–06:49Z — chạy `codex exec -s read-only -C D:\RCA-flashticket -o tasks\T-080-notebook-v082\REVIEW.md -` với prompt lượt 1 (trích nguyên khối ở cuối LOG). Mã thoát 0. `git status`: ngoài `REVIEW.md` không có file mới đổi.

**Tự soát SPEC trước khi đọc kết luận `REVIEW.md`:**
- N1 (KHÔNG CHẶN, chưa kiểm): khi H8-adapter làm đổi gói metric, `chay_ca.py` bắt buộc dựng lại đầu vào từ gói ca qua `doi_moc.dung_dau_vao` (`src/m1_ft/chay_ca.py` dòng 41–52). Đường này có thể cần thêm file thô (trace, log) mà danh sách dữ liệu ở bước 1 chưa có. Bước 1 phải đọc `summary.json` của từng ca để biết ca nào đã đi đường dựng lại, rồi kéo đủ file.
- N2 (KHÔNG CHẶN): ca trực tuyến do bộ điều phối tạo. SPEC chưa nói đầu ra lưu dùng cùng `chay_ca.py` và cùng cách tính sha với ca (a) hay không. Bước 1 cần đối chiếu `summary.json` (`output_sha256`, `trung_sha`) trước khi lấy làm mốc so.
- N3 (KHÔNG CHẶN): SPEC dẫn "T-078" cho giới hạn H5 trực tuyến. T-078 không có thư mục task; nguồn đúng là `results/T-078/ket-qua-kiem.md`.

**Kết thúc phiên:** (ghi sau khi Minh quyết các điểm phản biện)

---

## Prompt bàn giao: Codex soát SPEC T-080 (lượt 1)

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md.
- Công đoạn: soát SPEC.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md, tasks/T-080-notebook-v082/LOG.md (phiên 1).
- Phản biện và phản hồi trước: không có.
- Code và kết quả liên quan: bản chụp mã D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft}; src/m1, src/m1_ft trong repo; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-079/ (bang-theo-o.md, kiem/); results/T-066/e2e-001/v082-summary.json. Môi trường dự kiến: D:/RCA-ext/envs/py312-pin.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ tasks/T-080-notebook-v082/REVIEW.md (câu trả lời cuối của lượt được lưu vào file này qua tùy chọn -o của codex exec). Không ghi file nào khác.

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

Công đoạn: soát SPEC.
Kiểm câu hỏi nguồn, phần mục tiêu được bao phủ, giả thuyết khác, khả năng phân xử của dữ liệu, phép kiểm dự kiến, phụ thuộc bước, chi phí, phạm vi và tiêu chí xong. Phần không làm phải có lý do, hệ quả và quyết định phụ thuộc.
Đánh giá kế hoạch và bằng chứng đã có; không đòi có kết quả của thực nghiệm chưa được duyệt. Phân biệt ứng viên để thử với lựa chọn đã chốt.
Chỉ ghi bản phản biện được Minh cho phép theo tasks/_MAU/REVIEW.md, hoặc trả lời trong chat nếu chưa có quyền ghi. Không tự sửa SPEC.
```

---

## Phiên 1 (tiếp) — 04/12/2026 — Claude — laptop — vai trò: người làm

**Đáp phản biện lượt 1 (`REVIEW.md`):** tự soát N1–N3 đã ghi ở trên trước khi đọc kết luận. Kiểm từng ý trên file thật, ghi vào bảng "Phản hồi của người làm" cuối `REVIEW.md` (cột "Minh quyết" để trống):
- R1 (CHẶN) — **đúng.** `goc-12/src/m1/hop_dong.py` nhập `p3.ban_ghi`, `p3.nezha`; `goc-12/src/m1/e3.py` dòng 18 nhập `drain3` khi nạp module, kể cả khi E3 tắt. SPEC bản 1 chỉ đóng gói `m1`, `m1_ft` và dùng `py312-pin` (không có drain3), nên notebook không nạp được.
- R2 (CHẶN) — **đúng.** Tiêu chí "6/6 trùng sha256" không đạt được trên x86: `results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md` và WHY-81 ghi laptop chạy cùng mã, cùng đầu vào cho đầu ra khác byte với obs (ARM). Kaggle cũng là x86.
- N1, N2, N3 — giữ như tự soát.

**Quyết định của Minh:** "Duyệt sửa SPEC" (04/12/2026), cho đề xuất sửa R1, R2, N1–N3 trình trong chat.

**SPEC bản 2 — thay đổi so với bản 1:**
- Trạng thái: ghi bản 2, nguồn duyệt.
- R1: gói lấy nguyên `goc-12/src` gồm `m1`, `m1_ft`, `p3`; `p3` kê sha256 riêng (hash `b0f79a4d…` chỉ phủ `m1` + `m1_ft`). Thư viện theo `results/T-044/requirements-m1.txt` + `freeze-m1.txt` (drain3 0.9.11, cachetools 4.2.1, jsonpickle 1.5.1). Môi trường mới `D:/RCA-ext/envs/T-080-nb`; wheel drain3/cachetools/jsonpickle trong `wheels/` của gói, cài `--no-index`. Thêm bước 0 dựng và kiểm môi trường. Phạm vi ghi thêm thư mục môi trường và tải PyPI (dưới 200 MB).
- R2: thay "trùng sha256" bằng "tương đương theo trường", khai trước khi chạy ở mục Kiểm đúng đắn: trường rời rạc phải bằng; số thực lệch liệt kê con trỏ, chấp nhận sai số tương đối ≤ 1e-9; trùng byte báo nhưng không bắt buộc; lệch thì dừng, báo Minh. Thêm `results/T-080/so_truong.py`. Sửa câu hỏi nguồn, mục B, mục C, bước 4–6, tiêu chí xong 1/4/5, rủi ro thư viện. Nguyên nhân lệch số học obs/x86 ghi chưa tách.
- N1: bước 1 đọc `h8a.doi_goi` trong `summary.json`; ca nào đi đường dựng lại đầu vào thì kéo đủ file gói ca.
- N2: bước 1 đối chiếu `trung_sha`, `ma_nguon_sha256`, `cau_hinh_sha256`, `output_sha256` của cả 6 ca trước khi lấy làm mốc.
- N3: dẫn `results/T-078/ket-qua-kiem.md` cho giới hạn PAUSE-PAYMENT trực tuyến.

**Kiểm đã chạy:** chỉ đọc file để kiểm R1/R2 (các dòng nêu trên). Chưa chạy bước nào của SPEC.

**Kết thúc phiên 1:**
1. Đã làm: SPEC bản 1, Codex soát lượt 1, đáp phản biện, SPEC bản 2.
2. File đổi: `SPEC.md`, `LOG.md`, `REVIEW.md` (bảng phản hồi), dòng T-080 trong `docs/STATE.md`. `REVIEW.md` phần nhận xét do Codex ghi.
3. Task chưa có đầu ra notebook. Câu hỏi nguồn (notebook chạy đúng bản đã chạy) chưa trả lời.
4. Chờ Minh: cho Codex kiểm lại SPEC bản 2 (`REVIEW-2.md`, prompt dưới) hoặc dừng phản biện; sau đó cho bắt đầu bước 0–1. Chưa ghi DECISIONS cho việc duyệt T-080; đề xuất ghi khi Minh duyệt bước tiếp.
- Bước tiếp theo chính xác: nếu Minh cho kiểm lại, chạy `codex exec -s read-only -C D:\RCA-flashticket -o tasks\T-080-notebook-v082\REVIEW-2.md -` với prompt dưới. Nếu Minh cho làm, bắt đầu bước 0 của SPEC bản 2.
- Lệnh cuối đã chạy: `codex exec … -o tasks\T-080-notebook-v082\REVIEW.md -` (mã thoát 0).

---

## Prompt bàn giao: Codex kiểm lại SPEC T-080 bản 2 (lượt 2)

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md (bản 2).
- Công đoạn: người phản biện kiểm lại phản hồi và sửa.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md (bản 2), tasks/T-080-notebook-v082/LOG.md (phiên 1 và phiên 1 tiếp).
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md (lượt 1, kèm bảng phản hồi của người làm).
- Code và kết quả liên quan: bản chụp mã D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft,p3}; src/m1, src/m1_ft trong repo; results/T-044/requirements-m1.txt; results/T-044/freeze-m1.txt; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md; results/T-078/ket-qua-kiem.md; results/T-079/ (bang-theo-o.md, kiem/); results/T-066/e2e-001/v082-summary.json. Môi trường dự kiến: D:/RCA-ext/envs/T-080-nb (chưa dựng).
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ tasks/T-080-notebook-v082/REVIEW-2.md (câu trả lời cuối của lượt được lưu vào file này qua tùy chọn -o của codex exec). Không ghi file nào khác.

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
```

---

## Phiên 1 (tiếp 2) — 04/12/2026 — Claude — laptop — vai trò: người làm

- Minh: "Codex kiểm lại" (04/12/2026).
- 04/12 00:30:46–00:42:43Z — chạy `codex exec -s read-only -C D:\RCA-flashticket -o tasks\T-080-notebook-v082\REVIEW-2.md -` với prompt lượt 2 (khối "Prompt bàn giao: Codex kiểm lại SPEC T-080 bản 2" ở trên). Mã thoát 0. `git status` trước/sau trùng; chỉ có `REVIEW-2.md` mới.
- `REVIEW-2.md`: R1 (CHẶN kết luận tái lập trên Kaggle) — tiêu chí xong 5 cho nhánh "lệch đã báo" nhưng câu kết vẫn gọi là tương đương; R2 (CHẶN bước 1) — `summary.json` ghi khóa `h8_adapter`, không phải `h8a`.
- Người làm kiểm trên file thật (chỉ đọc):
  - R2 đúng: `goc-12/src/m1_ft/chay_ca.py` dòng 141–142 ghi `tom['h8_adapter'] = h8a`; `results/T-066/e2e-001/v082-summary.json` có khóa `h8_adapter` (`doi_goi` false), không có `h8a`.
  - R1 đúng: SPEC dòng 122 và 124 mâu thuẫn như nêu. Câu dòng 22 "trùng byte không đạt được trên x86" và dòng 62 mạnh hơn bằng chứng: `results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md` dòng 3–4 chỉ ghi 5/5 cặp lệch byte trên laptop `py312-pin`.
- Chưa điền bảng phản hồi `REVIEW-2.md`, chưa sửa SPEC: chờ Minh duyệt đề xuất trong chat.

---

## Phiên 1 (tiếp 3) — 04/12/2026 — Claude — laptop — vai trò: người làm

**Quyết định của Minh:** "Duyệt sửa bản 3" (04/12/2026), cho đề xuất sửa R1, R2 của `REVIEW-2.md` trình trong chat (giữ nhánh ngoại lệ ở tiêu chí 5, không bắt Kaggle đạt 6/6).

**SPEC bản 3 — thay đổi so với bản 2:**
- Trạng thái: ghi bản 3, nguồn duyệt.
- R1: câu hỏi nguồn — "tái lập đúng ở mức đó, trên đúng môi trường đã so"; thay "trùng byte không đạt được trên x86" bằng "đã có lượt x86 lệch byte với obs (5/5 cặp trên laptop `py312-pin`)" ở câu hỏi nguồn và mục Kiểm đúng đắn. Mục C: báo số đo thực tế của môi trường đang chạy, không viết sẵn "không trùng byte". Tiêu chí xong: thêm "Phạm vi kết luận theo môi trường" — laptop tương đương chỉ khi đạt tiêu chí 1; Kaggle tương đương chỉ khi đạt 6/6 trên Kaggle; Kaggle lệch đã báo là bản trình bày có giới hạn, ghi "không xác nhận tái lập trên Kaggle".
- R2: `h8a.doi_goi` → con trỏ `#/h8_adapter/doi_goi` ở mục dữ liệu và bước 1.
- Không đổi mã, ngưỡng hay bước khác.

**Kiểm đã chạy:** script thay chuỗi kiểm mỗi đoạn cũ xuất hiện đúng 1 lần; `grep` sau sửa không còn `h8a`, "không đạt được", "không trùng byte" trong SPEC. Bảng phản hồi `REVIEW-2.md` điền R1, R2; cột "Minh quyết" để trống.

**Kết thúc phiên 1 (cập nhật):**
1. Đã làm: SPEC bản 1 → 3 qua hai lượt Codex soát; chưa có đầu ra notebook.
2. File đổi trong lượt: `SPEC.md`, `LOG.md`, bảng phản hồi `REVIEW-2.md`, dòng T-080 trong `docs/STATE.md`.
3. Câu hỏi nguồn (notebook chạy đúng bản đã chạy) chưa trả lời; chưa dựng môi trường, chưa kéo dữ liệu.
4. Chờ Minh: cho Codex kiểm lại bản 3 (`REVIEW-3.md`, prompt dưới) hoặc dừng phản biện và bắt đầu bước 0–1. Chưa ghi DECISIONS cho việc duyệt T-080.
- Bước tiếp theo chính xác: nếu kiểm lại, chạy `codex exec -s read-only -C D:\RCA-flashticket -o tasks\T-080-notebook-v082\REVIEW-3.md -` với prompt dưới. Nếu làm, bắt đầu bước 0 của SPEC bản 3.
- Lệnh cuối đã chạy: `codex exec … -o tasks\T-080-notebook-v082\REVIEW-2.md -` (mã thoát 0).

---

## Prompt bàn giao: Codex kiểm lại SPEC T-080 bản 3 (lượt 3)

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md (bản 3).
- Công đoạn: người phản biện kiểm lại phản hồi và sửa.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md (bản 3), tasks/T-080-notebook-v082/LOG.md (phiên 1, tiếp, tiếp 2, tiếp 3).
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md (lượt 1) và tasks/T-080-notebook-v082/REVIEW-2.md (lượt 2), mỗi bản kèm bảng phản hồi của người làm.
- Code và kết quả liên quan: bản chụp mã D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft,p3}; src/m1, src/m1_ft trong repo; results/T-044/requirements-m1.txt; results/T-044/freeze-m1.txt; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md; D:/RCA-archive/hash-lists/exp-obs-m1ft-inputs.sha256; results/T-078/ket-qua-kiem.md; results/T-079/ (bang-theo-o.md, kiem/); results/T-066/e2e-001/v082-summary.json. Môi trường dự kiến: D:/RCA-ext/envs/T-080-nb (chưa dựng).
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ tasks/T-080-notebook-v082/REVIEW-3.md (câu trả lời cuối của lượt được lưu vào file này qua tùy chọn -o của codex exec). Không ghi file nào khác.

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
```

---

## Phiên 1 (tiếp 4) — 04/12/2026 — Claude — laptop — vai trò: người làm

- Minh: "Codex kiểm lại" (04/12/2026, cho SPEC bản 3).
- 04/12 00:46:51–00:56:15Z — chạy `codex exec -s read-only -C D:\RCA-flashticket -o tasks\T-080-notebook-v082\REVIEW-3.md -` với prompt lượt 3 (khối "Prompt bàn giao: Codex kiểm lại SPEC T-080 bản 3" ở trên). Mã thoát 0. `git status` trước/sau trùng; chỉ có `REVIEW-3.md` mới.
- `REVIEW-3.md`: không có finding mới; R1, R2 lượt 1 và lượt 2, N1–N3 được đánh giá đã xử lý ở mức kế hoạch. Codex đề xuất dừng phản biện SPEC; nêu rõ chưa xác nhận chạy được, tái lập 6 ca, soát dữ liệu và Kaggle — các bước 0–6 sẽ phân xử.
- Người làm: không có điểm để đáp nên bảng phản hồi `REVIEW-3.md` để trống. Không có bất đồng còn lại với Codex. Đồng ý đề xuất dừng; Minh quyết.
- Bước tiếp theo nếu Minh cho làm: bước 0 SPEC bản 3 (dựng `D:/RCA-ext/envs/T-080-nb`, tải wheel), rồi bước 1 (kéo 6 ca từ obs, chỉ đọc). Đề xuất kèm một dòng DECISIONS cho việc duyệt T-080.

---

## Phiên 1 (tiếp 5) — 04/12/2026 — Claude — laptop — vai trò: người làm

**Quyết định của Minh:** "Dừng, làm bước 0–1" (04/12/2026), trả lời câu hỏi "Dừng phản biện SPEC và bắt đầu bước 0–1 (kèm ghi DECISIONS)?". Dừng phản biện SPEC sau `REVIEW-3.md`; cho làm bước 0–1 SPEC bản 3; cho ghi khối T-080 vào `docs/DECISIONS.md` như đã trình trong chat (đã ghi).

**Bước 0 — dựng môi trường (04/12, 02:04–02:09Z):**
- `py -3.12 -m venv D:/RCA-ext/envs/T-080-nb` (Python 3.12.10, cùng bản với `py312-pin`). Cài `results/T-080/requirements-nb.txt` với ràng buộc `results/T-044/freeze-m1.txt`. File requirements lấy từ `requirements-m1.txt`, bỏ pytest và pyarrow (notebook không dùng), thêm `matplotlib==3.10.0` (bản đang có trong `py312-pin`). Thư mục môi trường 395 MB trên đĩa.
- Wheel cho gói Kaggle: `pip wheel --no-deps` drain3 0.9.11 (PyPI chỉ có sdist, build thành wheel thuần Python), cachetools 4.2.1, jsonpickle 1.5.1 → `D:/RCA-archive/T-080/wheels/` kèm `SHA256SUMS`.
- Kiểm (`results/T-080/kiem_moi_truong.py` → `results/T-080/kiem/moi-truong.json`): 7/7 gói khớp `freeze-m1.txt` (`#/lech_freeze` rỗng); nạp được `m1_ft.chay`, `m1.chuoi`, `m1.e3`, `m1.hop_dong`, `p3` từ bản chụp; `#/ma_nguon_sha256` bắt đầu `b0f79a4d`; `#/dat` true. **Bước 0 đạt.**

**Vi phạm Luật 0 (tự phát hiện, 02:10Z):** lệnh kiểm trên chạy Python không có `-B`, nên Python ghi 22 file bytecode vào bản chụp `D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/`, ngoài "Phạm vi ghi":
- `m1/__pycache__/` 16 file, `m1_ft/__pycache__/` 2 file, `p3/__pycache__/` 4 file; tất cả `*.cpython-312.pyc`, tạo 09:08:56–57 (+07). Trước đó bản chụp không có `.pyc` nào (đếm sau: 22/22 là mới).
- Ảnh hưởng: không đổi file `.py` nào. `D:/RCA-archive/hash-lists/exp-obs-m1ft-inputs.sha256` kê 58 file dưới `goc-12/src`, không có mục `__pycache__`, nên các mục đã kê không đổi; chỉ thêm file thừa. `sha_ma_nguon` bỏ qua `__pycache__`, hash vẫn `b0f79a4d…`.
- Đề xuất hoàn tác (chờ Minh duyệt): xóa đúng ba thư mục `__pycache__` trên (22 file). Từ nay mọi lệnh Python đọc bản chụp chạy với `-B` (không ghi bytecode).
- Dừng trước bước 1, chờ Minh.

**Hoàn tác vi phạm (Minh: "Duyệt xóa, làm bước 1", 04/12/2026):** đã xóa `m1/__pycache__`, `m1_ft/__pycache__`, `p3/__pycache__` trong bản chụp `goc-12/src` (kiểm trước khi xóa: chỉ chứa 22 file `.cpython-312.pyc` mới). Sau xóa: 0 file `.pyc`/`__pycache__`. Mọi lệnh Python đọc bản chụp từ đây chạy với `-B`.

**Bước 1 — kéo dữ liệu (04/12, từ 02:20Z), chưa xong:**
- Cách gọi obs: `ssh -i D:/RCA-ext/keys/exp-obs/ssh-key-2026-11-10.key -o BatchMode=yes -o StrictHostKeyChecking=yes ubuntu@213.35.116.128` (như T-062/T-065; máy `exp-obs aarch64`). Alias `ssh obs` của T-079 không có trên máy này; không đọc `~/.ssh`.
- Vị trí tìm được (chỉ đọc, user ubuntu):
  - Ca (a) `59bb0a34`, `4622d5ce`: `/srv/flashticket-rca/runs/2026-11-30-dem-13o/ca/<ca>.tgz` gồm `cases/<ca>/` (manifest, inventory, raw-logs, raw-traces, prometheus, request) và `outputs/<ca>/` (method-input, adapter-diagnostics, method-output-1/2 và summary của **P7 runner**, không phải V082); cùng thư mục có `<ca>/prometheus-bo-sung.json`.
  - Ca (b) `6bb6cab2`, `5d554d05`, `6f3d3659`, `ead7e419`: `/srv/flashticket-rca/rca/results/online-demo-001/nguon-dev3/<ca>/` (manifest, prometheus, prometheus-bo-sung); `du-lieu/V082-V066+H8a/<ca>.json` là bản dựng cho giao diện (khóa `thao_tac`, `entity_ranking`, `don_vi_m1`…), không phải `method-output-1.json`.
  - `method-output-1.json` và `summary.json` của V082 cho cả 6 ca, cùng gói ca đầy đủ của 4 ca (b): chưa thấy ở vùng ubuntu đọc được. `chay_dem.py` (T-079) ghi V082 chế độ (a) vào `/srv/flashticket-rca/rca/{cases,outputs,bo-sung,v082}`; `rca/v082` và `rca/online-dev` báo "Permission denied" với ubuntu; `rca/cases/`, `rca/outputs/` không còn ca nào trong 6 ca.
- Đã kéo phần đọc được về `D:/RCA-archive/T-080/ca/che-do-a/`: `59bb0a34.tgz`, `4622d5ce.tgz`, hai `prometheus-bo-sung.json`. sha256 tính trên obs (`obs.sha256`), `sha256sum -c` trên laptop: 4/4 OK.
- **Bị chặn:** lệnh liệt kê chỉ đọc `sudo -n find /srv/flashticket-rca/rca/v082 /srv/flashticket-rca/rca/online-dev …` bị bộ phân loại quyền của công cụ từ chối (Unauthorized Access). Không thử đường khác. Task trước từng đọc vùng `root:rca` bằng `sudo tar` qua SSH khi Minh cho phép (T-073 LOG 05:31:40Z).
- Dừng, chờ Minh chọn cách lấy phần còn thiếu (trình trong chat).

**Bước 1 (tiếp) — Minh: "Cho phép sudo đọc" (04/12/2026)**, cho dùng `sudo -n` chỉ đọc (`find`, `sha256sum`, `tar -c` ra stdout) trên vùng `rca` của obs.
- Vị trí đúng (cả 6 ca): `/srv/flashticket-rca/rca/{cases,outputs,bo-sung,v082}/<ca>/`. Đầu ra V082 ở `rca/v082/<ca>/` (`method-output-1/2.json`, `summary.json`). `rca/online-dev` không chứa 6 ca này.
- Dung lượng 6 ca trên obs: 3,0 GB; `raw-logs.jsonl` + `raw-traces.jsonl` chiếm khoảng 2,8 GB.
- 02:21:26–02:24:28Z — kéo mọi file trừ `raw-*.jsonl` (78 file, 266 MB) bằng `sudo -n tar -cf -` qua SSH, giải nén vào `D:/RCA-archive/T-080/ca/obs-rca/` (giữ đường `cases|outputs|bo-sung|v082/<ca>/…`); không ghi file tạm trên obs. sha256 tính trên obs (`obs-rca/obs.sha256`), `sha256sum -c` trên laptop: 78/78 OK.
- Đối chiếu `summary.json` (`results/T-080/kiem_buoc1.py` → `results/T-080/kiem/buoc1.json`, chạy `-B -I`; sau chạy bản chụp vẫn 0 file `.pyc`): 6/6 ca `trung_sha` true; `ma_nguon_sha256` = `b0f79a4d…` (`#/ma_nguon_sha256`); `cau_hinh_sha256` khớp `sha_cau_hinh` của `results/T-064/bien-the/V082-V066+H8a/cau-hinh.json` (`#/cau_hinh_sha256`); `output_sha256` khớp sha256 hai file đầu ra đã kéo; có `#/h8_adapter`, `doi_goi` false; không có `doi_t`. `#/dat_6` true, `#/can_file_tho` rỗng.
- Hệ quả: không ca nào đi đường dựng lại đầu vào, nên không cần kéo `raw-*.jsonl` (2,8 GB) cho bước 4. Nhóm hạng 1 trong summary khớp sổ T-079 (`results/T-079/kiem/tien-do-1.out` dòng 18, 19, 23, 25 cho 4 ca (b)).
- `D:/RCA-archive/T-080/ca/che-do-a/` (hai `.tgz` kéo trước đó) giữ nguyên; trùng nội dung với `obs-rca` cho hai ca (a), không dùng làm nguồn chính.
- **Bước 1 đạt.** Bước tiếp theo: bước 2 — soát dữ liệu nhạy cảm trên 6 ca (`obs-rca/`), ghi `results/T-080/kiem/soat-du-lieu.md`, trình Minh duyệt.
- Lệnh cuối đã chạy: `python -B -I results/T-080/kiem_buoc1.py … results/T-080/kiem/buoc1.json`.

---

## Phiên 1 (tiếp 6) — 04/12/2026 — Claude — laptop — vai trò: người làm

**Bước 2 bị dừng:** 04/12 lệnh chạy `results/T-080/soat_du_lieu.py` bị Minh dừng giữa chừng. Không sinh đầu ra (`results/T-080/kiem/` không có file soát). Giữ script, không dùng.

**Quyết định của Minh (04/12/2026):**
- "TÔI MUỐN LÀM PIPE LINE LÀ ĐI TỪ RAW CHỨ KHÔNG PHẢI METHOD INPUT, VÀ TÔI KHÔNG CẦN PHẢI LỌC THÔNG TIN NHẠY CẢM NHÉ, ĐỪNG NHẮC ĐẾN VẤN ĐỀ LỌC NÀY VỚI TÔI LẦN NÀO NỮA, ĐÂY LÀ ĐỒ ÁN, CHẲNG CÓ GÌ CẦN BẢO MẬT CẢ, TÔI CẦN 1 PIPE LINE TRÊN KAGGLE CHUẨN".
- "DUYỆT BẢN 4, TRONG PIPELINE TÔI MUỐN TỪNG BƯỚC ĐỀU PHẢI CÓ TRỰC QUAN NHÉ, VẼ ĐƯỢC HÌNH THÌ CÀNG TỐT, KỂ CẢ BƯỚC VẼ ĐỒ THỊ, CÓ THỂ KHÔNG GIỐNG TRÊN GRAFANA NHƯNG CẦN THỂ HIỆN ĐƯỢC HÌNH DẠNG CỦA DATA, GỬI CHO CODEX PHẢN BIỆN, KÈM CẢ CÁC MONG MUỐN CỦA TÔI".
- Đã ghi ba dòng tương ứng vào khối T-080 của `docs/DECISIONS.md`.

**Căn cứ kỹ thuật cho bản 4 (đọc code bản chụp):** `m1_ft/chay_ca.py` dòng 54–90 có đường `--dung-lai-dau-vao`: lấy `t` từ `cases/<ca>/request.json`, gọi `doi_moc.dung_dau_vao(cases/<ca>, …, m1-p7-config.json)`; hàm này kiểm hash gói theo `manifest.json`, chạy `m1.adapter_flashticket.adapt` trên `raw-traces.jsonl`, `raw-logs.jsonl`, `prometheus.json`, `inventory.json`, ghép tham số P7. Khi `doi_t` = 0 code tự so với `outputs/<ca>/method-input.json` (`trung_method_input_goc`). `m1-p7-config.json` trên obs: 657 byte (sha256 ghi ở bước kéo).

**SPEC bản 4 — thay đổi so với bản 3:**
- Mục tiêu: thêm trích lời Minh (đi từ thô, pipeline Kaggle chuẩn, trực quan từng bước, không lọc dữ liệu).
- Câu hỏi nguồn: thêm câu "đầu vào dựng từ gói thô có đúng bản P7 không"; câu "đọc được từng bước" thành "đọc được và nhìn được", mỗi bước có hình.
- Đầu vào: gói ca thô `cases/<ca>/` đủ 6 file, `bo-sung`, `m1-p7-config.json`; `outputs/<ca>/method-input.json` và đầu ra V082 chỉ làm mốc so. Bỏ câu điều kiện H8 (6/6 `doi_goi` false).
- Đầu ra A: thêm bước 0 (dữ liệu thô) và bước 1 (adapter); mỗi bước có danh sách hình dự kiến, gồm hình đồ thị dịch vụ ở bước 5. Mục B chạy từ gói thô. Mục C thêm giới hạn bước xuất gói.
- Bước 1 kéo thêm `raw-*.jsonl` (2,8 GB) và `m1-p7-config.json`. Bước 2 bỏ. Bước 3 kiểm mỗi bước có hình. Bước 4 kiểm `method-input` và V082 tương đương theo trường, đo thời gian và RAM.
- Kiểm đúng đắn: tiêu chí tương đương theo trường áp hai tầng (`method-input`, đầu ra V082).
- Tiêu chí xong: 1 thêm `method-input`; 3 thành "mỗi bước 0–6 có hình". Rủi ro: bỏ mục dữ liệu nhạy cảm; thêm RAM/thời gian adapter, adapter trên x86. Chi phí và Không làm cập nhật.
- Phạm vi ghi: thêm `REVIEW-4.md` cho Codex.

**Bước tiếp theo:** chạy Codex soát SPEC bản 4 theo lệnh Minh: `codex exec -s read-only -C D:\RCA-flashticket -o tasks\T-080-notebook-v082\REVIEW-4.md -` với prompt dưới.

---

## Prompt bàn giao: Codex soát SPEC T-080 bản 4 (lượt 4)

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md (bản 4).
- Công đoạn: soát SPEC.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md (bản 4), tasks/T-080-notebook-v082/LOG.md (phiên 1 và các mục tiếp, tới tiếp 6).
- Yêu cầu của Minh cho bản 4 (trích nguyên văn, đã chép vào SPEC mục Mục tiêu): "TÔI MUỐN LÀM PIPE LINE LÀ ĐI TỪ RAW CHỨ KHÔNG PHẢI METHOD INPUT"; "TÔI CẦN 1 PIPE LINE TRÊN KAGGLE CHUẨN"; "TRONG PIPELINE TÔI MUỐN TỪNG BƯỚC ĐỀU PHẢI CÓ TRỰC QUAN NHÉ, VẼ ĐƯỢC HÌNH THÌ CÀNG TỐT, KỂ CẢ BƯỚC VẼ ĐỒ THỊ, CÓ THỂ KHÔNG GIỐNG TRÊN GRAFANA NHƯNG CẦN THỂ HIỆN ĐƯỢC HÌNH DẠNG CỦA DATA"; không lọc dữ liệu nhạy cảm ("ĐÂY LÀ ĐỒ ÁN, CHẲNG CÓ GÌ CẦN BẢO MẬT CẢ").
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md, REVIEW-2.md, REVIEW-3.md (SPEC bản 1–3), mỗi bản kèm bảng phản hồi của người làm nếu có.
- Code và kết quả liên quan: bản chụp mã D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft,p3} (đường dựng đầu vào: m1_ft/chay_ca.py, m1_ft/doi_moc.py, m1/adapter_flashticket.py); src/m1, src/m1_ft trong repo; results/T-044/requirements-m1.txt; results/T-044/freeze-m1.txt; results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-064/ho-so-chon.md; results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md; results/T-078/ket-qua-kiem.md; results/T-079/ (bang-theo-o.md, kiem/); results/T-080/ (requirements-nb.txt, kiem_moi_truong.py, kiem_buoc1.py, kiem/moi-truong.json, kiem/buoc1.json); dữ liệu đã kéo D:/RCA-archive/T-080/ca/obs-rca/ (kèm obs.sha256). Môi trường: D:/RCA-ext/envs/T-080-nb (đã dựng).
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ tasks/T-080-notebook-v082/REVIEW-4.md (câu trả lời cuối của lượt được lưu vào file này qua tùy chọn -o của codex exec). Không ghi file nào khác.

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

Công đoạn: soát SPEC.
Kiểm câu hỏi nguồn, phần mục tiêu được bao phủ, giả thuyết khác, khả năng phân xử của dữ liệu, phép kiểm dự kiến, phụ thuộc bước, chi phí, phạm vi và tiêu chí xong. Phần không làm phải có lý do, hệ quả và quyết định phụ thuộc.
Đánh giá kế hoạch và bằng chứng đã có; không đòi có kết quả của thực nghiệm chưa được duyệt. Phân biệt ứng viên để thử với lựa chọn đã chốt.
Chỉ ghi bản phản biện được Minh cho phép theo tasks/_MAU/REVIEW.md, hoặc trả lời trong chat nếu chưa có quyền ghi. Không tự sửa SPEC.
```

---

## Phiên 1 (tiếp 7) — 04/12/2026 — Claude — laptop — vai trò: người làm

- 04/12 04:03:54–04:12:14Z — chạy `codex exec -s read-only -C D:\RCA-flashticket -o tasks\T-080-notebook-v082\REVIEW-4.md -` với prompt lượt 4 (khối "Prompt bàn giao: Codex soát SPEC T-080 bản 4" ở trên). Mã thoát 0. `git status` trước/sau trùng; chỉ có `REVIEW-4.md` mới.
- `REVIEW-4.md`: không có điểm CHẶN; R1 (KHÔNG CHẶN) — SPEC dòng 60, 71, 143 gọi nguồn gói thô là "Tempo/Loki/Prometheus", trong khi trace/log của 6 gói lấy từ bản chụp Collector capture, metric từ Prometheus. Các điểm lượt 1–3 được đánh giá đã xử lý. Codex đề xuất một lượt người làm đáp R1, sau đó không cần soát giấy tiếp.
- Người làm kiểm R1 (chỉ đọc, `py -3 -B` trên `D:/RCA-archive/T-080/ca/obs-rca/cases/*/manifest.json`): 98/98 giá trị `source_prefixes` nằm dưới `/srv/flashticket-rca/collector/capture`; 4 ca (b) có `bo_xuat` = `rca/online/stage_b.py`, `prometheus_nguon.kieu` = `truy_van`; 2 ca (a) không có hai trường này. **R1 đúng.**
- Chưa sửa SPEC, chưa điền bảng phản hồi `REVIEW-4.md`: chờ Minh duyệt đề xuất trong chat.

---

## Phiên 1 (tiếp 8) — 04/12/2026 — Claude — laptop — vai trò: người làm

**Quyết định của Minh:** "Duyệt, làm tiếp" (04/12/2026), trả lời đề xuất: sửa ba chỗ mô tả nguồn trong SPEC theo R1 của `REVIEW-4.md`; điền bảng phản hồi `REVIEW-4.md`; dừng phản biện SPEC; kéo dữ liệu thô và làm tiếp bước 3.

**Sửa theo R1 (REVIEW-4):** SPEC dòng 60, 71, 143 đổi "Tempo/Loki/Prometheus" thành "trace/log từ Collector capture, metric từ Prometheus". Bảng phản hồi `REVIEW-4.md`: R1 "Đúng; KHÔNG CHẶN", cột "Minh quyết" để trống. Không đổi thiết kế.

**Bước 1 (bổ sung bản 4) — kéo dữ liệu thô:** 04/12 04:13:19–04:15:16Z, `sudo -n tar -cf -` qua SSH như lượt trước. 13 file: `raw-traces.jsonl`, `raw-logs.jsonl` của 6 ca và `m1-p7-config.json`, khoảng 2,9 GB, vào `D:/RCA-archive/T-080/ca/obs-rca/`. sha256 tính trên obs (`obs-rca/obs-raw.sha256`), `sha256sum -c` trên laptop: 13/13 OK.

**Phép thử đường thô một ca (6bb6cab2)** — script nháp ngoài repo (`%TEMP%/claude/t080/thu_ca.py`, không giữ làm đầu ra), cùng các lời gọi như `m1_ft/chay_ca.py --dung-lai-dau-vao`: `method-input` dựng trên laptop trùng byte bản P7 trên obs; đầu ra V082 tương đương theo trường (4 số thực khác, lớn nhất 2,0e-15), không trùng byte. Đủ căn cứ viết notebook theo đường này.

**Bước 3 — notebook và script (trong `results/T-080/`):**
- `so_truong.py`: phép so tương đương theo trường (khai trước: mọi lá không phải số thực, khóa, độ dài/thứ tự list phải bằng; số thực lệch tương đối ≤ 1e-9; trùng byte chỉ báo). Tự kiểm trên cặp lịch sử T-064: 11 số thực khác, lớn nhất 3,57e-14, đạt.
- `rca_v082_nguon.py`: nguồn notebook dạng `# %%`. `tao_notebook.py` chuyển thành `rca_v082.ipynb` (34 ô, 21 ô mã). `chay_thu.py` chạy mọi ô mã ngoài Jupyter, lưu hình và `chay-thu.json`. `dong_goi.py` dựng gói (thêm cờ `--chi-notebook` để thay notebook trong gói đã dựng). `tong_hop_kiem.py` gom kết quả kiểm. `HUONG-DAN-KAGGLE.md`: các bước Minh tải lên.
- Nội dung notebook: phần mở đầu và sơ đồ luồng; chuẩn bị (tìm gói, cài 3 wheel bằng `--no-index --target` vào thư mục tạm, in phiên bản, kiểm hash mã `b0f79a4d…`, kiểm `SHA256SUMS` trừ notebook và `nhan/`); A0–A6 trên ca 6bb6cab2, mỗi bước có hình (thô; adapter; E1 và phân bố N/A; cổng G3 dạng r_A − r_N theo −log10 p; bản đồ nhiệt cờ × lớp; đồ thị gọi có cạnh E2 và đường kế thừa E5; xếp hạng và live-down); B: 6 ca từ gói thô, so hai lớp, bảng, lưới đồ thị 6 ca, ví dụ E5 (5d554d05) và H5 (59bb0a34); ô chấm là ô duy nhất mở file nhãn (tự kiểm hash file nhãn); C: giới hạn có nguồn.
- Đọc code để mô tả đúng cơ chế: cờ E4 = `p < α và r_A > r_N` (`m1/e4.py::cham_phan_vi`); G3 lùi về `G0:chinh_xac` khi không đủ khối (`m1/cong.py::p_theo_G3`); H5 đặt dịch vụ chết im lên trên tầng 1 với khóa `[key[0] hạng đầu + 1, 0, …]` (`m1_ft/thanh_phan/h4_h5.py:153–156`); H8-san bỏ cờ khi độ vượt trung bình của mẫu A trên h nhỏ hơn 1 ms (`h8_san.py`); lớp thực thể tầng 1/2/3 = `tu_sinh`/`ke_thua`/`binh_thuong` (`m1/chuoi.py:650`).
- Câu giới hạn PAUSE-PAYMENT viết theo đúng mức của nguồn: cơ chế mốc t̂ muộn đã kiểm trên hai ca khác (`results/T-078/ket-qua-kiem.md`); với `ead7e419` là ứng viên chưa kiểm riêng (`results/T-079/bang-theo-o.md`).

**Bước 4 — chạy thử trên laptop** (`D:/RCA-ext/envs/T-080-nb`, gói `D:/RCA-archive/T-080/goi/rca-v082`, 124 file). Kết quả gom ở `results/T-080/kiem/so-truong-laptop.json`; thư mục ra ở `D:/RCA-archive/T-080/chay-thu/`.
- `laptop-0-loi`: bản đầu, dừng ở ô 30 (KeyError khi vẽ khóa H5 `3.0`); đã sửa hàm vẽ. Trước khi lỗi, mục B đã chạy hết 6 ca: 6/6 tương đương ở cả hai lớp. Máy vào chế độ chờ 11:24:48–12:20:52 (+07, Kernel-Power 506/507) trong ô adapter, nên số giây ô đó không dùng được.
- `laptop-1` (bản giữa): 21/21 ô, không lỗi (`#/luot/laptop-1/dat` true). Không có sự kiện chờ.
- `laptop-2` (bản đủ hình): 21/21 ô, không lỗi. Máy vào chế độ chờ 12:55:33–13:04:08 (+07): V082 ca 4622d5ce 590,5 s không dùng được.
- Cả ba lượt chạy hết mục B: `method-input` 6/6 **trùng byte** bản P7; đầu ra V082 6/6 **tương đương theo trường**, 0 lệch rời rạc; số thực khác theo ca: 4, 6, 16, 19, 27, 5; sai số tương đối lớn nhất 7,0e-15 (59bb0a34). Nguồn: `#/luot/laptop-2/ket_qua/ca/<ca>/method_input`, `.../dau_ra_v082`.
- Thời gian (lượt không có sự kiện chờ, `laptop-1`): adapter 24–31 s/ca, V082 32–81 s/ca, cả notebook 759 s. Lượt đầu (trước khi máy ngủ) nhanh hơn khoảng 2,5 lần; thời gian trên laptop dao động, không dùng làm số so sánh. RAM đỉnh 895–917 MB.
- `dung_dau_vao` tự chạy `hop_dong.vi_pham_truong_cam` và `vi_pham_gia_tri` trên đầu vào dựng lại; cả 6 ca không ném lỗi.
- Không ghi `.pyc`: 0 file trong bản chụp `goc-12/src`, gói, bản giải nén, `results/T-080`.

**Bước 5 — đóng gói và kiểm sạch:**
- `rca-v082.zip` (194,4 MB, 125 file). Thông tin ở `results/T-080/kiem/dong-goi.json`.
- `sach-1`: giải nén zip vào thư mục trống `D:/RCA-archive/T-080/kiem-sach/giai-nen/`. Môi trường sạch `D:/RCA-archive/T-080/kiem-sach/venv`: numpy, scipy, pandas, networkx, matplotlib theo `freeze-m1.txt`; không có drain3, cachetools, jsonpickle. Notebook tự cài 3 gói đó từ `wheels/` bằng `--no-index`; 124 file khớp `SHA256SUMS`; 21/21 ô, 6/6 tương đương hai lớp (`#/luot/sach-1/dat` true). Có một sự kiện chờ ngắn 13:15:34 (+07).
- Sau `sach-1`, sửa hai ô chữ: nguồn "4/10" ghi đủ 7/10 (a) và 4/10 (b) theo mục Tổng của `bang-theo-o.md`; bỏ số "17 thực thể" viết cứng. Kiểm bằng script: 21 ô mã trùng nguyên văn bản đã kiểm; `SHA256SUMS` của gói chỉ khác dòng notebook. Zip đã kiểm giữ tên `D:/RCA-archive/T-080/rca-v082-da-kiem-sach-1.zip`; zip cuối `rca-v082.zip` (`testzip` đạt).
- Môi trường sạch đặt trong `D:/RCA-archive/T-080/` (trong phạm vi ghi); gói cài lấy từ PyPI/bộ đệm pip, cùng bản với `T-080-nb`.

**Đối chiếu tiêu chí xong:**
1. Đạt trên laptop (`laptop-1`, `laptop-2`, `sach-1`).
2. Đạt: chỉ ô chấm (ô 32) mở `nhan/nhan-6-ca.json`; ô kiểm gói bỏ qua `nhan/` (đếm bằng script trên các ô mã).
3. Đạt: A0 (hình 3), A1–A6 mỗi bước ít nhất một hình; A5 là đồ thị dịch vụ. Hình ở `D:/RCA-archive/T-080/chay-thu/laptop-2/hinh/`.
4. Đạt (`sach-1`).
5. Chưa: chờ Minh chạy trên Kaggle (bước 6).

**Câu hỏi nguồn trả lời tới đâu:** pipeline từ gói thô tái lập được đầu vào (trùng byte) và đầu ra V082 (tương đương theo trường) trên laptop x86 với thư viện ghim. Trên Kaggle thư viện mới hơn: chưa kiểm. Notebook là bản trình bày; không thêm bằng chứng mới về hiệu quả phương pháp (6 ca chọn để minh họa, kết quả chấm 4/6 đúng như sổ T-079).

**Chưa chắc / cần Minh:**
- Kaggle dùng numpy/scipy/pandas/networkx khác bản ghim; tương đương theo trường trên Kaggle chưa kiểm. Nếu lệch, xử lý theo SPEC mục Rủi ro.
- Thời gian chạy trên laptop dao động mạnh giữa các lượt (máy ngủ, tải máy); chỉ báo khoảng.
- `REVIEW-5.md` chưa có trong "Phạm vi ghi" của SPEC bản 4 (chỉ tới `REVIEW-4.md`); lượt soát kết quả cần Minh cho phép tên file đó, hoặc Codex trả lời trong chat.

**Bước tiếp theo:**
- Minh tải `D:/RCA-archive/T-080/rca-v082.zip` lên Kaggle theo `results/T-080/HUONG-DAN-KAGGLE.md`, chạy, gửi lại phần in của mục B và `ket-qua.json`.
- Nếu Minh cho: Codex soát kết quả theo prompt dưới.
- Lệnh cuối đã chạy: `py -3 -B results/T-080/tong_hop_kiem.py --luot … --zip D:/RCA-archive/T-080/rca-v082.zip --goi D:/RCA-archive/T-080/goi/rca-v082`.

## Prompt bàn giao: Codex soát kết quả T-080 (lượt 5)

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-080, tasks/T-080-notebook-v082/SPEC.md (bản 4).
- Công đoạn: soát kết quả.
- Gói/cổng: P9/P10, trình bày phương pháp đã chốt, ngoài G0–G4; không kèm khối trọng tâm cổng.
- Người làm và người phản biện chính thức: người làm Claude, người phản biện Codex.
- Tài liệu gốc: tasks/T-080-notebook-v082/SPEC.md (bản 4), tasks/T-080-notebook-v082/LOG.md (tới mục "Phiên 1 (tiếp 8)").
- Yêu cầu của Minh cho bản 4 (trích nguyên văn, đã chép vào SPEC mục Mục tiêu): "TÔI MUỐN LÀM PIPE LINE LÀ ĐI TỪ RAW CHỨ KHÔNG PHẢI METHOD INPUT"; "TÔI CẦN 1 PIPE LINE TRÊN KAGGLE CHUẨN"; "TRONG PIPELINE TÔI MUỐN TỪNG BƯỚC ĐỀU PHẢI CÓ TRỰC QUAN NHÉ, VẼ ĐƯỢC HÌNH THÌ CÀNG TỐT, KỂ CẢ BƯỚC VẼ ĐỒ THỊ, CÓ THỂ KHÔNG GIỐNG TRÊN GRAFANA NHƯNG CẦN THỂ HIỆN ĐƯỢC HÌNH DẠNG CỦA DATA"; không lọc dữ liệu nhạy cảm ("ĐÂY LÀ ĐỒ ÁN, CHẲNG CÓ GÌ CẦN BẢO MẬT CẢ").
- Phản biện và phản hồi trước: tasks/T-080-notebook-v082/REVIEW.md, REVIEW-2.md, REVIEW-3.md, REVIEW-4.md (soát SPEC bản 1–4), mỗi bản kèm bảng phản hồi của người làm nếu có.
- Code và kết quả liên quan: results/T-080/ (rca_v082_nguon.py, rca_v082.ipynb, tao_notebook.py, chay_thu.py, dong_goi.py, so_truong.py, tong_hop_kiem.py, HUONG-DAN-KAGGLE.md, kiem/so-truong-laptop.json, kiem/dong-goi.json, kiem/moi-truong.json, kiem/buoc1.json); bản chụp mã D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/{m1,m1_ft,p3}; gói D:/RCA-archive/T-080/goi/rca-v082 (kèm SHA256SUMS) và D:/RCA-archive/T-080/rca-v082.zip; các lượt chạy D:/RCA-archive/T-080/chay-thu/{laptop-0-loi,laptop-1,laptop-2,sach-1} (nhat-ky.txt, chay-thu.json, ket-qua.json, hinh/); dữ liệu D:/RCA-archive/T-080/ca/obs-rca/ (kèm obs.sha256, obs-raw.sha256); results/T-064/bien-the/V082-V066+H8a/cau-hinh.json; results/T-064/dap-an-dev3.json; results/T-078/ket-qua-kiem.md; results/T-079/bang-theo-o.md. Môi trường: D:/RCA-ext/envs/T-080-nb; môi trường sạch D:/RCA-archive/T-080/kiem-sach/venv. Lệnh chạy lại: python -B results/T-080/chay_thu.py --goi <thư mục gói> --ra <thư mục ra mới>.
- Phạm vi ghi được Minh cho phép trong lượt này: <Minh điền: tasks/T-080-notebook-v082/REVIEW-5.md, hoặc chỉ trả lời trong chat>.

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
```

# T-080 — Notebook trình bày luồng phương pháp chốt (lõi P7 + V082), bản chính

- **Trạng thái:** bản 4, đã duyệt 04/12/2026. Bản 1 duyệt 04/12/2026 (Minh, chat: "duyệt spec sau đó viết prompt bám theo khung prompt mẫu, gửi cho codex yêu cầu phản biện qua cli"). Bản 2 sửa theo `REVIEW.md` R1, R2 và điểm tự soát N1–N3 (Minh: "Duyệt sửa SPEC", 04/12/2026); danh sách thay đổi ở LOG phiên 1. Bản 3 sửa theo `REVIEW-2.md` R1, R2 (Minh: "Duyệt sửa bản 3", 04/12/2026); danh sách ở LOG phiên 1 (tiếp 3). Bản 4: đi từ gói ca thô, mỗi bước có trực quan, bỏ bước soát dữ liệu (Minh: "DUYỆT BẢN 4, …", 04/12/2026); danh sách ở LOG phiên 1 (tiếp 6). Sửa mô tả nguồn gói thô theo `REVIEW-4.md` R1 (Minh: "Duyệt, làm tiếp", 04/12/2026).
- **Người làm:** Claude. **Người phản biện:** Codex.
- **Thuộc gói MRP:** P9/P10 (trình bày phương pháp đã chốt). Ngoài cổng G0–G4.

## Mục tiêu

Minh cần một notebook mang cho cô xem và để nhóm hiểu luồng phương pháp. Lời Minh (chat, 03–04/12/2026):
- "tôi muốn đưa pipeline chính lên 1 notebook của kaggle được không ? giảng viên muốn trực quan";
- "tôi không cần online tôi chỉ cần pipeline chính thôi … các phần không phải phương pháp chốt chính thì đừng cho vào";
- "trước tiên tôi muốn tạo bản chính mà chưa có các phần đã tắt";
- "TÔI MUỐN LÀM PIPE LINE LÀ ĐI TỪ RAW CHỨ KHÔNG PHẢI METHOD INPUT … TÔI CẦN 1 PIPE LINE TRÊN KAGGLE CHUẨN" (04/12);
- "TRONG PIPELINE TÔI MUỐN TỪNG BƯỚC ĐỀU PHẢI CÓ TRỰC QUAN NHÉ, VẼ ĐƯỢC HÌNH THÌ CÀNG TỐT, KỂ CẢ BƯỚC VẼ ĐỒ THỊ, CÓ THỂ KHÔNG GIỐNG TRÊN GRAFANA NHƯNG CẦN THỂ HIỆN ĐƯỢC HÌNH DẠNG CỦA DATA" (04/12);
- không lọc dữ liệu nhạy cảm: đây là đồ án (04/12).

Nguồn chi phối: AGENTS mục 10 ("viết sao cho cô đọc hiểu mà không cần đọc repo"); DT18 và hướng dẫn của cô về đầu ra chẩn đoán có dùng đồ thị (`docs/reference/sources/DT18-de-tai-va-nhiem-vu.md`, `docs/reference/sources/advisor-2026-09-23.md`).

Loại task: trình bày và tái lập. Không đánh giá mới, không chọn hay đổi phương pháp. Kết quả trên 6 ca chỉ để minh họa, không dùng để so sánh hay kết luận hiệu quả.

## Câu hỏi, bằng chứng và quyết định

| Câu hỏi | Lựa chọn cần phân xử; giải thích khác | Phép kiểm và bằng chứng | Kết quả có thể | Phần thiếu và phụ thuộc |
|---|---|---|---|---|
| Notebook có chạy đúng bản phương pháp đã chạy trên máy không? | Đúng bản; hoặc lệch do mã, cấu hình, đầu vào, phiên bản thư viện hay nền máy (obs ARM, laptop và Kaggle x86) | In `ma_nguon_sha256` (phải bằng `b0f79a4d…`, hash của `m1` + `m1_ft` theo `m1_ft.chay.sha_ma_nguon`); chạy V082 trên 6 ca; so đầu ra với `method-output-1.json` đã lưu trên obs theo tiêu chí "tương đương theo trường" (mục Kiểm đúng đắn) | 6/6 tương đương theo trường: tái lập đúng ở mức đó, trên đúng môi trường đã so. Trường rời rạc lệch: dừng, tách nguyên nhân | Đã có lượt x86 lệch byte với obs (5/5 cặp trên laptop `py312-pin`, `results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md` dòng 3–4; WHY-81), nên không đặt trùng byte làm tiêu chí; nguyên nhân lệch số học chưa tách (thư viện/build hay nền máy) |
| Đầu vào phương pháp dựng từ gói ca thô có đúng bản P7 đã dựng trên obs không? | Đúng; hoặc lệch do adapter, cấu hình P7, gói ca hay nền máy | Notebook chạy adapter (`doi_moc.dung_dau_vao`, cùng đường `chay_ca.py --dung-lai-dau-vao`) trên `cases/<ca>/`; so `method-input` dựng được với `outputs/<ca>/method-input.json` đã lưu, theo tiêu chí tương đương theo trường (mục Kiểm đúng đắn) | 6/6 tương đương: đầu vào đúng ở mức đó. Lệch trường rời rạc: dừng, báo Minh | Trùng byte chưa biết trên x86; báo số đo |
| Luồng có đọc được và nhìn được từng bước không? | — | Mỗi bước của mục A có ít nhất một hình vẽ từ trung gian thật của ca REDIS-BOOK, kèm bảng số: dữ liệu thô, đơn vị chấm, p của cổng G3, điểm z, cờ và lớp, đồ thị dịch vụ và cạnh, `inherited_by`, tầng, khóa xếp hạng | Người đọc lần được và thấy hình dạng dữ liệu từ gói thô tới kết luận | Hình tự vẽ bằng matplotlib/networkx, không cần giống Grafana |
| Nhãn có lọt vào phương pháp không? | — | Notebook chỉ đọc file nhãn ở mục chấm cuối; chạy `m1.hop_dong` trên đầu vào | Không lọt | Không áp dụng |

## Đầu vào

- **Mã phương pháp:** nguyên bản chụp `D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src/`, gồm `m1`, `m1_ft` và `p3`.
  - `p3` bắt buộc vì `m1/hop_dong.py` nhập `p3.ban_ghi` và `p3.nezha`.
  - Hash `b0f79a4d…` tính trên `m1` + `m1_ft` (cách tính từ T-064), đã kiểm trên laptop 04/12. `p3` kê sha256 riêng trong `SHA256SUMS` của gói.
  - Không dùng bản trong git (`src/` ở HEAD): nội dung trùng nhưng ký tự xuống dòng khác ở một số file, nên hash khác (`fbfef4d1…`).
- **Thư viện:** theo `results/T-044/requirements-m1.txt` và `results/T-044/freeze-m1.txt`. `m1/e3.py` nhập `drain3` khi nạp module kể cả khi E3 tắt, nên cần `drain3==0.9.11`, `cachetools==4.2.1`, `jsonpickle==1.5.1`.
- **Cấu hình V082:** `results/T-064/bien-the/V082-V066+H8a/cau-hinh.json`.
- **6 ca** (mã ca xác nhận trong `results/T-079/kiem/`):

| Mã ca | Ô | Chế độ | Vai trò trong notebook |
|---|---|---|---|
| `6bb6cab2` | REDIS-BOOK | (b) trực tuyến | ca chính để đi từng bước |
| `5d554d05` | EVENT-DB-LAT | (b) | lỗi ở service khác |
| `6f3d3659` | CPU-BOOK-2 | (b) | lỗi tài nguyên |
| `59bb0a34` | PAUSE-PAYMENT | (a) | H5 "chết im" có tác dụng |
| `ead7e419` | PAUSE-PAYMENT | (b) | cùng ô, H5 không bật (giới hạn đã biết, T-078) |
| `4622d5ce` | BINH-THUONG | (a) | ca không lỗi |

- **Dữ liệu mỗi ca trên obs** (chỉ đọc, `/srv/flashticket-rca/rca/`, xác định ở bước 1):
  - đầu vào của pipeline: gói ca thô `cases/<ca>/` đủ 6 file (`manifest.json`, `inventory.json`, `request.json`, `prometheus.json`, `raw-traces.jsonl`, `raw-logs.jsonl`; hash kiểm theo `manifest.json`), gói `bo-sung/<ca>/prometheus-bo-sung.json`, cấu hình khóa P7 `m1-p7-config.json`;
  - mốc so, không làm đầu vào: `outputs/<ca>/method-input.json` của P7, `v082/<ca>/method-output-1.json` và `summary.json`.
  - Cả 6 ca có `#/h8_adapter/doi_goi` false, không dời mốc (`results/T-080/kiem/buoc1.json`), nên đường dựng đầu vào không biến đổi gói metric.
- **Nhãn để chấm:** ô của từng ca theo sổ T-079; tập chấp nhận theo `results/T-064/dap-an-dev3.json`. Chỉ dùng ở mục chấm.
- **Môi trường chạy thử:** môi trường mới `D:/RCA-ext/envs/T-080-nb` (Python 3.12), cài từ `requirements-m1.txt` với ràng buộc `freeze-m1.txt`, cộng matplotlib. Không dùng `py312-pin` vì thiếu drain3, và không cài thêm vào môi trường dùng chung. Chạy thử bằng cách tách các ô code thành script, vì không cần nbconvert.

## Đầu ra

- `results/T-080/rca_v082.ipynb` — notebook, gồm:
  - **A. Luồng trên ca REDIS-BOOK `6bb6cab2`**, mỗi bước có hình (matplotlib/networkx) vẽ từ trung gian thật, kèm bảng số; dự kiến hình như sau:
    0. dữ liệu thô: dòng thời gian một trace mẫu (dạng thác, span theo service), số span và dòng log theo service theo thời gian, vài chuỗi metric thô; mô tả bằng chữ bước xuất gói: trace/log từ bản chụp Collector capture, metric từ Prometheus;
    1. adapter → đầu vào phương pháp: số span/log/chuỗi metric, span mất cha, chuỗi không ánh xạ; trục thời gian có mốc t và hai cửa sổ N/A;
    2. đơn vị chấm (E1 thời gian tự thân, E2 cạnh): một cây span minh họa phần tự thân bị trừ phần con; phân bố giá trị đơn vị ở N và A;
    3. cổng G3 và điểm z: phân bố N so với A của các đơn vị có cờ, p của cổng, cột điểm z;
    4. cờ và lớp lan ngược / lan xuôi / không lan: bản đồ nhiệt thực thể × kênh;
    5. đồ thị dịch vụ và E5 (tự sinh / kế thừa): vẽ đồ thị gọi, nút tô theo `F_raw`/`F_I`, cạnh có bằng chứng E2 đánh dấu, mũi tên kế thừa `inherited_by`;
    6. xếp hạng và kết luận, kèm H5, H8-san, H8-adapter: cột khóa xếp hạng và nhóm hòa; dòng thời gian liveness của H5.
  - Danh sách hình trên là dự kiến; hình cụ thể chọn theo trung gian thật, mỗi bước ít nhất một hình.
  - **B. Pipeline trên 6 ca, từ gói thô:** hash mã nguồn; so `method-input` dựng được và đầu ra V082 với bản lưu theo trường (bảng trường rời rạc bằng/lệch, sai số số thực lớn nhất); bảng và hình hạng 1. Chấm theo đáp án ở ô cuối của mục B.
  - **C. Giới hạn** (chữ, có nguồn):
    - trực tuyến đúng 4/10 (`results/T-079/bang-theo-o.md`); PAUSE-PAYMENT trực tuyến sai do H5 không bật (`results/T-078/ket-qua-kiem.md`);
    - bước xuất gói ca (trace/log từ Collector capture, metric từ Prometheus) cần hệ thống đang chạy, không chạy trên Kaggle;
    - kết quả so với bản chạy trên obs theo đúng số đo của môi trường đang chạy: tương đương theo trường hay không, trùng byte hay không, sai số số thực lớn nhất;
    - ca khỏe vẫn bị báo `CAUSE_FOUND`;
    - mỗi ô một lần;
    - V082 được chọn trên dev (`results/T-064/ho-so-chon.md`).
- `results/T-080/dong_goi.py` — dựng thư mục gói từ bản chụp mã (`m1`, `m1_ft`, `p3`), wheel thư viện, dữ liệu 6 ca và nhãn; ghi `SHA256SUMS`.
- `results/T-080/so_truong.py` — so một đầu ra chạy lại với bản lưu theo tiêu chí tương đương theo trường; dùng chung cho chạy thử và cho notebook.
- `results/T-080/chay_thu.py` — tách các ô code của notebook và chạy bằng `T-080-nb`, ghi kết quả kiểm.
- `results/T-080/kiem/` — kết quả chạy thử, kiểm hash, so theo trường.
- `results/T-080/HUONG-DAN-KAGGLE.md` — các bước Minh tải lên Kaggle.
- `D:/RCA-archive/T-080/` (ngoài git) — dữ liệu 6 ca kéo từ obs (gồm gói thô), wheel thư viện, thư mục gói và `rca-v082.zip`.

## Phạm vi ghi

- `tasks/T-080-notebook-v082/LOG.md`
- `results/T-080/`
- `D:/RCA-archive/T-080/`
- `D:/RCA-ext/envs/T-080-nb/` (môi trường mới)
- Tải từ PyPI: các gói trong `requirements-m1.txt`/`freeze-m1.txt` cần cho `T-080-nb`, matplotlib, và wheel `drain3==0.9.11`, `cachetools==4.2.1`, `jsonpickle==1.5.1` cho gói Kaggle. Tổng dưới 200 MB.
- Dòng T-080 trong `docs/STATE.md`
- Bản phản biện của Codex: `REVIEW.md`, `REVIEW-2.md`, `REVIEW-3.md`, `REVIEW-4.md` trong thư mục task, mỗi bản trong lượt Minh cho phép

Không sửa `src/`, không sửa gì trên obs, không tải gì lên Kaggle (Minh tự tải).

## Các bước

0. **Dựng môi trường `T-080-nb`** và tải wheel.
   - Kiểm: phiên bản numpy, scipy, pandas, networkx, drain3, cachetools, jsonpickle khớp `freeze-m1.txt`; nạp được `m1_ft.chay` từ bản chụp; `sha_ma_nguon()` = `b0f79a4d…`.
1. **Kéo dữ liệu 6 ca từ obs** về `D:/RCA-archive/T-080/ca/`: chỉ đọc, dùng cách gọi máy hiện có (Minh cho `sudo -n` chỉ đọc ở vùng `rca`). Ghi sha256 hai đầu. Bản 4 kéo thêm `raw-*.jsonl` của 6 ca (2,8 GB) và `m1-p7-config.json`.
   - Kiểm: hash hai đầu khớp.
   - Đọc `summary.json` của cả 6 ca: `trung_sha` true; `ma_nguon_sha256` = `b0f79a4d…`; `cau_hinh_sha256` khớp cấu hình V082; `output_sha256` khớp sha256 của `method-output-1.json` đã kéo. Ca nào lệch thì dừng, báo Minh.
   - Đọc `#/h8_adapter/doi_goi` trong `summary.json`: ca nào đã đi đường dựng lại đầu vào thì kéo đủ file gói ca cho đường đó.
2. **Bỏ** (bản 4, Minh 04/12: không lọc dữ liệu).
3. **Viết notebook và script đóng gói.**
   - Kiểm: notebook không đọc nhãn trước ô chấm (tìm đường dẫn file nhãn trong các ô); mọi số trong phần chữ có nguồn; mỗi bước của mục A có ít nhất một hình vẽ từ trung gian thật.
4. **Chạy thử trên laptop** bằng `chay_thu.py` với `T-080-nb`.
   - Kiểm: chạy hết không lỗi; hash mã = `b0f79a4d…`; 6/6 `method-input` và 6/6 đầu ra V082 tương đương theo trường với bản lưu (`so_truong.py`, ghi `kiem/so-truong-laptop.json`); `hop_dong` không báo trường cấm; ghi thời gian và RAM đỉnh của adapter và V082 từng ca.
5. **Đóng gói** `rca-v082.zip` kèm `SHA256SUMS`; viết `HUONG-DAN-KAGGLE.md`.
   - Kiểm: giải nén vào thư mục trống; cài thư viện từ thư mục `wheels/` của gói bằng `--no-index` vào môi trường tạm; chạy lại bước 4 từ gói.
6. **Minh tải lên Kaggle và chạy.** Em hỗ trợ đọc kết quả.
   - Kiểm: Minh xác nhận ô so theo trường trên Kaggle cho 6/6 tương đương; lệch thì xử lý theo mục Rủi ro.

## Kiểm đúng đắn

- **Tái lập: tương đương theo trường**, khai trước khi chạy, áp cho hai tầng: (1) `method-input` dựng từ gói thô so với `outputs/<ca>/method-input.json` của P7 (trường rời rạc: số và định danh span/log/chuỗi metric, inventory, aliases, `t`, tham số; số thực theo ngưỡng dưới); (2) đầu ra V082 so với `method-output-1.json` trên obs, đã có hai lần chạy trùng SHA ở T-079. Không có số công bố nào khác để đối chiếu.
  - **Trường rời rạc phải bằng nhau:** `status`, `verdict`; tập kênh có cờ cùng `F_raw`, `F_I`, `lop` của từng kênh; `inherited_by` (bên được giải thích, bên giải thích, đường, quy tắc, trạng thái); tầng từng thực thể; các khối và nhóm hòa trong `blocks`; thứ tự `entity_ranking`; chú thích `extra.m1_ft` của H5 (`chet_im`) và H8-adapter.
  - **Số thực:** liệt kê mọi con trỏ JSON có giá trị lệch. Chấp nhận khi sai số tương đối ≤ 1e-9 ở mọi con trỏ.
  - **Trùng byte:** vẫn so sha256 và báo, nhưng không bắt buộc. Lý do: đã có lượt x86 lệch byte với obs (5/5 cặp trên laptop `py312-pin`): `results/T-064/kiem/luot5/laptop-kiem/KET-QUA.md`, WHY-81.
  - Một trường rời rạc lệch, hoặc số thực lệch quá ngưỡng: dừng, báo Minh. Không đổi ngưỡng sau khi xem kết quả.
  - Notebook và LOG chỉ gọi là "tương đương theo trường", không gọi "trùng byte".
- Không nhãn: `hop_dong.vi_pham_truong_cam` trên đầu vào; nhãn chỉ nằm trong một file riêng, đọc ở ô chấm.
- Trung gian và hình ở phần A lấy thẳng từ đầu vào dựng được, bản ghi đầu ra (`extra`, `entity_ranking`, `blocks`) và các hàm của `src/m1`. Không tính lại theo cách khác; hình chỉ vẽ lại số đã có.
- Phần chữ mô tả cơ chế phải khớp code (`src/m1/e4.py`, `e5.py`, `xep_hang.py`, `chuoi.py`; `src/m1_ft/thanh_phan/h4_h5.py`, `h8_san.py`, `h8_adapter.py`).

## Tiêu chí xong

1. Notebook chạy hết trên laptop từ gói ca thô, không lỗi; hash mã `b0f79a4d…`; 6/6 `method-input` và 6/6 đầu ra V082 tương đương theo trường với bản lưu.
2. Không ô nào đọc nhãn trước ô chấm.
3. Mỗi bước 0–6 của mục A có ít nhất một hình vẽ từ trung gian thật, gồm hình đồ thị dịch vụ ở bước 5.
4. Gói zip giải nén, cài thư viện từ `wheels/` không cần Internet, chạy lại được, khớp `SHA256SUMS`.
5. Minh xác nhận chạy trên Kaggle: 6/6 tương đương theo trường, hoặc phần lệch đã được báo Minh và ghi rõ trong notebook.

Phạm vi kết luận theo môi trường:
- Laptop chỉ được gọi là tương đương theo trường khi đạt tiêu chí 1.
- Kaggle chỉ được gọi là tương đương theo trường khi đạt 6/6 trên Kaggle.
- Nếu Kaggle có lệch đã báo (nhánh sau của tiêu chí 5): đó là bản trình bày có giới hạn; notebook và LOG ghi "không xác nhận tái lập trên Kaggle", kèm phần lệch.

Đạt các tiêu chí này chỉ nói notebook trình bày đúng bản đã chạy, ở mức nêu trên cho từng môi trường. Không nói gì thêm về hiệu quả của phương pháp.

## Không làm

- Các thành phần đã tắt, đối chứng (C-d2, bỏ E1/E2/E5, E6b) và bảng hồ sơ đã thử: để bản sau, vì Minh muốn bản chính trước. Phần này cần cho câu hỏi "giá trị nằm ở bước nào"; đề xuất thành task nối tiếp khi Minh muốn.
- Chế độ trực tuyến (thu dữ liệu, bộ điều phối, Grafana): Minh không cần. Bước xuất gói ca (trace/log từ Collector capture, metric từ Prometheus) chỉ mô tả bằng chữ.
- Lọc dữ liệu nhạy cảm: Minh quyết không làm (04/12).
- SimpleRCA và các baseline: không thuộc phương pháp chốt.
- Đánh giá hay kết luận mới từ 6 ca.

## Chi phí ước lượng

- Khoảng 3–4 giờ phía người làm; Minh khoảng 30 phút trên Kaggle.
- Dữ liệu: 266 MB đã kéo ở bước 1 cộng `raw-*.jsonl` 2,8 GB (chưa nén). Zip ước 200–250 MB, suy từ hai gói `.tgz` hiện có (chưa đo). Tải thư viện từ PyPI dưới 200 MB. Tổng dưới 5 GB.
- Không có lượt chạy nào dự kiến dài quá 1 giờ. Thời gian và RAM của adapter (khoảng 370 MB trace mỗi ca) và V082 chưa đo; đo ở bước 4.

## Rủi ro và điều chưa chắc

- **Phiên bản thư viện và nền máy trên Kaggle (chưa kiểm).** Kaggle là x86 và dùng bản numpy/scipy mới hơn bản ghim.
  - drain3, cachetools, jsonpickle cài từ `wheels/` của gói, không cần Internet.
  - Ô đầu notebook in phiên bản numpy/scipy/pandas/networkx. Nếu Minh bật Internet thì `pip install` đúng bản ghim rồi khởi động lại; nếu không thì chạy với bản sẵn có.
  - Trong cả hai trường hợp, tiêu chí vẫn là tương đương theo trường. Lệch trường rời rạc thì báo Minh và ghi rõ trong notebook; không gọi "cùng thứ hạng" là đủ.
- **Nguyên nhân lệch số học giữa obs và x86 chưa tách** (thư viện/build hay nền máy). T-080 không cần tách; chỉ báo đúng mức tương đương đã đo.
- **RAM và thời gian adapter (chưa đo).** Laptop 16 GB, Kaggle khoảng 30 GB. Nếu laptop thiếu RAM: dừng, báo Minh; không đổi adapter.
- **Adapter trên x86 (chưa kiểm).** Đầu vào dựng lại có thể lệch số thực với bản dựng trên obs ARM; xử lý theo tiêu chí tương đương theo trường.
- **Đường dẫn dữ liệu trên obs** sau đợt dọn T-070 chưa kiểm cho từng ca. Bước 1 xác định; thiếu file thì dừng và báo.
- **Chọn 6 ca** là chọn để minh họa (ca đúng, ca sai, ca không lỗi). Không đại diện cho hiệu quả chung; notebook ghi điều này.

## Prompt bàn giao

Ở cuối `LOG.md`.

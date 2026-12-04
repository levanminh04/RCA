# Hướng dẫn chạy notebook T-080 trên Kaggle

Notebook `rca_v082.ipynb` chạy luồng phương pháp chốt (lõi P7 + V082) trên 6 ca, đi từ gói ca thô.
Minh tự tải lên Kaggle; agent không giữ khóa Kaggle.

## 1. Tệp cần tải lên

- `D:/RCA-archive/T-080/rca-v082.zip`: gói đủ cho notebook (mã `m1`, `m1_ft`, `p3`; 3 wheel; cấu hình; 6 gói ca thô; mốc so; file nhãn; `SHA256SUMS`; notebook).
  Kích thước và sha256 của zip ghi ở `results/T-080/kiem/dong-goi.json`.
- Notebook nằm trong zip (`rca-v082/rca_v082.ipynb`); bản giống hệt ở `results/T-080/rca_v082.ipynb`.

## 2. Tạo dataset

1. Kaggle → **Datasets** → **New Dataset**.
2. Kéo `rca-v082.zip` vào. Kaggle tự giải nén zip.
3. Đặt tên (ví dụ `rca-v082`), để **Private**, bấm **Create**. Chờ Kaggle xử lý xong.

## 3. Tạo notebook

1. Kaggle → **Code** → **New Notebook** → **File** → **Import Notebook** → chọn `results/T-080/rca_v082.ipynb` trên máy.
2. Bên phải: **Add Input** → **Datasets** → chọn dataset vừa tạo.
3. **Settings**: Accelerator = None (không cần GPU). Internet có thể tắt: 3 thư viện thiếu được cài từ `wheels/` của gói.
4. **Run All**.

Notebook tự tìm gói trong `/kaggle/input` (thư mục có `SHA256SUMS`, `src/m1_ft`, `ca/cases`).
Kết quả ghi vào `/kaggle/working/ra/ket-qua.json`.

## 4. Đọc kết quả

- Ô đầu in phiên bản Python và thư viện. Kaggle dùng numpy/scipy/pandas/networkx mới hơn bản ghim; ô in rõ bản nào khác.
- Ô "Kiểm toàn vẹn gói" phải báo `lệch: không`.
- Mục B in từng ca: `method-input tương đương`, `đầu ra tương đương`, và dòng cuối `6/6 tương đương theo trường (đầu vào và đầu ra): True`.
- Nếu có ca `False`: chép nguyên phần in của ô đó và tải `ket-qua.json` (tab **Output**) gửi agent. Theo SPEC mục Rủi ro,
  lệch trường rời rạc thì báo và ghi rõ trong notebook; không gọi "cùng thứ hạng" là đủ.

## 5. Thời gian dự kiến

Trên laptop (i5-1240P), một lượt đủ notebook mất khoảng thời gian ghi ở `results/T-080/kiem/so-truong-laptop.json`
(trường `tong_giay`). Kaggle chưa đo.

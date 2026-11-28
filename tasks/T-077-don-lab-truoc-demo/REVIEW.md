# Phản biện T-077 — bước 1 trên laptop

- **Người phản biện** Codex · 29/11/2026. Người làm là Claude.
- **Công đoạn** Soát kết quả T-077 trước khi push và triển khai. Lượt đầu, ngoài G0–G4, P9/P10. Lượt này cũng kiểm bản sửa T-070 REVIEW-7 theo chỉ định của Minh.
- **Đã đọc** AGENTS hai repo, STATE, SPEC/LOG T-077 và T-070, mục kê đồ sót trong LOG T-076, SPEC T-076 bước 10, README T-077, runbook T-076, khai trước E5, MRP P9/P10, DT18, hướng dẫn của cô, WHY, DECISIONS, LESSONS và bảy bản phản biện T-070 cùng bảng đáp.
- **Tự soát độc lập** Trước khi mở các bản phản biện cũ, tôi đối chiếu đích gửi và hai Compose với mã bộ nhận, lần theo khởi tạo/công bố G1 và nhận đầu ra tải, đọc các bước A, C và hai chiều triển khai. Tôi ghi nhận sớm việc ngừng bộ cũ trước khi fetch, Test Grafana tùy chọn, lệnh checkout thiếu Git và gốc D3 thiếu file mới. Sau đó mới đối chiếu phản hồi T-070 và chạy các đối chứng dưới đây.
- **Phiên bản** `git diff c1da15f beae4c1 --stat` cho 13 đường dẫn. Đọc thay đổi riêng ở `d04d58f`, `3579464`, `beae4c1` và diff cộng dồn. `git status --short --branch` ở lab cho cây sạch, main đi trước origin/main sáu commit. Đọc trực tiếp obs, còn app/tải ở `c1da15f` theo Minh và kiểm kê ngày 28/11.

## Kết luận chung

Cấu hình tách hai bộ nhận đạt phép kiểm trên laptop. Bản sửa T-070 bảo vệ đúng nhánh nhận nhầm ID và khởi tạo G1 bị ngắt đã nêu ở REVIEW-7. **Đề xuất tiếp tục phản biện, chưa duyệt dùng quy trình hiện tại để chuyển ba máy.** Trở ngại chính là có thể mất đường nhận trong lúc chờ Git/Grafana, phép nghiệm thu bỏ qua nguồn gửi thật, và hướng dẫn triển khai hoặc hoàn tác có lệnh không thực thi được. D3 của T-076 còn cho phép chọn một commit thiếu bộ nhận mới. Chưa có lượt triển khai hay diễn tập mới để nghiệm thu năm tiêu chí sạch hoặc kết luận về chất lượng RCA.

## Các điểm

### R1. Gỡ bộ nhận trước khi sẵn sàng chuyển đích — CHẶN triển khai obs theo §3 và hoàn tác khi chuyển dở

**Bằng chứng.** `results/T-077/README.md:46–51` cho `down` project cũ, sau đó mới fetch, checkout, tạo env và bật bộ mới. Nếu fetch lỗi ngay sau down, Grafana vẫn gọi alias cũ và không có bộ nhận. Ngay cả khi bộ mới đã healthy ở bước 5, Grafana còn dùng URL cũ tới khi nạp cấu hình ở bước 6. §4 bắt đầu bằng Compose mới dù ở tình huống vừa nêu checkout vẫn chỉ có Compose cũ. Bản sao env có tên cố định và lệnh sao lưu ghi đè nếu gọi lại.

**Đối chiếu thực tế.** `docker inspect` chỉ đọc trên obs cho alias cũ `t072-bo-nhan`, user `1001:1001`, bind tới `/srv/flashticket-rca/alerts/bo-nhan`. Bản mới ghi cùng thư mục. Project, tên container và alias của nó khác bộ cũ. Hai bộ có thể cùng tồn tại trong lúc chuyển. Healthcheck của bộ nhẹ chỉ mở kết nối TCP theo chu kỳ 30 giây. Chờ trạng thái healthy sau down không đo được khoảng gián đoạn giao nhận mà SPEC giới hạn ở vài giây. Đây là mâu thuẫn của quy trình, chưa có bằng chứng máy đã mất tin.

**Đề xuất Minh.** Đảo thứ tự trong README. Khi bộ cũ còn hoạt động, tải và kiểm đúng SHA, giữ env gốc không ghi đè, chuẩn bị env mới, bật bộ mới trên cùng mạng. Chuyển đích qua Grafana, kiểm R2 rồi mới dừng đúng bộ cũ. Chỉ một đích nhận chính ở mỗi thời điểm. Giữ cách gọi bộ cũ từ revision cũ khi checkout mới không còn `compose.yaml` (chẳng hạn cấu hình từ `git show` và đặt rõ thư mục project). Ghi cách lui từ hai trạng thái “chưa chuyển đích” và “đã chuyển đích”, xác nhận giao nhận qua đích được khôi phục rồi mới gỡ bộ còn lại. Trình Minh phần đổi thứ tự so với SPEC. Chi phí là hai bộ nhẹ cùng chạy ngắn hạn. Nếu Minh chọn dừng trước, cần chấp nhận cửa sổ bảo trì chưa có cận trên và ghi riêng thời gian bộ nhận với thời gian Grafana sẵn sàng.

### R2. POST trực tiếp có thể đạt khi Grafana gửi sai đích — CHẶN nghiệm thu chuyển và hoàn tác tuyến cảnh báo

`results/T-077/README.md:50–56` coi Test của integration là tùy chọn. SPEC bước 4 và mục “Kiểm đúng đắn” yêu cầu Test integration và kiểm tin mới. `observability/alert-receiver/bo_nhan.py::do_POST` ghi bất kỳ thân POST và đường dẫn vào file. Vì vậy POST từ container khác tới alias mới vẫn tăng đúng một dòng nếu Grafana còn cấu hình URL cũ. Nếu có tin thật đồng thời, đếm tăng đúng một cũng có thể bác nhầm một lần Test thành công. Sau hoàn tác chỉ có restart, chưa xác nhận đích cũ nhận lại.

**Đề xuất Minh.** Dùng Test của đúng integration `t072-webhook` ở hai chiều. Đối chiếu thời điểm, đường nhận và nội dung Test trong dòng mới, kiểm UID/tiêu đề luật đã nạp. Kiểm trước khi gỡ bộ ở đích trước đó. Có thể giữ POST trực tiếp để tìm đoạn hỏng. Nếu chưa có phiên Grafana để bấm Test, giữ trạng thái chờ xác nhận đầu cuối. Log đọc từ mốc restart và tách lỗi của cấu hình alerting khỏi lỗi plugin có sẵn trong hồ sơ `don/sau-buoc-2/README.md`; lỗi provisioning còn lại phải được ghi đúng theo tiêu chí Minh duyệt.

### R3. Lệnh Git trên app/tải và nhánh pull chưa đảm bảo đúng commit — CHẶN dùng nguyên lệnh để đồng bộ và lui ba máy

`results/T-077/README.md:52` viết `git -C /opt/flashticket-rca fetch && checkout --detach $S`. Shell chạy `checkout` như một chương trình riêng. §4 cũng viết `checkout c1da15f`. Kiểm `command -v checkout` trên obs không tìm thấy lệnh. `git -C` chỉ tác động đến một lần gọi Git. Bước 0 và bước 3 còn dựa vào thư mục hiện hành cho `git status`. `pull --ff-only` có thể thành công nhưng trả HEAD khác S nếu main đã tiến tiếp. Cây sạch vẫn có thể ở sai revision. Phép kiểm “rảnh” ở bước 0 cũng bỏ `chuoi_tai` và container k6 đang chạy độc lập sau khi lệnh `tai_linux start` thoát.

**Đề xuất Minh.** Dùng `git -C /opt/flashticket-rca` cho từng lệnh, checkout detached đúng SHA đã duyệt ở cả ba máy, so HEAD với SHA đích và kiểm cây sạch trước/sau, kể cả chiều lui. Ghi máy nào đã đổi để nếu app hoặc tải thất bại chỉ lui các máy đã đổi. Trên obs dùng danh sách bộ điều phối của D6; trên máy tải kiểm container k6 đang chạy trước khi chuyển. Các lệnh này đọc nhanh. Không cần restart dịch vụ app/tải.

### R4. Bằng chứng cho mã luật ở cảnh báo lỗi nguồn chưa nối được tới đúng bản Grafana trên obs — CHẶN riêng khẳng định đổi title an toàn cho nhánh này

**Đã xác nhận.** Mã nguồn công khai của Grafana ở tag 13.3.0 đưa nhãn luật vào trạng thái. Khi gửi lỗi, Grafana sao chép nhãn, thay tên cảnh báo và giữ tên luật ở `rulename`. Cả 11 luật có `labels.t072_uid` bằng UID. `incidents.py::ma_luat` ưu tiên nhãn đó. Với hành vi của tag, đổi title giữ nguyên mã luật, kể cả `DatasourceError`. [Mã tạo trạng thái](https://github.com/grafana/grafana/blob/v13.3.0/pkg/services/ngalert/state/cache.go) · [Mã tạo cảnh báo lỗi](https://github.com/grafana/grafana/blob/v13.3.0/pkg/services/ngalert/state/compat.go).

**Phần vượt bằng chứng.** `docker exec flash-ticket-obs-grafana grafana server -v` cho `13.3.0 (commit: 6f8ce3c693b4…, branch: release-13.3.0#patched)`. Trang phát hành công khai nối tag với `752e3462…`. Khi thử lấy đúng hai file ở SHA chạy thật qua raw GitHub, cả hai trả HTTP 404. Tôi giải mã `than → alerts[] → labels.alertname` trên toàn bộ webhook hiện có ở obs, được 14 request hợp lệ, 14 cảnh báo, 0 `DatasourceError`/`DatasourceNoData`. Nếu bản vá giữ đường sao chép nhãn thì kết luận của Claude đúng. Nếu lỗi nguồn thiếu `t072_uid`, mã hiện tại trả `rulename` trước UID trong URL, nên title mới sẽ vào `luat.uid`. Kiểm thông báo Test thông thường không phân xử được hai trường hợp. Đây là thiếu bằng chứng đồng nhất hai bản dựng. Chưa thấy một cảnh báo bị gán sai. [Bản phát hành Grafana 13.3.0](https://github.com/grafana/grafana/releases/tag/v13.3.0).

**Đề xuất Minh.** Giữ tên hiển thị đã duyệt nếu đối chiếu được đúng hai đoạn ở bản dựng thực, hoặc một webhook lỗi nguồn phát từ đúng image/digest trên laptop cô lập cho thấy UID gốc. Phép thử sau cần Minh cho phép, ước tính vài phút khi image sẵn có; không gây lỗi nguồn trên obs. Nếu chưa thể kiểm, có thể giữ title cũ tạm cho đợt triển khai (mất tên dễ đọc), hoặc Minh chấp nhận giới hạn có ghi rõ. Cập nhật mức căn cứ trong README T-077 và hai tài liệu lab đang khẳng định nhánh dự phòng không dùng tới. Không có lý do đổi UID, nhãn hay ngưỡng.

### R5. Runbook cho phép gốc thiếu Compose mới và không có đường bắt đầu lại từ cấu hình giữ demo — CHẶN hai đường dùng tương ứng của T-076 bước 10

**Gốc triển khai.** D3 và §3 của `results/T-076/exp-app/runbook-online.md` còn nêu đích mặc định `94bb11e`; A1/A3/C4 đòi tên container và file mới. `git ls-tree -r --name-only 94bb11e observability/alert-receiver` chỉ có `bo_nhan.py` và `compose.yaml`. D2 cũng còn gọi lượt kiểm cũ. Nhánh “hoặc commit Minh chỉ định” cho phép một cách chạy đúng nhưng vẫn để nguyên một cách chắc chắn sai. **Sửa tối thiểu:** đồng bộ D2, D3, bảng §3 và căn cứ của cặp DEMO/HOAN-TAC với đúng SHA T-077 cuối cùng Minh duyệt sau lượt soát này. Giữ điều kiện D4. Chưa có quyền chuyển gốc thật.

**Quay lại demo.** Đoạn sau C7 cho phép bỏ C2–C4 để giữ cấu hình. Lúc đó Grafana còn hai integration, dashboard còn bộ demo và obs còn ở DEMO. Lần sau chạy A1/D3 lại đòi một integration, bộ dev và commit gốc. Đổi mã lượt hoặc gắn lại spool ở A3 không sửa được trạng thái bắt đầu A1. **Đề xuất:** ghi rõ cách thực hiện phần C còn thiếu với lượt cũ trước khi quay về D3 rồi A1, hoặc quy định một điểm tiếp tục riêng nếu Minh muốn giữ nguyên cấu hình giữa hai buổi. Đề xuất cách đầu vì dùng lại các bước đã có; mặt trái là có lần nạp lại Grafana. Bản nháp bước 10 vẫn cần quyết định độc lập của Minh.

### R6. Hai chỉ mục đầy đủ chưa đủ chứng minh mở lại được ca của các lần phát sau — CHẶN dùng A2 để xác nhận giữ được những ca đó

A2 dòng 98–103 đã sửa đúng việc so hai chiều: mục kỳ vọng là ca gốc cộng ca đã công bố. Phép so hash chỉ bao phủ file của lần khởi tạo. `g1_b.py:186–198` ghi file ca và bản cho giao diện, nối hai chỉ mục rồi gọi sinh đồ thị. Một ca mới có thể còn ID trong cả hai chỉ mục trong khi file mà giao diện cần đã thiếu. A6 mở một ca cũ có thể chọn đúng ca có file còn nguyên.

**Phản ví dụ trong bộ nhớ.** Đặt hai chỉ mục đều chứa `old,new`, manifest ban đầu chỉ có file `old.json`. Áp đúng điều kiện “mọi hash ban đầu khớp; tập ID hai bên bằng kỳ vọng, không trùng”. Bỏ `old.json` → sai; bỏ `new.json` → đúng. Đây là giới hạn của phép kiểm, chưa có ca thật bị mất. Trên obs đọc hai chỉ mục theo từng `ban` ở `dev` cho p7 28/28 ID, V082 53/53, V071 28/28; hiệu đối xứng bằng 0 cho mỗi bản. Chỉ V082 được hàm xuất hiện tại bổ sung ca.

**Đề xuất Minh.** Khi ghi một ca đã công bố vào hồ sơ lượt, ghi luôn đường dẫn và hash các file dùng để mở ca và đồ thị mà lượt đó thực sự đã xuất. Lần dùng lại, so thêm đúng các file ấy và ID của ca theo bản. Giữ nội dung hai chỉ mục gốc khi tạo lần đầu, vì danh sách đường dẫn + hash tự nó không khôi phục được nội dung nếu `dev` thay đổi. Dùng ngay hồ sơ `demo.md` đã có, chi phí đọc tệp theo số ca đã thêm. Nếu chỉ muốn xác nhận *danh sách ID*, thu hẹp kết luận A2 và giữ khả năng mở lại từng ca ở trạng thái chưa xác nhận. Không chặn lần khởi tạo đầu tiên.

### R7. Bảng tên thiếu lý do cho định danh giữ lại — KHÔNG CHẶN chạy Compose, còn thiếu tiêu chí sạch số 4

SPEC mục “Định danh nào giữ?” yêu cầu lý do trong `docs/name-map.md` của lab. README T-077 §1 nói lý do đã ở đó. Tại `beae4c1`, tra trực tiếp file không có `T072-i1-1`, `T072-bieu-thuc-1`, `T068_GAY_LOI_DO_THI` và không giải thích tên toxic `t063`. Trong mã thực, `incidents.py` dùng tên lược đồ, `rules.yaml` ghi phiên bản biểu thức, `sau_v082.py` dùng cờ và `inject.py` tạo/gỡ toxic cùng tên. Bản đồ đã có đường dời của `g1_export.py` và `test-environment/` nhưng đường dời không giải thích đủ các ngoại lệ tương thích. Câu E5 “dẫn theo UID” cũng quá rộng: tìm `t072-` trong bản khai E5 đã kiểm hash cho 0 lần; `#/tieu_chi/ket_qua_chuc_nang` xét lớp, thời gian, dashboard và đầu ra.

**Đề xuất Minh.** Bổ sung đúng các mục D đã duyệt vào bảng với nơi sản xuất/tiêu thụ và lý do giữ. Dẫn mã bộ gom/lược đồ cho UID; dẫn E5 cho lớp cảnh báo và tiêu chí nghiệm thu. Giữ các định danh hiện hành để dữ liệu trước demo còn đọc được. Thao tác thay bảng sẽ tạo revision lab mới nếu Minh duyệt commit.

### R8. Một README đã sửa nằm ngoài danh sách file duyệt ban đầu — KHÔNG CHẶN mã chạy, cần làm rõ phạm vi khi duyệt push

`git diff --name-status beae4c1^ beae4c1` có `observability/grafana/provisioning/alerting/README.md`. SPEC “Phạm vi ghi” chỉ liệt kê `observability/grafana/README.md` ở nhánh Grafana, ngoài `rules.yaml`. Ngược lại, `rca/online/README.md` **có** trong phạm vi. Câu LOG gọi cả hai README là ngoài phạm vi sai ở file thứ hai. “README liên quan” trong Đầu ra giải thích ý định, chưa phải quyền thay một đường dẫn cụ thể. LOG đã báo sau khi sửa và ghi Minh duyệt commit local; không có bằng chứng đã xin đổi đúng đường dẫn trước thao tác. Đề xuất Minh giữ README ở ngay cạnh luật và xác nhận đích ấy khi chốt phạm vi. Chuyển nội dung lại vào README cấp trên tạo thêm diff và làm khó tra cứu. Không cần hoàn tác lịch sử.

## Đối chiếu các lượt trước

**T-077 chưa có bản trước. T-070 REVIEW-7 được kiểm từng điểm như sau.**

| Điểm và phản hồi | Đánh giá độc lập ở bản chuẩn bị triển khai |
|---|---|
| R1, nhận sau khi ID lệch | **Đúng, đã sửa cho đường bộ chuỗi.** Đọc ID mà `start` trả, nhánh `kiem`, `nhan`, CLI và phần đóng băng bản xuất. Test R7 giữ hàm điều phối thật. ID khác khi get lại → chỉ `get`, trả `chua_xac_minh`; ID khớp và telemetry lỗi → vẫn nhận với ID lúc phát; lỗi lệch ID ở receive không thử lại. Bản xuất cũ thiếu ID bị từ chối khi bên gọi đòi ID. Người gọi trực tiếp bỏ `--container-id` vẫn chọn container theo tag. Không suy mức bảo vệ của bộ chuỗi cho lệnh trực tiếp B14. Nếu dùng B14 để chứng nhận đúng lần phát, B8 đã lưu ID và B14 có thể truyền lại ngay, không cần sửa lab. |
| R2, hai chỉ mục khi dùng lại | **Đúng đối với lỗi một chiều, bản sửa đạt về tập ID.** Mất, thừa hoặc trùng ID đều trái điều kiện mới. Việc suy ra các ca còn mở được chỉ đúng một phần, xem R6. Script so A2 và lần chạy với bộ demo thật còn thuộc T-076. |
| R3, dấu tạm bị bỏ qua khi có chỉ mục | **Đúng, đã sửa.** `os.path.lexists(tam)` đứng trước nhánh chỉ mục. R7 chọn đúng hai trường hợp giống nhau ngoài dấu tạm, lần lượt dừng và trả `da_co`. Không cần chạy lại bộ tạo ca. |

**Các lượt T-070 trước.** Đánh giá dưới đây theo revision và phạm vi từng nhận xét. Bảy manifest ở `results/T-070/don/` khớp 94/94 dòng khi tính SHA-256 trên file thật (q4 12, sau-buoc-2 10, sau-buoc-3 15, sau-buoc-4-5 13, sau-don 16, truoc 5, tu-lab 23). Hiện trạng app/tải sau lần dọn cũ chỉ đối chiếu qua hồ sơ đã lưu.

| Lượt và điểm | Kết luận và căn cứ đối chiếu |
|---|---|
| 1 R1, R2 | **Đúng.** Bản cấu hình đã giải biến có thể chứa giá trị thật. Script chụp trong `don/truoc/` chọn trường/băm thay vì xuất toàn bộ. Bộ xuất G1 vẫn được nạp qua `sau_v082.nap_bo_xuat`. Blob `rca/lib/g1_export.py` trùng ở hai đầu diff triển khai. |
| 1 R3, R4, N2 | **Đúng.** Đường dẫn trong đồ thị phụ thuộc UID dashboard; diff triển khai không đổi dashboard. Kế hoạch B6 và hồ sơ sau bước 2 phân biệt quyền vào thư mục cha với không đọc được một file chưa biết có tồn tại. |
| 1 R5, R6 | **Đúng** về phụ thuộc khi bật máy và giữ một nơi quản lý tiến trình. `sau-buoc-3/app.json#/compose_dir` trỏ đến compose hiện hành, `#/schema_cjs` là thư mục; dữ kiện này không xác định ai tạo thư mục. `tai_linux.preflight` còn dùng helper phục hồi. |
| 1 R7, N1 | **Đúng** với điều kiện chuẩn bị đích ghi. `sau-buoc-4-5/README.md` và script Q3 giữ cờ theo ca và ghi lỗi glob của phép so đầu tiên. Chỉ dùng kết quả Q3 cho đường hồi quy đã chạy. |
| 1 R8, N4, R9 | **Đúng** cho thời điểm dọn cũ. Bảng B11, lệnh `lenh-4-bat.sh`, Q5 trong DECISIONS và hợp đồng UID giải thích giữ đích nhận, nguồn sinh luật, vùng tải. R4 T-077 xét bằng chứng mới cho việc đổi title. |
| 1 R10, N3 | Phản hồi số 32 **sai**, đính chính số 34 **đúng**. Đếm lại `git grep -l -E '/(opt\|srv\|etc)/rca-lab' 4b6c4b2 --` (bỏ dấu thoát cột Markdown) được 34 file. Ngoại lệ tên lịch sử và hai cờ dừng có căn cứ trong kế hoạch dọn và bộ điều phối. N3 **đúng** về tag còn giữ. |
| 2 PB1, PB2, S1, S2 | **Đúng** cho thiết kế sửa: kiểm file phủ với file nền; chỉ rõ bind Keycloak và đường về app (§7.2, §9 kế hoạch). `app.json` và thứ tự START/END trong `deploy.tsv` là bằng chứng chiều đi. Việc đã hoàn tác app thật theo kế hoạch cũ **chưa kiểm được** từ các hồ sơ ấy. Không cần phát thao tác trên app ở lượt này. |
| 2 PB3, PB4, S3, S4 | **Đúng** ở phụ thuộc đã nêu. Lệnh được lưu chọn bộ nhận nhẹ; Q3 có đích ghi. `sau-don/k6-so-log.out` ghi 102 khớp, 0 khác, 4 ngoại lệ. Venv đã được dựng trong hồ sơ bước 2; S3 là rủi ro lúc lập kế hoạch. Bộ điều phối hiện lấy OUT theo biến môi trường và dùng đích G1 theo quy tắc online. |
| 2 PB5, PB6 | **Đúng.** Cả hai bộ điều khiển kiểm đường `load,rca,inventory`. Q4 `kiem-tin-hieu.json#/luong_chinh/mot_ve/ket_qua=dat`. Q6 phát lại một ca dev, không thay phép thử giao nhận Grafana thật. |
| 3 R1, R2, R3, R4, R5 | **Đúng** về các lỗi gốc. Mã hiện xét archive/tag, kiểm vùng ghi/nguồn G1, giữ đường xác định compose Payment, tách log build theo lần và gọi orchestrator bằng đường tuyệt đối. T-077 đổi cấu hình bộ nhận cảnh báo, không thay ba đường Payment/build/khởi động bộ điều phối trong đánh giá lịch sử. |
| 3 R6, R7; 4 R3, R4 | R6 và lời giải thích nguyên nhân ban đầu **đúng một phần**. Trình tự có chứng cứ, chưa tách gateway và collector. Đính chính ở README Q4 thu hẹp đúng. Các phản hồi về trạng thái bàn giao **đúng ở thời điểm đó**; bản hiện tại lại chậm hơn commit T-077. |
| 4 R1, R2; 5 R1, R2 | **Đúng** cho đường nhận cũ, cây G1 chép thiếu và nhật ký sau gián đoạn. Diff cộng dồn và hai bộ thử phân biệt được tag đã dùng, ID thiếu/lệch, nguồn thiếu và ngắt trước công bố. Giới hạn về dùng lại ca phát sau ở R6 T-077. |
| 5 R3, R4, R5 | **Đúng.** Giờ hết cảnh báo ở thân webhook khác giờ bộ nhận ghi; p95 toàn lượt k6 khác histogram theo route trong cửa sổ của luật. `q4/README.md` đã nêu tải và hạ nguồn là giải thích khác với JVM. Việc hồ sơ RCA đã commit kiểm bằng lịch sử Git, độc lập với commit lab mới. |
| 6 R1, R2 | **Đúng** về bản cũ. Bản sửa đầu chỉ bảo vệ một phần đường nhận/chép. Hai bộ test xác nhận phần xử lý bổ sung đến R7. `da_co` vẫn là trạng thái khởi tạo, có giới hạn ở A2. |
| 6 R3, R4 | **Đúng.** Git có commit sửa thực, còn STATE lại ghi “chưa commit”. `sau-buoc-3/deploy.tsv` ghi gateway START 16:38:32Z và END health=yes 16:39:13Z; README Q4 đã đính chính. Không quy thời điểm sẵn sàng chính xác hơn hai mốc ấy. |

## Tuân thủ quy trình và mục tiêu nguồn

- Minh duyệt kế hoạch, bảng tên, giữ contact point và giao một lượt kiểm gộp. Claude là người làm, Codex là người phản biện. SPEC và LOG cho phép truy lại quyết định vận hành. Không thấy mục DECISIONS riêng cho quyết định T-077 ngày 29/11. Nếu ghi chính thức, đề xuất người làm trình đúng nội dung Minh đã duyệt, gồm quyết định về contact point và phạm vi dọn; reviewer không ghi thay.
- LOG T-077 có bàn giao. STATE T-077 còn “đang làm bước 1”, dòng T-070 còn chờ commit local/REVIEW-8 riêng. LOG T-070 phản ánh thời điểm trước khi gộp. Lệnh Minh giao lượt này xác định rõ vai trò, đầu ra và quyền ghi. Đề xuất đồng bộ hai dòng khi người làm đáp để người tiếp nhận không xin commit đã có hoặc mở một lượt thừa.
- DT18 và hướng dẫn của cô đặt yêu cầu tích hợp, hiển thị và đánh giá chẩn đoán. Tên luật dễ đọc và Oracle là quyết định vận hành của Minh. WHY-103 giải thích cấp route của histogram cùng thông tin mất khi gộp nhiều API. WHY-111 phân biệt tiêu chí phủ và lúc ghi lý do sau E5. T-077 không đổi tiêu chí, cạnh, đặc trưng hay bước xếp hạng. Trong diff, nhãn luật đi vào phân lớp cảnh báo, mốc thời gian và G1; ID container chỉ kiểm xuất tải. Không có dữ liệu sổ tiêm đi vào điểm bất thường hay tập ứng viên. Không có lựa chọn phương pháp mới cần WHY trước khi chấm. Chưa có bằng chứng mới về RQ5 hoặc lợi ích của đồ thị.
- Trước khi đề xuất sửa, đã dò manifest/plan liên quan của T-070/073/076/077 cho README T-077, runbook và REVIEW này. Không thấy dòng hash ghim ba tài liệu đó. Runbook là tài liệu D4 phải được Minh duyệt nội dung. Sửa lab sẽ đổi commit dùng chung và buộc chọn lại gốc DEMO/HOAN-TAC; đừng sửa bản lưu lịch sử, E5, method.lock hoặc manifest Q4 vì các đính chính của T-077.

## Điều đã kiểm và thấy đúng

- So bằng `yaml.safe_load(git show <rev>:observability/grafana/provisioning/alerting/rules.yaml)` ở c1da15f và beae4c1. 11 UID duy nhất, cùng thứ tự, 11 nhãn UID khớp, 11 title mới khác title cũ. Thay lại đúng 11 title và một URL trong bản mới rồi so toàn bộ tài liệu cho True. Cả 11 có `execErrState=Error`; `noDataState` có 9 OK và 2 Alerting. Quét tên vận hành cũ bằng `git grep`, ngoài name-map chỉ còn tên contact point lịch sử `t073-webhook-e5` ở tài liệu. Điều này khác với việc bảng lý do đã đủ (R7).
- `docker compose -f <file> config -q`, theo thứ tự bộ nhẹ không spool / bộ RCA thiếu spool / bộ RCA có spool, trả **0 / 1 / 0** trên laptop và trên Docker Compose obs v5.7.0. Đối với obs chỉ truyền cấu hình qua stdin, dùng giá trị minh họa, không tạo file/container. Hai file trỏ cùng mạng external; bộ nhẹ gắn đúng thư mục ghi cũ. Runtime Docker của laptop từ chối truy cập daemon trong phiên Codex. Kết quả khởi động, POST và StartedAt trên laptop là kết quả người làm ghi §2; tôi chỉ kiểm độc lập cấu hình, mã handler và trạng thái cũ đang chạy trên obs.
- Từ gốc lab, chạy `python.exe -B <scratchpad>/test_t070_r6.py` và `test_t070_r7.py` cho **14/14 và 15/15**. Dùng Python của runtime và PyYAML sẵn có trong `D:/RCA-ext/envs/py312/Lib/site-packages`; lần đầu R7 dừng ở import YAML, sau khi dùng đúng dependency đã chạy tới cuối. Các bộ thử dùng thư mục tạm tự dọn và giả lệnh máy. Không dùng kết quả này để suy thời gian ngừng receiver hay độ chính xác phát hiện.
- `Get-FileHash results/T-073/khai-truoc-e5.json` khớp SHA khóa ở LOG T-073 lượt 11. `#/N` và `#/tieu_chi/ket_qua_chuc_nang` vẫn là tiêu chí diễn tập. `git diff --check c1da15f beae4c1` sạch. `git ls-tree … observability/tls` chỉ có script và chứng chỉ công khai; `openssl x509 -noout -subject -in …/ca.crt` đọc được CA FlashTicket. Máy 84, dữ liệu khóa, tải và tiêm lỗi đều nằm ngoài lượt.

## Báo cáo lượt và đề xuất tiếp tục

1. Đã soát đầu ra bước laptop và bản sửa T-070, gồm đường đi, đường về, điều kiện dùng lại và bằng chứng cho đổi title.
2. File duy nhất người phản biện ghi là `tasks/T-077-don-lab-truoc-demo/REVIEW.md`.
3. Kiểm đạt và giới hạn tái kiểm nêu trên. Tiêu chí cùng commit trên ba máy, tên hiển thị thật, thời gian gián đoạn và Test qua Grafana sau chuyển chỉ đo được khi Minh duyệt triển khai. Không ghi chúng là lỗi đã xảy ra.
4. **Đề xuất Minh tiếp tục vòng đáp, giữ nguyên ba máy.** Ưu tiên sửa README triển khai/hoàn tác và gốc runbook. Minh chọn cách xử lý giới hạn bản Grafana ở R4, phạm vi xác nhận lịch sử ở R6 và đích README ở R8. Có thể chấp nhận riêng sửa R1/R3 T-070 REVIEW-7 và phần so ID của R2 ngay. Việc push chỉ lưu revision; không tự cấp quyền đổi máy. Claude chưa đáp bản này. Nếu chỉ push để chia sẻ commit đã rà, phần lab cần Minh chốt là căn cứ về title, bảng tên và phạm vi README. Quyết định triển khai, diễn tập và nghiệm thu vẫn thuộc Minh.

## Prompt bàn giao cho người làm

Minh có thể chuyển nguyên khối dưới đây cho Claude.

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-077, tasks/T-077-don-lab-truoc-demo/; kèm phần sửa T-070 REVIEW-7 được Minh giao soát cùng lượt.
- Công đoạn: người làm đáp phản biện về kết quả bước 1 trên laptop trước khi push và triển khai.
- Gói/cổng: P9/P10, vận hành phục vụ demo, ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude là người làm, Codex là người phản biện theo SPEC T-077.
- Tài liệu gốc: tasks/T-077-don-lab-truoc-demo/{SPEC.md,LOG.md}, results/T-077/README.md, results/T-076/exp-app/runbook-online.md, tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, tasks/T-070-dieu-phoi-giai-doan-2/{SPEC.md,LOG.md}, results/T-073/khai-truoc-e5.json; nguồn đề tài và MRP P9/P10.
- Phản biện và phản hồi trước: tasks/T-070-dieu-phoi-giai-doan-2/REVIEW.md rồi REVIEW-2.md đến REVIEW-7.md và các bảng đáp; tasks/T-077-don-lab-truoc-demo/REVIEW.md.
- Code và kết quả liên quan: lab D:/Project/flashticket-rca-lab, git diff c1da15f beae4c1, git show d04d58f, git show beae4c1; Grafana 13.3.0, pkg/services/ngalert/state/{cache.go,compat.go}; từ gốc lab chạy Python -B với test_t070_r6.py, test_t070_r7.py trong C:/Users/84583/AppData/Local/Temp/claude/5926e3c52aa473a7/3bf8996c-27dc-496d-a74a-950b54233485/scratchpad/codex/. Theo yêu cầu của Minh, không dùng subagent, không vào máy 84.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat nếu Minh chưa cấp rõ quyền ghi cho lượt đáp. Nếu Minh duyệt theo mục 9, chỉ điền bảng cuối tasks/T-077-don-lab-truoc-demo/REVIEW.md, nối LOG.md của T-077 và cập nhật dòng task trong docs/STATE.md trong đúng quyền Minh cấp.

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
| R1 | Đúng; CHẶN | README §3 bản 1 gỡ bộ cũ trước fetch/checkout; Grafana chỉ đổi đích sau restart; env sao lưu tên cố định. Sửa (`results/T-077/README.md` §3 bản 2): fetch + kiểm SHA khi bộ cũ còn chạy; lưu compose cũ bằng `git show c1da15f:…` vào `/srv/flashticket-rca/alerts/compose-truoc-t077.yaml`; env mới file riêng `receiver.env.t077`, env cũ không sửa tới bước 9; bật bộ mới song song (alias khác, cùng thư mục ghi); restart Grafana để chuyển đích; mới dừng bộ cũ (`--project-directory`). §4 hoàn tác theo ba điểm dừng (a) trước restart, (b) restart lỗi khi bộ cũ còn, (c) sau khi bộ cũ đã dừng. | |
| R2 | Đúng; CHẶN | POST trực tiếp không chứng minh Grafana gửi đúng đích. Sửa §3 bước 8: Test của integration `t072-webhook` bắt buộc, bấm **sau** khi dừng bộ cũ nên dòng mới chỉ có thể tới bộ mới; đối chiếu theo giờ và nội dung, không theo số dòng; log Grafana đọc từ mốc restart, chỉ chấp nhận dòng `provisioning.plugins` đã biết. §4 (b), (c) cũng kết thúc bằng Test về đích được khôi phục. | |
| R3 | Đúng; CHẶN | Lỗi của người làm: `fetch && checkout --detach` thiếu `git`; `status` dựa vào thư mục hiện hành; `pull --ff-only` có thể ra HEAD khác SHA; kiểm rảnh bỏ `chuoi_tai` và k6. Sửa: mọi lệnh `git -C $R`; `cat-file -e $S^{commit}`, `merge-base --is-ancestor c1da15f $S`, `checkout --detach $S`, `test $(rev-parse HEAD) = $S`, `status` rỗng, cả chiều lui; bước 0 dùng danh sách D6 trên obs, `docker ps --filter name=rca-tai-` và `pgrep chuoi_tai` trên máy tải; ghi máy nào đã đổi để chỉ lui máy đó. | |
| R4 | Đúng; CHẶN riêng căn cứ đổi `title` | obs chạy bản dựng có vá (`6f8ce3c…`, khác commit tag). Đã thử cùng digest image trên laptop (`results/T-077/thu-grafana/`): bản amd64 cùng commit `6f8ce3c693b4…`; nạp `rules.yaml` mới không lỗi provisioning; 12 cảnh báo `DatasourceError` (đủ 11 luật) đều mang `t072_uid`; `incidents.ma_luat` trả đúng UID gốc cả 12, `BoGom.lop` = `quan-sat`. → Giữ `title` mới. Cập nhật căn cứ ở README T-077 §1, `docs/name-map.md`, README luật. Giới hạn: không tái tạo `grafana.env` (bí mật). | |
| R5 | Đúng; CHẶN hai đường dùng của T-076 bước 10 | `94bb11e` không có hai file compose mới. Sửa runbook: D2 dẫn lượt soát T-077; D3 và hàng "Gốc lab" §3 ghim **commit cuối T-077**, nêu rõ không dùng `94bb11e`; đường giữ cấu hình demo: trước lần phát sau phải làm nốt C2–C4 rồi mới A1. | |
| R6 | Đúng; CHẶN xác nhận mở lại ca | A2 chỉ so ID; ca có ID mà thiếu file vẫn qua. Sửa runbook: lần chép đầu lưu bản sao nội dung hai chỉ mục; B12 ghi đường dẫn + sha256 mọi file G1 của ca mới vào `demo.md`; A2 khi dùng lại so cả các file đó, thiếu file → dừng. | |
| R7 | Đúng; KHÔNG CHẶN | `name-map` thiếu `T072-i1-1`, `T072-bieu-thuc-1`, `t073-b`, `t063`, `T068_GAY_LOI_DO_THI`, chú thích `test-environment/`; `khai-truoc-e5.json` có 0 chuỗi `t072-`, câu "tiêu chí E5 dẫn theo UID" sai. Sửa lab `docs/name-map.md` (thêm 7 dòng kèm nơi dùng và lý do; câu E5 → "hồ sơ cũ E3, E5 dẫn theo UID") và README luật (cùng câu). | |
| R8 | Đúng; KHÔNG CHẶN | LOG mục 29/11 ghi "hai README lab ngoài Phạm vi ghi": sai với `rca/online/README.md` (có trong SPEC); chỉ `observability/grafana/provisioning/alerting/README.md` ngoài danh sách, sửa trước rồi báo. Đính chính trong LOG; xin Minh xác nhận đưa file này vào Phạm vi ghi. | |

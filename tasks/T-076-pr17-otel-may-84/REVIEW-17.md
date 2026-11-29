# Phản biện T-076 — Runbook bản 7 và script kiểm bước 10

- **Vai trò** Codex phản biện, Claude làm. Ngày 29/11/2026. SPEC bản 6, P9/P10, ngoài G0–G4. Lượt được phép ghi REVIEW-17.
- **Bản đã kiểm** Đối chiếu trực tiếp blob runbook bản 6 `32862c9a4` và bản 7 `04e68d843`. Script `kiem_demo.py` có blob `6fe5dab10`, bộ kiểm thử `test_kiem_demo.py` có blob `f5d755e54`. Số dòng dưới đây dùng các bản này. Mã vận hành đọc từ repo lab tại `eca2064`.
- **Tự soát độc lập** Đọc AGENTS, STATE, SPEC, đề bài cuối LOG, runbook, script, bộ thử và bảy JSON trong `results/T-076/exp-app/kiem/thu-tren-may/`. Đối chiếu khai trước E5, nguyên nhân được lặp, dữ liệu E5/Q4, bản ghim bước 9, T-077, MRP, DT18, hướng dẫn của cô, WHY-109/111–113, DECISIONS và LESSONS. Đọc đường nhận, gom, xử lý và xuất ca ở mã lab, xác định các nhánh cần kiểm trước khi mở bảng đáp REVIEW-16.

## Kết luận chung

**Đề xuất chưa duyệt dùng nguyên bản 7 để phát bước 10.** Cả 21 kiểm thử đều đạt. Bản sửa đã xử lý đúng trường hợp TestAlert ghép ca, phân biệt lease vắng với lỗi đọc và ghi được danh tính container. Còn những đầu vào hợp lệ hoặc thiếu bằng chứng mà script vẫn trả mã 0, đặc biệt là Collector đã dừng và bộ điều phối không gắn với thư mục của lượt. Bảng §5 cũng còn một quy tắc lặp khác B13. Có thể giữ cặp commit lab và các kết quả đã lưu.

## Các điểm

### R1. Một lỗi sau t̂ + 600 s vẫn có hai cách chấm — CHẶN quyết định C6 và lặp cùng ô

B13 dòng 156–161 đã sửa đúng hai khoảng xét. `results/T-073/bang-o-e5.md` §5 mục 3 xét mất quan sát trong cửa sổ thu. Mục 4 xét dịch vụ T-073 dừng do hạ tầng trước khi có kết quả. Nhưng bảng xử lý lỗi §5 dòng 200 vẫn ghi chỉ lặp nếu có bằng chứng **trong cửa sổ**. Với lỗi đĩa làm dịch vụ dừng lúc stage bắt đầu, B13 cho kết luận “chưa chấm được”, còn người dùng bảng có thể ghi “lỗi xử lý” và loại quyền lặp. Đây là trường hợp có ý nghĩa thực tế. Trên `results/T-073/e5/su-co/bbc0a6d44f.json`, lấy `#/buoc/0/bat_dau_epoch − #/t_hat` được 753,55 s. Ca E5 này đã chạy thành công.

Dòng 169 còn xử lý tình huống khác: stage lỗi lần đầu, `stage-lai` thành công và **tuyến đã chạy hết**. Bản 7 đề xuất cho lặp nếu nguyên nhân lỗi đầu là hạ tầng. E5 §5 chỉ cho lặp khi hạ tầng làm phép thử không thực hiện được. Bản ghi về một lỗi tạm thời tự hồi phục không tự chứng minh điều kiện đó. Mặt khác, tiêu chí `khai-truoc-e5.json#/tieu_chi/ket_qua_chuc_nang/loi_xu_ly` quy định bước `ok=false` ngoài ngoại lệ đã nêu là trượt. `orchestrator.py:164–185` lưu được cả lỗi đầu và kết quả thử lại, rồi xử lý riêng lỗi P7 đã nhận diện.

**Sửa tối thiểu và đề xuất cho D4.** Cho dòng 200 dẫn đúng hai điều kiện ở B13. Với stage tự hồi phục, giữ cả hai bản ghi và kết quả mở ca. Đề xuất chấm theo tiêu chí lỗi bước đã khóa, chỉ áp quyền lặp khi chứng minh lượt không thực hiện được do hạ tầng. Nếu Minh muốn công nhận phục hồi là đạt hoặc cho lặp chỉ vì sự cố tạm thời, ghi rõ điểm khác E5 trước diễn tập. Cách thứ hai phản ánh khả năng phục hồi nhưng làm thay đổi ý nghĩa phép so với E5. Quyết định này còn mở, chưa có lượt T-076 để chấm.

### R2. Collector có thể dừng mà `so-chup` trả “không đổi” — CHẶN xác nhận quan sát liên tục ở B13

`chup` lưu `status` của từng container vào JSON. `so_chup` chỉ so `id`, `started_at` và `restart_count` (dòng 66–97). Một container dừng, còn nằm trong `docker ps -a` và chưa khởi động lại thì cả ba trường có thể giữ nguyên. Ngoài ra, hàm không đọc `ket_luan` hay danh sách lỗi của hai bản chụp.

**Kiểm độc lập.** Lấy bản chụp obs đã lưu làm đầu vào. Trên bản sao trong RAM, dời giờ chụp sau và đổi riêng `container["flash-ticket-obs-collector"].status` từ `running` sang `exited`. Kết quả thực là mã 0, `khong_doi` và `doi=[]`. Hai bản chụp cùng ghi lỗi inspect và không có dữ liệu container cũng cho mã 0. A1 đã yêu cầu dừng khi lệnh chụp lỗi. Trường hợp Collector chuyển sang `exited` vẫn lọt với hai lần chụp thành công. Lịch sử luật Grafana không xác nhận được giờ Collector dừng.

**Sửa tối thiểu.** Chỉ so các bản chụp thành công và chứa thành phần quan sát cần xét trên đúng máy. So cả trạng thái chạy. Với thành phần dừng, đổi trạng thái, mất hoặc đổi danh tính, dùng sự kiện/log có giờ để xác định gián đoạn ở trong hay ngoài cửa sổ như B13 đã quy định. Nếu không định vị được thì giữ nhánh thiếu bằng chứng. Chỉ việc đổi trạng thái chưa đủ để kết luận mất quan sát trong cửa sổ.

### R3. PID đúng dạng và thư mục không đọc được vẫn có thể cho phép đi tiếp — CHẶN B9.3 và dừng tiến trình ở C1

`dieu_phoi` (dòng 189–234) chỉ so dòng lệnh của PID với tên chương trình, `chay` và đích G1. G1 cố định qua các lượt, còn `RCA_ONLINE_OUT` trong lệnh A7 mới phân biệt lượt. Hàm coi thiếu `spool-da-doc.json` là từ điển rỗng. `glob` có thể cho danh sách rỗng khi thư mục spool hoặc sự cố không tồn tại. Cả hai điều kiện rỗng cùng thỏa phép kiểm. Tại A7, `tim-test` còn chứng minh có ca Test. Tại B9.3 chỉ gọi `dieu-phoi`.

**Kiểm độc lập.** Cho bộ đọc thấy dòng lệnh hợp lệ với G1 chung, nhưng OUT truyền vào không tồn tại, thiếu file offset, không liệt kê được ca hay spool. Hàm trả mã 0, `dung_lenh=true`, `su_co={}` và `ket_luan=dat`. Ở C1 dòng 178, nhánh đã chết vẫn dẫn tới câu dùng `pkill -f` theo G1 chung. Nếu PID đổi chủ hoặc tiến trình khác dùng cùng đích, câu này có thể tác động ngoài lượt. D6 kiểm trước khi phát làm giảm nguy cơ, nhưng không định danh tiến trình tại lúc dừng.

**Sửa tối thiểu.** Đối chiếu PID với dấu nhận diện ở A7 và với OUT của đúng lượt, chẳng hạn thời điểm bắt đầu cùng biến `RCA_ONLINE_OUT` của tiến trình, chỉ đọc giá trị cần thiết. Yêu cầu đọc được thư mục spool, thư mục sự cố và offset đã có sau Test A5/A7. Mất khả năng đọc trả mã 2. Ở C1, chỉ gửi tín hiệu tới PID vừa xác minh còn là của lượt. Khi nó đã chết hoặc PID đổi chủ, giữ ca dở và đi theo nhánh kiểm phần còn ghi, bỏ thao tác gửi tín hiệu. Không cần khởi động lại bộ điều phối.

### R4. Hai bộ nhận có thể báo “khớp” khi thiếu một cảnh báo hoặc không giải mã được thân tin — CHẶN dùng kết quả này để phân xử B13

`tin_trong` và `bo_nhan` (dòng 325–360) so tập bộ ba `(uid hoặc alertname, startsAt, status)`. Luật `t072-live` tại `observability/grafana/provisioning/alerting/rules.yaml:471` giữ nhãn `http_url`. Hai đầu dò có thể cháy cùng nhịp, cùng bộ ba, nhưng khác `fingerprint`, tức định danh của từng cảnh báo. `incidents.py:165–169` dùng fingerprint và thời điểm để nối bản tin. Mất một đầu dò có thể làm ca nhận vào khác đi dù tập bộ ba bằng nhau.

**Hai phản ví dụ trong RAM.** Bộ nhận nhẹ có cảnh báo A và B cùng luật/giờ/trạng thái, spool chỉ có B. `bo-nhan` trả mã 0, `khop` và đúng một mục `ca_hai`. Tiếp đó cho một bên có thân tin dạng chuỗi hỏng và bên kia có `than=null`. Hàm cũng trả mã 0, hai bên rỗng. Đây là dạng dữ liệu bộ nhận thực có thể lưu: `bo_nhan.py:24–26` lưu chuỗi, `webhook_receiver.py:92–98` lưu `than=null` và `than_tho` khi parse lỗi. Vì vậy “khớp rỗng” không đủ làm căn cứ rằng hai bộ nhận đều im lặng. Trường hợp hai bên thực sự không có tin vẫn hợp lệ.

**Sửa tối thiểu.** So từng cảnh báo theo định danh riêng, thời điểm chuẩn hóa và trạng thái, giữ UID theo cách bộ gom nhận diện luật. Ghi riêng dòng không đọc được hoặc không xác định được `startsAt`. Nếu nó có thể liên quan tới cửa sổ thì trả mã 2 và giữ giờ nhận làm đầu mối, không lặng lẽ bỏ dòng hoặc quy mọi lỗi cũ ngoài lượt cho lượt hiện tại. B13 vẫn cần lịch sử luật và ca của bộ gom để chấm.

### R5. `g1-c1b` có thể xác nhận đủ khi thiếu nguồn đối chiếu hoặc không đọc được trạng thái đồ thị — CHẶN xác nhận bảo toàn ở C1b

Dòng 297–321 đọc chỉ mục và tính hiệu ba tập đúng cho trường hợp đủ dữ liệu. Tuy nhiên, OUT thiếu `su-co/` được coi như không có ca G1. Khi không có thay đổi trong các chỉ mục/đĩa, hàm trả 0. Mốc A2 chỉ được lấy trường `tap`, không so `ban` và `g1` với đối số C1b. Đã kiểm trong RAM: OUT vắng với tập trước/sau giống nhau cho `dat`. Đưa mốc của bộ/bản khác nhưng cùng tập mã cũng cho `dat`. Hai trạng thái này khác lượt thực không sinh ca, khi vẫn phải đọc được hồ sơ sự cố A7.

Dòng 290–294 đổi lỗi đọc/giải mã `<ca>.status.json` thành `do_thi=None`. Nếu file có mặt để tính hash, danh sách `thieu` vẫn rỗng. Với các tập mới khớp, một ca có đúng bảy file kỳ vọng cho một service nhưng JSON trạng thái không đọc được vẫn cho C1b mã 0. `service_graph.py:382–387` ghi trạng thái khi xuất thành công. Trạng thái lỗi có cấu trúc cũng là chứng cứ cần giữ.

**Sửa tối thiểu.** Xác minh nguồn A2 đúng bộ và bản, đọc được thư mục sự cố của lượt và đọc được trường trạng thái đồ thị. Khi một nguồn không kiểm được, giữ file và hash có được, báo mã 2 với nguồn thiếu. Khi trạng thái đồ thị đọc được và ghi lỗi, báo đúng nội dung đó. Mã lệch tập hay thiếu file vẫn giữ kết quả riêng. Chỉ B12 mới xác nhận ca và đồ thị thực sự mở được trên giao diện.

### R6. `sach` phân loại sai file hạn pause không đọc được — CHẶN dùng mã 0 cho nền sạch trong trường hợp hạn không hợp lệ

Ở dòng 159–167, lỗi đọc hoặc lỗi chuyển deadline thành số được thay bằng `None` và đưa vào danh sách “còn hạn”. Kiểm bằng phép đọc ném `PermissionError` cho mã 1, `con_can_thiep`. Chứng cứ thực mới chỉ cho biết không đọc được. Ngược lại, nội dung `nan` được Python nhận là số nhưng cả so sánh lớn hơn lẫn nhỏ hơn hoặc bằng đều sai. Với các nguồn khác sạch, hàm trả mã 0, `sach`. Bản thử trên app ghi không có file hạn. Chưa thấy bằng chứng file thật bị hỏng.

**Sửa tối thiểu.** Kiểm deadline là số hữu hạn. Lỗi đọc, lỗi định dạng hoặc giá trị không hữu hạn phải cho mã 2 với tên file. Hạn hợp lệ còn hiệu lực và hạn quá mà file vẫn còn dùng các nhánh đã định. Khi xác nhận `ghi_duoc` tại B9.6, chạy `sach` bằng cùng người dùng sẽ chạy B10, vì `os.access` kiểm quyền người gọi. §4 có chỉ dẫn chung dùng `sudo` khi cần, còn riêng hai phép đọc lease đã tự gọi `sudo -n`. Mặt đúng của bản 7 là việc thiếu lease, lỗi liệt kê control, JSON lease hỏng và Payment đang pause đã có đường xử lý riêng.

## Đối chiếu các lượt trước

| Phản hồi REVIEW-16 | Đánh giá trên bản 7 | Phần đã phân xử |
|---|---|---|
| R1 | **Đúng một phần** | B13 đã tách thời hạn xét hai loại hạ tầng. §5 chưa theo hết và còn trường hợp stage tự hồi phục. Quy tắc stage được ghi là đề xuất chờ D4. Xem R1. |
| R2 | **Đúng về lease và xác nhận Payment sau gỡ, đúng một phần về toàn bộ trạng thái sạch** | `sudo -n ls -A` rồi đọc file, `docker inspect` và lệnh `sach` ở C5 xử lý hai lỗi cũ. `inject.py verify` được dùng trước phép đọc riêng. Còn phân loại deadline ở R6. |
| R3 | **Đúng về Test mở ca hoặc ghép ca** | `tim_test` tìm `canh_bao[].spool_seq` rồi đọc lớp/trạng thái. Hai test cho ca E5 mở mới và ca giả ghép đều đạt. Việc xác nhận tiến trình của A7/B9 xét riêng ở R3 của lượt này. |
| R4 | **Đúng một phần** | A1, A4, sau B14 đã có các mốc chụp. ID và thời gian khởi động mới được so dù RestartCount giữ nguyên. Còn trường trạng thái đã chụp nhưng không so và đầu vào không đủ ở R2. |
| R5 | **Đúng một phần** | Phát hiện được PID mất, STOP, offset trễ và ca dở. Đã bỏ yêu cầu chờ file tự đổi khi tiến trình chết. Gắn PID với lượt, đọc đủ OUT và dừng đúng PID còn R3. |
| N1 | **Đúng với giới hạn của bản chạy** | §6 lưu độ lệch NTP ở B10. LOG dòng 2226 ghi rõ `bo-nhan-buoc9.json` thuộc bản trước khi sửa xử lý spool vắng. Dữ liệu lưu gồm 10 bộ ba chỉ ở bộ nhận nhẹ, khớp 10 bộ ba trong `buoc-9/c5/lay-obs.out` khi lọc cùng `#/cua_so` theo `startsAt`. Chạy nhánh thiếu thư mục của code hiện tại trả 2. JSON cũ không kiểm được hai bộ nhận hoạt động đồng thời trên bản cuối. |

REVIEW-7/9/15 của T-076 và hai lượt T-077 là nguồn cho ID tải, ghép ca, bảo toàn G1 và checkout/hoàn tác. Không thấy bản 7 đổi các đích commit hoặc cách nhận tải đã sửa. Các lượt REVIEW-11–13 và bản ghim xác định bản FlashTicket của bước 9. Minh đã dừng phần PR/bước 9. Không dùng trạng thái đó để suy ra D2, D4 hoặc C6 đã đạt.

## Tuân thủ quy trình

SPEC giao Claude làm, Codex phản biện. STATE, yêu cầu và LOG khớp về bản 7 và lượt REVIEW-17. “Sửa và viết script” là quyền của lượt trước đối với nhóm file đã nêu. LOG dòng 2225 ghi người làm đã thấy tóm tắt REVIEW-16 trước khi đọc đủ. Vì vậy sự đồng ý của người làm được kiểm bằng từng nhánh code. Runbook ghi NHÁP, không có quyết định mới về stage, push hay phát bước 10 trong lượt này. Không thấy bằng chứng cụ thể về việc sửa ngoài phạm vi đã duyệt. Repo chứa thay đổi của nhiều lượt, không có commit riêng để gán toàn bộ diff đang mở cho lượt đáp.

Nếu Minh duyệt sửa tiếp, phạm vi đề xuất là `results/T-076/exp-app/runbook-online.md`, `kiem/kiem_demo.py` và `kiem/test_kiem_demo.py` dưới cùng thư mục `exp-app`. Sửa quy tắc và phép đọc tương ứng với R1–R6, thêm ca hồi quy cho các phản ví dụ. Dò manifest, plan và danh sách SHA liên quan ở T-076/T-077/E5/Q4 không thấy khóa hash của ba file này. Sửa sẽ đổi bản runbook/script trình D4. Các JSON thử trên máy gắn với bản đã tạo ra chúng, nhất là bản thu webhook trước sửa. Giữ các bản đã lưu. Chưa cần thay cặp commit hoặc phát lượt thử trên máy.

## Điều đã kiểm và thấy đúng

- `py -3 -B -m unittest results/T-076/exp-app/kiem/test_kiem_demo.py` chạy **21/21 đạt**. Python báo `ResourceWarning` về file chưa đóng ở hai chỗ, không có ca thử thất bại. Các phản ví dụ nêu trên gọi chính hàm của script với I/O trong RAM. Chúng xác nhận hành vi của bản làm việc, chưa phải sự cố triển khai.
- Đọc bảy JSON ở `kiem/thu-tren-may/`. `chup-obs.json#/container` có 6 tên, `chup-app.json#/container` có 14, gồm Collector app. Trong từng file `g1-a2-dev-*.json#/tap`, so đủ ba danh sách: p7 có 28 mã, V071 có 28, V082 có 53, ba danh sách trong từng bản trùng nhau. `sach-app.json#/nguon` ghi hai lease `pool.hold` đã hết hạn trước giờ chụp, Payment không pause. Không thấy manifest truyền nhận riêng cho bảy file này trong phạm vi giao. Các số trên là nội dung bản sao local, không xác thực lại máy chủ. Ba lệnh `dieu-phoi`, `tim-test` và `g1-c1b` trên lượt demo sống vẫn chờ bước 10.
- Tính SHA-256 từng tệp từ `results/T-073/e5/SHA256SUMS` được 52/52, `e5/ca-7577dd5b.SHA256SUMS` 58/58, `results/T-070/don/q4/SHA256SUMS` 12/12. Hai bản khai và triển khai E5 khớp mốc trong LOG T-073, `src/m1_ft/chay_ca.py` khớp bản chụp `b0f79a4d`. Hai tệp build manifest và TSV có bản sao local khớp `buoc-9/c5/sha256-tren-may.txt`.
- Kiểm ba diff và quan hệ cha D3 → DEMO → HOAN-TAC. Cả 4 blob dashboard sau hoàn tác khớp D3. `git diff --name-status eca2064 a7393bc` chỉ còn tệp gỡ contact point. Không thấy thay đổi ngưỡng cảnh báo hay thuật toán. Trên đường gọi `orchestrator.py:117–155`, stage dùng mã ca mờ và t̂ để lấy dữ liệu, V082 dùng cấu hình ghim và gói bổ sung, G1 nhận đầu ra và xuất hạng/cạnh. Đồ thị dịch vụ trên dashboard hiển thị quan hệ span. Sổ tiêm chỉ được người chấm mở sau lượt. Không thấy ô tiêm hoặc nhãn đáp án được đưa vào xếp hạng qua script kiểm. WHY-109 giải thích ghép ca. WHY-111, 112 và 113 ghi phạm vi phủ, lựa chọn hạ tầng demo và hook. Chưa có lựa chọn phương pháp mới cần ghi WHY ở lượt này.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. Đã đối chiếu bản 6 → 7, script, bộ thử, đầu ra lưu trên máy và từng phản hồi R1–R5/N1. Phần chuẩn bị P9/P10 đã có công cụ thực thi. Tiêu chí xong số 4 của SPEC vẫn cần mở đúng ca trong 25 phút và có `demo.md` của chính lượt đã duyệt.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-17.md`. Giữ các bản cũ và để trống bảng đáp.
3. Đã chạy bộ thử cục bộ, kiểm hash, diff Git và các phản ví dụ trong RAM. Không vào máy 84, exp-app, obs hoặc máy tải, không mở dữ liệu khóa hay chạy thực nghiệm mới.
4. **Đề xuất tiếp tục một lượt đáp tập trung vào các điểm chặn.** Minh quyết có duyệt ba file sửa nêu trên và cách chấm stage tự hồi phục hay không. Đề xuất giữ tiêu chí đã khóa và ghi riêng kết quả phục hồi để còn so được với E5. Phương án khác là chấp nhận quy tắc phục hồi riêng cho demo, công bố trước lượt. Các lỗi phần mềm phân xử được bằng kiểm thử cục bộ ngắn. Chưa cần dùng lại thời gian máy cho bước 9 hoặc E5. D2, D4/D10 và lịch thực tế vẫn thuộc Minh. Nền trước tiêm, tổng thời gian và đích hiển thị còn cần chứng cứ của lượt sống. Một ca đạt sẽ trả lời phần tích hợp trên bản demo. DT18 và hướng dẫn của cô còn yêu cầu đánh giá chất lượng chẩn đoán và tác dụng của quan hệ đồ thị bằng các gói MRP tương ứng.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/, SPEC.md bản 6. Đầu ra là runbook-online.md bản 7, kiem/kiem_demo.py, kiem/test_kiem_demo.py và kiem/thu-tren-may/ dưới results/T-076/exp-app/, cùng cặp commit lab DEMO/HOAN-TAC.
- Công đoạn: người làm đáp REVIEW-17 về phản hồi và bản sửa sau REVIEW-16.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude là người làm, Codex là người phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, results/T-076/exp-app/{runbook-online.md,kiem/,ban-ghim-demo.md,buoc-9/}, results/T-073/{khai-truoc-e5.json,bang-o-e5.md,e5/,dap-cx21/}, results/T-070/don/q4/, results/T-077/{README.md,trien-khai.md}, các mục liên quan trong docs/{MRP,WHY,DECISIONS,LESSONS}.md và hai tài liệu đề tài trong docs/reference/sources/.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW-7.md, tasks/T-077-don-lab-truoc-demo/{REVIEW.md,REVIEW-2.md}, tasks/T-076-pr17-otel-may-84/{REVIEW-9.md,REVIEW-11.md,REVIEW-12.md,REVIEW-13.md,REVIEW-15.md,REVIEW-16.md,REVIEW-17.md} và các bảng phản hồi đã có.
- Code và kết quả liên quan: repo lab D:/Project/flashticket-rca-lab ở eca2064, 1bd83dc, a7393bc. Xem rca/online/, rca/batch/, rca/lib/, observability/, load/controller/, faults/injectors/docker/. Repo RCA có src/m1_ft/chay_ca.py, các manifest E5/Q4, blob runbook bản 6 là 32862c9a4 và bản 7 là 04e68d843. Kiểm thử cục bộ bằng py -3 -B -m unittest results/T-076/exp-app/kiem/test_kiem_demo.py. Không vào máy 84, exp-app, obs hoặc máy tải.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat theo quyền hiện có cho lượt đáp. Minh chưa duyệt ghi bảng REVIEW-17, LOG, STATE hoặc sửa tiếp runbook, script và kiểm thử trong lượt đáp.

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
| R1 | **Đúng**; CHẶN | §5 dòng lặp ô chỉ dẫn "lỗi hạ tầng trong cửa sổ", trong khi B13 có hai loại: (i) mất quan sát trong cửa sổ khóa, (ii) dịch vụ T-073 dừng trước khi có kết quả (sau t̂ + 600 s). Stage tự hồi phục còn ghi "đề xuất chờ D4". Đã sửa ở bản 8: §5 dẫn cả hai loại (`bang-o-e5.md` §5 mục 3, 4). Minh quyết 29/11 ("Duyệt như đề xuất"): giữ tiêu chí E5 đã khóa, `stage` lỗi rồi `stage-lai` đạt là trượt bước, lượt đã thực hiện được nên không lặp, ghi riêng kết quả phục hồi; chỉ lặp khi hạ tầng làm lượt không thực hiện được. | |
| R2 | **Đúng**; CHẶN | `so_chup` cũ chỉ so `id`, `started_at`, `restart_count`; container `exited` giữ nguyên ba trường nên báo không đổi. Bản chụp lỗi hoặc thiếu thành phần cũng chưa bị từ chối. Đã sửa: so thêm `status`, cờ `khong_chay_luc_sau` cho tên bắt buộc; bản chụp `ket_luan` ≠ `dat`, rỗng, hoặc thiếu tên bắt buộc → mã 2. Test `test_collector_exited`, `test_ban_chup_loi_hoac_thieu_thanh_phan`. Runbook B13 truyền danh sách tên bắt buộc của obs và app. Đổi trạng thái tự nó chưa chứng minh mất quan sát trong cửa sổ; vẫn phải đối chiếu giờ ở B13. | |
| R3 | **Đúng**; CHẶN | `dieu_phoi` cũ chỉ xét dòng lệnh; G1 dùng chung qua các lượt nên tiến trình của lượt khác cùng dòng lệnh vẫn đạt, và PID tái dùng không bị phát hiện. `spool/`, `su-co/`, `spool-da-doc.json` vắng được coi như rỗng. Đã sửa: đọc `RCA_ONLINE_OUT` (chỉ biến này) trong `environ` và `starttime` (trường 22 của `stat`); `cua_luot` = đúng lệnh ∧ đúng OUT ∧ khớp `starttime` khi có; thiếu ba mục trên → mã 2. `tim_test` cũng trả 2 khi `su-co/` vắng hoặc JSON hỏng. Test `test_starttime`, `test_out_sai_va_khong_doc_duoc`, `test_g1_chung_khac_out`, `test_su_co_hong`. Cách tách `starttime` đã thử trên một tiến trình thật của obs: giá trị script in ra trùng trường 22 của `/proc/<PID>/stat` tách độc lập bằng lệnh shell (`khop_starttime` = true); đầu ra chỉ nằm trong LOG, không lưu file riêng. C1 bỏ `pkill -f`, chỉ `kill -TERM <PID>` khi `cua_luot` còn đúng ngay trước lúc gửi. | |
| R4 | **Đúng**; CHẶN | Khóa so cũ là (UID luật, `startsAt`, trạng thái); hai đầu dò cùng luật cùng giờ gộp làm một nên thiếu một bên vẫn "khớp". Bộ gom thật nối theo `fingerprint` (`incidents.py:165–169`). Dòng thân hỏng bị bỏ qua lặng lẽ. Đã sửa: khóa (`fingerprint`, `startsAt`, trạng thái), UID chỉ để đọc; dòng không giải mã được nhận từ đầu cửa sổ trở đi hoặc không có giờ → mã 2; nhận trước đầu cửa sổ chỉ ghi lại (không thể mang `startsAt` trong cửa sổ). Test trong lớp BoNhan cho hai fingerprint cùng luật và thân hỏng. `bo-nhan-buoc9.json` giữ nguyên là đầu ra bản cũ. | |
| R5 | **Đúng**; CHẶN | `g1_c1b` cũ nhận bản A2 bất kỳ, không kiểm bộ/bản khớp đối số; `su-co/` vắng thành tập rỗng; `status.json` đồ thị không đọc được bị coi như vắng. Đã sửa: A2 phải `ket_luan` = `dat` và ghi đúng G1, bản → không thì mã 2; `su-co/` bắt buộc; `status.json` có mà không đọc được → mã 2; đọc được mà ghi lỗi → báo nội dung, mã 1. Test `test_a2_khac_bo_ban_va_thieu_su_co`, `test_status_do_thi_hong_va_loi`. | |
| R6 | **Đúng**; CHẶN | File hạn không đọc được hoặc `nan`/`inf` bị xếp vào "còn can thiệp" (mã 1) hoặc so sai. Đã sửa: hạn phải là số thực hữu hạn; lỗi đọc/định dạng vào `han_khong_doc_duoc` → mã 2; in `nguoi_goi_uid` để thấy `ghi_duoc` là của ai. Test `test_han_khong_hop_le`. Chạy lại `sach` trên app bằng `ubuntu` (uid 1001): sạch (`thu-tren-may/sach-app-ban2.json`). B9.6 ghi rõ chạy bằng đúng người dùng của B10, không `sudo`. | |
| N1 | Tự tìm; KHÔNG CHẶN | Chạy `so-chup` trên laptop Windows lỗi `UnicodeEncodeError` (console cp1252) vì tên/khóa tiếng Việt. Không ảnh hưởng kết quả trên máy Linux nhưng chặn bước B13 chạy ở laptop. Đã sửa: `in_ket` ghi UTF-8 qua `sys.stdout.buffer`; chạy lại `so-chup` trên laptop đạt. | |

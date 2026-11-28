# Phản biện T-077 — kiểm bản sửa trước demo, lượt 2

- **Người phản biện** Codex. **Người làm** Claude. **Ngày** 29/11/2026. **Phạm vi ghi** bản REVIEW-2.md này. P9/P10, ngoài G0–G4.
- **Bản đã soát** Lab từ `c1da15f` đến `ba1e4cb`, gồm sửa T-070 ở `d04d58f`. So riêng `git show ba1e4cb` và đọc README T-077, thư mục `thu-grafana/` cùng bản làm việc của runbook T-076. Lab sạch, main đi trước origin/main bảy commit theo ref ở laptop.
- **Nguồn** AGENTS của hai repo, STATE, SPEC và LOG T-077/T-070, SPEC T-076 bước 10 và mục “Kê đồ sót” trong LOG, bản khai E5, DT18 §2, hướng dẫn của cô §1–3, MRP P9b/P10, WHY-08/103/111, các quyết định E5 và bài học về tự soát. Đã đối chiếu lịch sử REVIEW đến REVIEW-7 của T-070 và REVIEW đầu của T-077 ở phần việc chuyển sang lượt này.
- **Tự soát độc lập** Đọc hai chiều chuyển máy, hai Compose, mã ghi webhook, mã xuất tải và G1, các bước A2/B12/C của runbook trước khi đối chiếu kết luận và bảng đáp cũ. Hai chỗ ghi nhận trước là thứ tự dừng/Test và nguồn danh sách file B12. Khi tiếp tục sau gián đoạn, đối chiếu dòng LOG Minh báo thêm, HEAD lab và các file đang xét. Dòng mới ghi lượt ngắt chưa tạo bản phản biện.

## Kết luận chung

Có thể giữ 11 tiêu đề luật mới và bản sửa mã T-070. **Đề xuất tiếp tục phản biện hai tài liệu vận hành trước khi triển khai lên ba máy.** Trên obs cần chứng minh Grafana đã chuyển đúng đích khi bộ cũ còn chạy. Với T-076, cần chỉ rõ cách bắt đầu lại ở đúng commit, cách lấy hash tệp G1 và cách gắn lượt tải thực với container đã phát. Các điểm của T-076 chặn đường dùng tương ứng ở bước 10. Chúng không đòi sửa phương pháp hoặc chạy lại E5.

## Các điểm

### N1. Dừng bộ cũ trước khi xác nhận Grafana đã chuyển đích — CHẶN chuyển và hoàn tác trên obs

README T-077 §3 dòng 45–61 nói chỉ dừng bộ cũ sau khi đích mới đã nhận. Bước 6 kiểm health của Grafana và log, bước 7 dừng bộ cũ, bước 8 mới Test integration. §4(b,c) cũng gỡ bộ mới trước khi Test đích vừa khôi phục. Lý do Claude nêu là xác đáng: hai bộ ghi chung file, `bo_nhan.py:21–36` ghi giờ, path và thân, bỏ log HTTP và không ghi tên container. Sau khi chỉ còn một bộ, dòng Test đúng chứng minh đích đó nhận được. Nhưng phép kiểm đến muộn để bảo vệ lúc chuyển. Nếu URL đang nạp vẫn là alias cũ, cả hai bộ vẫn có thể healthy và Grafana khởi động thành công. Từ bước 7 đến khi phát hiện và khôi phục, Grafana gọi một tên không còn bộ nhận. Không có số đo nào cho phép giới hạn khoảng đó ở vài giây. Đây là lỗi thứ tự trong hướng dẫn. Chưa xảy ra triển khai hoặc mất tin được ghi nhận.

**Sửa tối thiểu đề xuất.** Trong cùng phiên Grafana đã cần ở bước 8, xem URL **đã lưu và nạp** của integration `t072-webhook`; đối chiếu hostname với alias chỉ gắn vào bộ mới trên mạng quan sát. Bấm Test đúng integration ở cấu hình đó, khớp dòng mới theo giờ và nội dung, rồi mới dừng bộ cũ. Khi lui, đổi vai hai bộ, áp cùng thứ tự trước khi gỡ bộ mới. Có thể giữ lần Test sau khi dừng để xác nhận trạng thái cuối. Nếu không xác định được URL/đích khi hai bộ còn sống, giữ bộ cũ và báo đúng bước đang chờ. Đổi thứ tự trong README là đủ, chỉ tốn thêm thời gian chồng lấn hai bộ nhẹ. Việc Grafana tạm ngừng khi restart là một khoảng riêng.

### N2. App và máy tải chưa kiểm mốc xuất phát trước checkout — CHẶN dùng nguyên §3–4 để đồng bộ và lui ba máy

README T-077 §3 bước 0 kiểm HEAD và cây sạch **chỉ ở obs**. Bước 10 mới fetch rồi checkout trên từng máy còn lại, sau đó mới so HEAD với S và xem trạng thái. §4 mặc định lui về `c1da15f`. Bảng đáp R3 mô tả kiểm trước/sau trên cả ba. Phép kê ngày 28/11 cung cấp mốc tham chiếu. Nó không kiểm trạng thái ngay trước thao tác sắp làm. Ví dụ nếu app sạch ở một commit khác, checkout S và kiểm sau vẫn đạt, nhưng “lui” về `c1da15f` sẽ không khôi phục trạng thái vừa rời. Git cũng có thể mang theo sửa đổi cục bộ ở file không xung đột. SSH/fetch lỗi trên máy cuối sau bước 9 còn có thể để ba máy ở hai bản. §4 liệt kê cách lui app/tải, còn nhánh lui obs sau khi chốt env chỉ ghi cho lỗi bước 7–9.

**Sửa tối thiểu đề xuất.** Dùng ngay bước 0 để đối chiếu đúng HEAD gốc và cây sạch trên cả ba máy. Kiểm lại ngay trước checkout nếu có khoảng chờ. Ghi lệnh `git -C "$R" status --porcelain` cụ thể ở chiều đi/lui. Khi kiểm k6, dùng lệnh in ID như `docker ps -q --filter name=rca-tai-` và kiểm mã thoát (bản không có `-q` còn dòng tiêu đề). Bước 10 hỏng thì giữ danh sách máy đã đổi: thử tiếp bước còn thiếu khi nguyên nhân đã rõ, hoặc theo quyết định lui cả đợt, dùng §4(c) cho obs với env đã sao lưu và lui đúng các máy đã đổi. Chi phí là vài lệnh đọc. Không cần restart app hay máy tải.

### N3. Nhánh giữ demo dừng ở HOAN-TAC, lần sau lại đòi D3 — CHẶN làm theo nguyên nhánh này để phát lần sau

Runbook T-076 dòng 13 (D3), §3.1, C3/C6 và đoạn sau C7. C2 checkout HOAN-TAC; C3 xác nhận cấu hình dev; C4 chỉ dừng bộ nhận chế độ (b). Đoạn dòng 154 bảo hoàn tất **C2–C4 rồi bắt đầu lại từ A1**. Đến đó obs vẫn ở HOAN-TAC, là commit con của DEMO; app/tải ở D3. C6 có cho về D3 sau khi đã kiểm C3, nên có đủ đường kỹ thuật để sửa câu hướng dẫn. Người tuân D3 sẽ phải dừng, dù giao diện đã hiện dev đúng. Người bỏ qua D3 sẽ bắt đầu ở revision ngoài điều kiện đã nêu.

**Sửa tối thiểu đề xuất.** Sau lần giữ cấu hình, làm C2–C4, rồi thực hiện phần về đúng SHA D3 của C6 trên obs, kiểm cây sạch và HEAD cả ba máy trước A1. Dùng cùng chỉ dẫn cho lần phát sau một lần hoàn tác bình thường còn ở HOAN-TAC. Giữ `deleteContactPoints` tới khi đã xác nhận C3. Chi phí thêm một checkout, không cần tạo cặp commit mới hay thêm restart chỉ để trở về SHA gốc.

### N4. B12 chỉ tới một đầu ra không chứa danh sách file và hash G1 — CHẶN kết luận A2 bảo toàn ca đã công bố ở lượt trước

Runbook dòng 99–103, 134. Bản sửa lưu nội dung hai chỉ mục lần đầu và yêu cầu so file bất biến ở lần dùng lại. Tuy nhiên B12 yêu cầu lấy “đường dẫn + sha256 mọi file G1 đã ghi cho ca mới … đọc từ đầu ra `g1_b.py`”. Tại lab `ba1e4cb`, `g1_b.py:183,198–201` in ID, tên bản, gốc xuất, **số** service/link, kết quả tạo đồ thị và `output_sha256` của **đầu ra phương pháp V082**. Không có manifest tệp G1. `sau_v082.py:105–134` ghi cả file ca, vue, phát lại, file thao tác và trạng thái từng service. Dashboard sự cố dòng 332 đọc `thao-tac-vue/${ca}/${dv}.json`. Ví dụ mất một file service ở lượt sau vẫn có thể giữ nguyên hai chỉ mục và hash V082. A2 không phát hiện nếu file đó chưa được kê ở B12. Runbook B9 cũng cho phép ca nền lên dashboard; C1 có thể chờ ca xử lý xong sau B12. Chỉ lập danh sách cho ca tiêm lúc đo màn hình sẽ bỏ các ca đó.

**Sửa tối thiểu đề xuất.** Giữ hai mốc giờ B12 như hiện tại. Dùng `ra`, `ban`, ID để định vị **file trên đĩa**. Sau khi C1 đã ngừng ghi, đối chiếu các ID đã công bố trong lượt với bộ trước A2 và hồ sơ sự cố. Tính SHA-256 trên các file bất biến của từng ID (ca, vue, phát lại, thao tác/trạng thái theo danh sách service của ca, đồ thị hoặc trạng thái xuất đồ thị thực tế). Ghi cùng mã lượt vào hồ sơ để A2 dùng lại, kể cả ca nền hoặc ca về muộn; giữ riêng hai chỉ mục nối thêm. Nếu đồ thị lỗi hoặc thiếu file, ghi đúng giới hạn mở lại ca. Chỉ cần đọc bộ hiển thị, không phải đổi bộ xuất G1, chạy lại RCA hay thêm thời gian vào phép đo B12. Sửa này có thể gộp vào hướng dẫn A2/B12/C1 trước khi Minh duyệt bước 10.

### N5. Đường tải trực tiếp của demo bỏ qua ID mà T-070 đã bảo vệ — CHẶN dùng B8/B9/B14 để xác nhận đúng lượt khi tiếp nhận sau lỗi

Runbook dòng 116–118, 140–141 (B8, B9.1, B14) gọi trực tiếp `tai_linux.py`. B8 lưu phản hồi `start` nhưng điều kiện đạt ghi cho `get`: `ok=true` và `Running=true`. B9 chỉ kiểm Running; B14 nhận theo tag. `tai_linux.py:242–285,303–318` cho thấy `start` có thể từ chối tag đã dùng, `get` tra container theo tên, còn `receive` chỉ đối chiếu ID kỳ vọng khi người gọi truyền nó. Phép R1.1 của test_t070_r6.py phân biệt được start bị từ chối + container cũ với start có ID đúng; TL.7 của test_t070_r7.py xác nhận người gọi trực tiếp không truyền ID vẫn được nhận. Bản sửa T-070 đã bảo vệ bộ chuỗi. B8 không đi qua bộ chuỗi. Quy định dùng mã lượt mới làm giảm nguy cơ trùng khi chạy đúng lần đầu; khi tiếp nhận sau mất phiên, một phản hồi get thành công vẫn không xác định ai đã phát container mang tên đó. Nhầm tải sẽ làm sai mốc nền hoặc gắn hồ sơ tải khác vào ca demo. Chưa có ca thật bị chấm sai theo đường này.

**Sửa tối thiểu đề xuất.** B8 chỉ tiếp tục khi có phản hồi start thành công của chính lượt và `result.containerId` đầy đủ. So ID với `get` lúc chốt B8, trước khi tiêm ở B9 và khi kết thúc. B14 dùng `receive --tag demo-<L> --container-id <ID đã lưu>`. Thiếu/lệch ID thì giữ bằng chứng và dừng trước tiêm, nhận hay dừng container theo một tag chưa xác minh. Dùng API đã có; không cần phát tải để kiểm câu lệnh. Điểm này thuộc điều kiện của T-076 bước 10, không chặn riêng việc cập nhật bộ nhận nhẹ.

## Đối chiếu các lượt trước

| Điểm T-077 | Đánh giá phản hồi và sửa | Căn cứ hiện tại |
|---|---|---|
| R1 | Đúng về lỗi gốc, sửa đúng một phần | Tải đúng commit và tạo env mới khi bộ cũ còn chạy. Hai alias tách biệt. Còn N1 ở đúng thời điểm gỡ bộ. |
| R2 | Đúng về giá trị phép Test, sửa đúng một phần | Lần Test giờ bắt buộc, so giờ/thân và có cả chiều lui. Sau khi dừng bộ cũ nó xác nhận được đích mới. Trước khi dừng vẫn thiếu bằng chứng ở N1. |
| R3 | Đúng về lỗi gốc, sửa đúng một phần | Các lệnh fetch và checkout đã gọi Git với `-C`, đã so S, đã thêm kiểm tiến trình/k6. N2 còn ở chiều xuất phát và khi bước 10 hỏng. |
| R4 | Đúng, đã xử lý cho nhánh lỗi nguồn đã thử | Đối chiếu UID với URL do Grafana sinh, tên luật và phân lớp cho toàn bộ thông báo lưu được. Giới hạn bản dựng và môi trường ở phần kiểm dưới. |
| R5 | Đúng về gốc lab và trạng thái trước demo, sửa đúng một phần | D2/D3/§3 đã ghim một gốc cuối do Minh duyệt. C2–C4 khôi phục giao diện dev nhưng chưa đưa HEAD về D3 cho A1 (N3). |
| R6 | Đúng về việc bảo toàn ca, sửa đúng một phần | A2 có nguồn cho nội dung hai chỉ mục và phép so hai chiều. B12 còn thiếu đường lập danh sách tệp thực ở N4. |
| R7 | Đúng, đã sửa | `git show ba1e4cb` bổ sung các mục tương thích trong name-map và sửa dẫn chứng E5 ở hai tài liệu. Bản khai E5 đã kiểm hash dùng lớp, thời gian và đích hiển thị. |
| R8 | Đúng, phạm vi lượt sửa đã được Minh xác nhận | SPEC có `rca/online/README.md`. README cạnh luật đã sửa ngoài danh sách ban đầu. LOG đính chính và ghi rõ Minh duyệt đúng đường dẫn khi chốt `ba1e4cb`. Không còn phải xin lại cho bản này. |

**T-070 REVIEW-7.** R1 đúng và đã sửa trong `chuoi_tai`: ID lệch ở nhánh kiểm lại dẫn đến dừng trước receive, ID đúng đi tới nhận kèm ID. N5 là đường gọi khác. R2 đúng và đã sửa về **tập ID**: A2 so hai chiều ở cả hai chỉ mục, xét mục thừa, thiếu, trùng và giữ nội dung mục gốc. Khả năng mở file của mỗi ca còn phụ thuộc N4. R3 đúng và đã sửa: kiểm `.khoi-tao-tam` đứng trước nhánh `da_co`; hai trạng thái đối chứng R3.1/R3.2 của test_t070_r7.py lần lượt dừng và cho dùng lại. Các đính chính của lượt 1–6 thuộc revision lịch sử, đã đối chiếu theo từng điểm ở REVIEW đầu T-077. Diff lab sau lượt đó chỉ chạm hai file tài liệu; hai bộ thử dưới đây kiểm lại phần mã sẽ đưa lên máy. Không có kết quả Q4/E5 mới trong lượt này.

## Tuân thủ quy trình

- LOG T-077 ghi rõ người làm đọc kết luận lượt đầu rồi mới tự kiểm, lệch §5.7. Vì vậy bảng đồng ý R1–R8 không phải lượt tự soát độc lập thứ hai. Lượt này đã kiểm trên nguồn gốc trước khi đối chiếu bảng đó. R8 là vi phạm lịch sử đã báo, duyệt bổ sung áp dụng cho phạm vi hiện tại.
- Dòng T-077 trong STATE còn “Chờ: commit sửa R7”, trong khi `git show ba1e4cb` và mục cuối phiên của người làm đã xác nhận commit local. Khi được ghi dòng task, người làm nên thay đúng trạng thái để người sau không xin commit lần nữa. LOG còn có dòng thông báo lượt phản biện bị ngắt do hết usage đúng như Minh báo. Reviewer chỉ ghi bản lượt mới.
- Quyết định về Oracle, giữ contact point và bảng tên xuất phát từ Minh qua SPEC/LOG. Chưa thấy mục quyết định T-077 ngày 29/11 trong DECISIONS. Đề xuất người làm trình đúng câu đã duyệt khi chốt hồ sơ, không yêu cầu quyết lại thiết kế hay mở phạm vi sửa trong lượt này.
- Đã dò tham chiếu trong các manifest/plan liên quan trước khi đề xuất sửa README và runbook. Không thấy hash ghim hai tài liệu trong các hồ sơ đã dò. Sửa tài liệu RCA làm đổi nội dung trình Minh ở D4. Các sửa N1–N5 có thể thực hiện trong hai tài liệu đó, giữ nguyên SHA lab, mã phương pháp và bản khai E5.

## Điều đã kiểm và thấy đúng

| Kiểm trên đầu vào thật hoặc phép thử được phép | Kết quả |
|---|---|
| `git diff --stat c1da15f ba1e4cb`, `git show d04d58f`, `git show ba1e4cb`, `git diff --check c1da15f ba1e4cb` | 13 đường dẫn trong diff cộng dồn. Commit cuối chỉ sửa name-map và README luật. Diff không báo lỗi khoảng trắng. Blob `rca/lib/g1_export.py` trùng ở hai đầu. |
| Đọc bằng PyYAML hai blob `observability/grafana/provisioning/alerting/rules.yaml`; đếm toàn bộ `groups[].rules[]`; thay lại title và URL cũ trong bộ nhớ rồi so toàn cấu trúc | 11/11 đổi title, 11/11 có UID khớp nhãn `t072_uid`. Sau thay lại, hai cấu trúc bằng nhau. 9 luật noDataState OK, 2 Alerting. Tên contact point và UID integration tương thích. |
| `docker compose -f … config -q` trên laptop, lần lượt bộ nhẹ chỉ có env chung, webhook thiếu spool, webhook đủ spool | Mã thoát 0/1/0. Trường hợp giữa từ chối đúng biến `RCA_SPOOL_DIR`. Không chạy lại container. |
| `test_t070_r6.py`, `test_t070_r7.py` từ gốc lab, Python 3 `-B`, phép thử bộ nhớ và thư mục tạm | 14/14, 15/15. Lần đầu ở runtime của phiên, R7 dừng ở import PyYAML; chạy lại với gói đã có trên laptop đạt 15/15. Không gọi máy để chạy hai bộ thử. |
| `results/T-077/thu-grafana/webhook.jsonl`: giải từng dòng → giải chuỗi `than` → `alerts[]` → gọi `incidents.ma_luat`, `BoGom.lop`, so với UID trong `generatorURL` và title trong YAML | 12 dòng, 12 DatasourceError, đủ tập 11 UID. 12/12 khớp UID trong URL, `labels.rulename` khớp title và lớp là `quan-sat`. Độ dài thân UTF-8 khớp `do_dai` ở 12/12 dòng. Log chọn có “finished to provision alerting”, 0 dòng lỗi `provisioning.alerting`. Datasource thử cố ý trỏ host không tồn tại. |
| Trên obs, SSH chỉ đọc: HEAD/status, image/health/alias bộ nhẹ, image/version Grafana và Compose | HEAD `c1da15f`, status rỗng, bộ cũ healthy và có alias `t072-bo-nhan`. Grafana dùng chỉ mục image `488984b7…`, báo 13.3.0 bản vá `6f8ce3c6…`; Compose v5.7.0. App/tải ở mốc cũ theo kiểm kê và thông tin Minh cung cấp. |
| SHA-256 bản khai E5 so với LOG khóa T-073; tính lại từng mục của bảy `results/T-070/don/*/SHA256SUMS` | Bản khai khớp, đọc tiêu chí tại `#/N` và `#/tieu_chi/ket_qua_chuc_nang`; 94/94 mục các manifest khớp. T-077 chưa có manifest riêng cho thư mục thử Grafana. |

Mã Grafana công khai ở tag v13.3.0 cho thấy nhãn luật tham gia tạo trạng thái và nhánh lỗi nguồn giữ các nhãn khi đổi tên cảnh báo. Bằng chứng cho **bản vá** là phép thử đã thực hiện theo LOG và webhook thực đã kiểm ở trên. Digest/commit của lần khởi động laptop do người làm ghi; ba file lưu gồm datasource, log chọn và webhook không chứa dòng nhận diện chính image laptop. Docker daemon trên laptop từ chối quyền đọc của phiên này. Vì vậy phần người phản biện trực tiếp tái kiểm là bản obs và hành vi trong webhook. Khác biệt env bí mật/kiến trúc còn là giới hạn khi suy sang obs. Chừng đó đủ để giữ title trong bản trình, không cần thêm một lần gây lỗi trên máy. [Mã tạo nhãn](https://github.com/grafana/grafana/blob/v13.3.0/pkg/services/ngalert/state/cache.go) · [Mã gửi cảnh báo lỗi](https://github.com/grafana/grafana/blob/v13.3.0/pkg/services/ngalert/state/compat.go)

**Đạt SPEC tới đâu.** Trên laptop đã có hai Compose, URL mới, tiêu đề dễ đọc và bảng định danh. `git grep` tại bản cuối cho thấy đường `alert-receiver/compose.yaml` cũ không còn ngoài bảng tra, và tên `t073-webhook` còn trong ghi chú lịch sử E5. Phần vận hành thật còn chờ kết quả bước 3–5 của SPEC: cùng SHA sạch trên ba máy, env hoạt động bỏ giá trị giữ chỗ, giao diện thấy tên mới, đường nhận và thời gian chuyển thực tế. Các bằng chứng đó chỉ có sau đợt được Minh duyệt, ước lượng trong kế hoạch khoảng 30 phút. Test sau chuyển xác nhận giao nhận tại thời điểm Test; nó không tự đo thời gian gián đoạn suốt lúc Grafana restart. Ghi mốc sẵn sàng của hai bộ và thời gian Grafana trước/sau chuyển để phân biệt hai đại lượng.

**Đạt mục tiêu nguồn tới đâu.** DT18 và cô yêu cầu hệ thống minh họa phát hiện và chẩn đoán. T-077 chuẩn bị đường gửi và cách trở về cấu hình cho P9/P10. ID luật là tín hiệu quan sát đi vào phân lớp/gom sự cố. Diff không thay đồ thị, đặc trưng hay cách xếp hạng, không đưa sổ tiêm vào lõi, không chọn lại ứng viên, ngưỡng hoặc tiêu chí sau khi xem kết quả. WHY-08, WHY-103 và WHY-111 phục vụ các lựa chọn nghiên cứu trước đó; lượt này chưa phát sinh lựa chọn phương pháp cần WHY mới. Khả năng mở ca demo trên bản mới vẫn chờ T-076 bước 10; lượt này không cho số mới về độ chính xác hay RQ5.

## Báo cáo lượt và đề xuất tiếp tục

1. Đã so R1–R8 và ba sửa T-070 REVIEW-7 trên đường gọi thực, kiểm thêm chiều hoàn tác, dùng lại và phát tải trực tiếp.
2. File duy nhất do Codex tạo là `tasks/T-077-don-lab-truoc-demo/REVIEW-2.md`. Không commit, push hoặc thay đổi máy.
3. Hai bộ thử đạt 14/14 và 15/15. Căn cứ giữ title đạt ở 12/12 cảnh báo đã lưu. Phần chưa đạt nằm trong thứ tự và lệnh vận hành nêu ở N1–N5.
4. **Đề xuất Minh cho Claude sửa hai tài liệu**: README T-077 cho N1–N2 trước triển khai; runbook T-076 cho N3–N5 trước khi duyệt bước 10. Giữ lab ở `ba1e4cb`. Có thể sửa hai phần trong cùng lượt và so diff tài liệu; không cần chạy lại hai bộ thử hay dựng lại Grafana cho các sửa câu lệnh này. Mặt trái là thêm một lần đối chiếu URL và vài lệnh đọc Git, ID, hash. Giữ nguyên văn hiện tại sẽ phải chấp nhận khả năng mất đường nhận hoặc không chứng minh được trạng thái/lượt khi quay lại. **Đề xuất tiếp tục phản biện tập trung vào các đường còn chặn**; Minh quyết duyệt sửa, push, triển khai và nghiệm thu riêng. Chưa cần thay đổi formal SPEC, ngưỡng hay kết quả khoa học cho các đề xuất này; các sai khác D4 của runbook T-076 vẫn thuộc quyết định của Minh.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-077, tasks/T-077-don-lab-truoc-demo/SPEC.md.
- Công đoạn: người làm đáp phản biện lượt 2 của T-077, gồm đánh giá các đề xuất trong bản lượt.
- Gói/cổng: P9/P10, vận hành trước demo, ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude làm, Codex phản biện.
- Tài liệu gốc: tasks/T-077-don-lab-truoc-demo/{SPEC.md,LOG.md}, results/T-077/README.md, results/T-076/exp-app/runbook-online.md, tasks/T-076-pr17-otel-may-84/LOG.md (mục kê đồ sót), tasks/T-070-dieu-phoi-giai-doan-2/{SPEC.md,LOG.md}, results/T-073/khai-truoc-e5.json, MRP P9/P10 và nguồn đề tài.
- Phản biện và phản hồi trước: tasks/T-070-dieu-phoi-giai-doan-2/REVIEW.md đến REVIEW-7.md, rồi tasks/T-077-don-lab-truoc-demo/REVIEW.md (có bảng đáp), REVIEW-2.md.
- Code và kết quả liên quan: D:/Project/flashticket-rca-lab tại ba1e4cb, git diff c1da15f ba1e4cb, git show d04d58f và git show ba1e4cb, results/T-077/thu-grafana/, test_t070_r6.py và test_t070_r7.py tại đường dẫn scratchpad trong LOG T-077, chạy từ gốc lab bằng Python 3 -B. Không dùng subagent, không vào máy 84.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat cho tới khi Minh duyệt riêng phạm vi ghi cho lượt đáp mới.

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
| N1 | Đúng; CHẶN | README §3 bản 2 dừng bộ cũ (bước 7) trước Test (bước 8): nếu Grafana nạp URL cũ thì từ bước 7 không còn bộ nhận. Sửa (§3 bản 3): bước 7 mới, khi hai bộ còn chạy Minh xem URL integration là `http://bo-nhan-nhe:9172/t072`, kiểm alias `bo-nhan-nhe` chỉ gắn container mới (`docker inspect`), bấm Test và thấy dòng mới theo giờ + nội dung; rồi mới dừng bộ cũ (bước 8) và Test lại (bước 9). §4 (b), (c) cùng thứ tự: dựng lại đích cũ, Test, rồi mới gỡ bộ mới. | |
| N2 | Đúng; CHẶN | Bước 0 bản 2 chỉ kiểm HEAD/cây sạch ở obs. Sửa: bước 0 kiểm `HEAD = $G` và `status --porcelain` rỗng trên cả ba máy, ghi HEAD từng máy làm đích lui; kiểm lại ngay trước checkout (bước 4, 11); k6 bằng `test -z "$(docker ps -q --filter name=rca-tai-)"`; bước 11 lỗi một máy → dừng ở máy đó, làm lại khi nguyên nhân rõ, hoặc lui cả đợt (§4 (c) cho obs, lui đúng máy đã đổi về HEAD bước 0). | |
| N3 | Đúng; CHẶN nhánh giữ demo của T-076 bước 10 | Sau C2–C4 obs ở HOAN-TAC, D3 đòi SHA gốc. **Chưa sửa** (Minh duyệt tách 29/11): sửa runbook khi chốt trước bước 10, cùng SHA thật và cặp DEMO/HOAN-TAC: sau C2–C4 checkout lại SHA D3 trên obs, kiểm HEAD và cây sạch cả ba máy rồi mới A1. | |
| N4 | Đúng; CHẶN kết luận A2 về ca đã công bố | Kiểm lab `ba1e4cb`: `g1_b.py:198–201` chỉ in ID, số service/link, `output_sha256` V082; file ca do `sau_v082.py` ghi ở `du-lieu/<bản>/<ca>.json`, `vue/`, `thao-tac-vue/<ca>/`, `phat-lai/`, `trang-thai/<ca>/` (dòng 105–134). **Chưa sửa** (tách): khi chốt runbook, sau C1 với mỗi ID đã công bố trong lượt (cả ca nền, ca về muộn) tìm mọi file trên đĩa có ID trong đường dẫn, tính sha256, ghi vào hồ sơ lượt cho A2. | |
| N5 | Đúng; CHẶN B8/B9/B14 khi tiếp nhận sau lỗi | B8 gọi `tai_linux.py` trực tiếp, không qua bộ chuỗi đã có kiểm ID. **Chưa sửa** (tách): khi chốt runbook, B8 lưu `result.containerId` của `start`, so với `get` ở B8, trước tiêm (B9) và khi kết thúc; B14 `receive --tag demo-<L> --container-id <ID>`; thiếu/lệch ID → giữ bằng chứng, dừng. | |

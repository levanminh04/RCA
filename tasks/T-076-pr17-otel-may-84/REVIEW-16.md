# Phản biện T-076 — Runbook RCA trực tuyến bản 6

- **Người phản biện** Codex. **Người làm** Claude. Ngày 29/11/2026.
- **Công đoạn** Kiểm phản hồi và bản sửa sau REVIEW-15. SPEC bản 6, P9/P10, ngoài G0–G4. Minh cho ghi riêng REVIEW-16.
- **Bản đã đọc** So trực tiếp blob bản 5 `728d2325a` với file làm việc bản 6 `32862c9a4`. Các dòng dưới đây thuộc `results/T-076/exp-app/runbook-online.md` bản 6. Mã lab được đọc ở D3 `eca2064`, cùng hai commit DEMO `1bd83dc` và HOAN-TAC `a7393bc`.
- **Tự soát độc lập** Đọc AGENTS, STATE, SPEC, phần giao việc cuối LOG, bản ghim và đầu ra bước 9, runbook, khai trước E5, quy tắc lặp, các file sự cố E5, Q4 và hồ sơ T-077. Đối chiếu MRP, DT18, hướng dẫn của cô, DECISIONS, WHY-109/111–113 và LESSONS. Đọc đường thực thi trước khi mở bảng đáp REVIEW-15. Các ví dụ giả định dưới đây dùng để phân biệt hai kết quả có thể xảy ra. T-076 chưa phát bước 10.

## Kết luận chung

**Đề xuất tiếp tục phản biện và chưa duyệt phát bước 10 bằng bản 6.** Sửa C1b đã giải quyết lỗi đếm ca cũ. Đường nhận lại kết quả tải theo đúng ID và các lệnh Git trên obs cũng đã sửa đúng. Điểm ảnh hưởng nhất tới C6 là runbook có thể ghi lỗi hạ tầng của bộ điều phối thành kết quả trượt dù chính E5 cho phép lặp. Một số lệnh kiểm còn dừng oan hoặc có thể báo sạch khi thiếu bằng chứng. Có thể giữ cặp commit lab.

## Các điểm

### R1. B13 áp cửa sổ mất quan sát cho cả lỗi xử lý xảy ra sau cửa sổ — CHẶN chấm C6 và quyết định lặp

`results/T-073/bang-o-e5.md` §5 dòng 118–119 đặt hai điều kiện khác nhau. Cửa sổ kết thúc ở t̂ + 600 s áp cho mất Prometheus, Collector hoặc Grafana. Dịch vụ T-073 dừng do lỗi sudo, đĩa hay mạng tới exp-app được xét **đến khi có kết quả**. B13 dòng 156, 161 và bảng §5 dòng 198 của bản 6 lại giới hạn quyền lặp vào lỗi hạ tầng “trong cửa sổ”.

Đây là trường hợp có thể gặp ngay trên đường chạy bình thường. `orchestrator.py:223–225,245` đợi đến t̂ + 600 + 150 s mới cho xử lý ca. Trên file E5 đã kiểm hash, `results/T-073/e5/su-co/bbc0a6d44f.json`, lấy `#/buoc/0/bat_dau_epoch − #/t_hat` được **753,55 s**. Nếu ở thời điểm đó đĩa đầy làm dịch vụ dừng trước kết quả, lỗi xảy ra sau biên thu nhưng vẫn thuộc mục 4 của E5. Dòng 169 và 198 có thể dẫn người vận hành tới “lỗi xử lý, không lặp”. Nhãn `loai_loi` trong `orchestrator.py:231–237` chỉ phân loại sơ bộ.

**Sửa tối thiểu.** Giữ cửa sổ đã khóa cho mất quan sát. Với lỗi làm dịch vụ dừng trước kết quả, xét bằng chứng đúng nguyên nhân và thời điểm của bước theo mục 4. Giữ nguyên quy tắc cho bỏ sót, quá N, lỗi phương pháp và lỗi chuyển tệp muộn ở B14. Chỉ lặp đúng ô khi thỏa điều kiện E5 và giữ lần đầu. Có thể xử lý bằng chỉ dẫn chấm trên dữ liệu của chính lượt.

**Một nhánh trong cùng bảng.** Dòng 169 đòi bước lỗi *làm tuyến dừng*. Dòng 198 lại gọi một bước lỗi khác P7 là “lỗi xử lý”. `orchestrator.py:164–175` có thể lưu `stage.ok=false`, chờ 60 s rồi `stage-lai.ok=true` và đi hết tuyến. Khai trước `khai-truoc-e5.json#/tieu_chi/ket_qua_chuc_nang/loi_xu_ly` nói bước `ok=false` ngoài lỗi đã nhận diện là trượt, nêu rõ ngoại lệ P7. Thử lại trong code chưa xác lập thêm ngoại lệ chấm. Đề xuất giữ hai bản ghi stage, xét nguyên nhân theo quy tắc hạ tầng trước, rồi áp tiêu chí lỗi đã khóa. Nếu Minh muốn tính một lỗi stage ngoài ngoại lệ đã khai là đạt chỉ vì lần sau thành công, cần quyết rõ trước diễn tập và ghi sự khác biệt với E5.

### R2. Cùng mã thoát có thể được hiểu là “không có lease” hoặc “không đọc được” — CHẶN B9.6 và xác nhận sạch sau gỡ

Phần lớn sửa ở dòng 136–142 là đúng. Kiểm riêng Payment, luồng đốt CPU và proxy đã bỏ được hiện tượng lấy stdout rỗng làm dấu hiệu sạch. Riêng dòng 139 dùng `sudo -n test -e <file>` và cho phép file vắng. Dòng 142 lại coi bất kỳ phép nào trả khác 0 là chưa xác minh được. Kiểm cục bộ bằng `test -e` trên một đường dẫn không tồn tại cho mã **1**. Một lệnh sudo thất bại cũng có thể trả khác 0 trước khi thực hiện phép đọc. Coi mọi mã khác 0 là lỗi sẽ chặn nền hợp lệ. Coi mã 1 là vắng có thể bỏ qua lỗi quyền.

**Sửa tối thiểu.** Để phép đọc với đúng quyền trả kết quả tường minh cho ba trạng thái *thư mục control đúng, file vắng*, *file hiện diện và đọc được*, *đường cha hoặc phép đọc lỗi*. Có thể liệt kê thư mục cha bằng cùng quyền và kiểm mã thoát trước khi xét tên file, rồi đọc/giải mã JSON nếu tên có mặt. Chỉ hai trạng thái đầu mới cho đánh giá lease. Dùng cùng nguyên tắc với việc liệt kê PID và deadline trong `inject-state`. Việc thư mục ghi được không chứng minh đã liệt kê thành công.

C5 dòng 185 vẫn dùng riêng `inject.py verify` để báo sạch. `inject.py:313–322` gọi `docker unpause` qua `check=False` khi hạn đã qua, xóa file hạn rồi gọi `trang_thai_sach`. Hàm sau lại bỏ qua lỗi đọc ở dòng 288–298. Nếu lệnh gỡ và lệnh inspect đều lỗi, có thể mất file hạn và vẫn in `sach=true`. **Đề xuất** giữ `verify` để thực hiện phần gỡ đã được duyệt. Xác nhận kết quả bằng phép đọc thật của B9.6, ít nhất `Paused=false` trên đúng Payment để kết luận đã gỡ pause. Nếu thiếu bằng chứng thì ghi đúng giới hạn hoàn tác. Chưa có bằng chứng sự cố này đã xảy ra ở T-076.

### R3. A7 buộc TestAlert tạo một sự cố mới dù bộ gom có thể nhập nó vào ca đã có — CHẶN nghiệm thu A7

Dòng 125 yêu cầu `nhat-ky.jsonl` có “sự cố mới” đúng `spool_seq` của Test A5 và `canh_bao_dau.ma_luat=TestAlert`. A5 cho phép có tin thật xen với Test. Theo `incidents.py:189–211`, cảnh báo mới cùng lớp có thể được thêm vào `canh_bao[]` của ca hiện có. Khi đó hàm trả danh sách mã mới rỗng. `orchestrator.py:219–222` chỉ ghi “sự cố mới” khi danh sách này có phần tử. Offset vẫn tiến đúng.

**Phản ví dụ đã kiểm.** Chạy nguyên `BoGom.nhan` ở D3 trong bộ nhớ, thay thao tác lưu file bằng lưu trạng thái trong RAM. Với Test ở số thứ tự 2 là tin đầu, có một mã mới và cảnh báo đầu là Test. Khi thêm một `DatasourceNoData` ở số 1 trước Test 10 s, kết quả của tin số 2 là `[]`. Sự cố duy nhất có lớp `quan-sat`, trạng thái `khong_chay_rca` và hai mục `(1, DatasourceNoData), (2, TestAlert)`. Cả hai trường hợp đều đã nhận và xử lý đúng Test. Ca E5 `bfa21268f6` chứng minh trường hợp đầu.

**Sửa tối thiểu.** Từ dòng Test A5, tìm đúng cảnh báo trong `su-co/*.json#/canh_bao` theo số thứ tự và định danh cảnh báo của spool. Xác nhận lớp, trạng thái và offset như hiện tại. Chấp nhận cả tạo ca lẫn ghép ca. Dùng nhật ký tạo ca làm bằng chứng thêm khi nó có mặt. B11 đã đọc tiến độ từ đúng file.

### R4. A1 chưa lưu các giá trị mà B13 dùng để loại trừ gián đoạn — CHẶN kết luận lượt hợp lệ nếu thiếu lịch sử

B13 dòng 158 yêu cầu so số lần khởi động lại với A1, nhưng A1 dòng 108 chỉ ghi thời gian Up của container trên obs. A1 không yêu cầu ghi ID, `StartedAt` và `RestartCount` của từng thành phần cần xét, gồm Collector agent trên app. A4 sau đó còn chủ động restart Grafana. Hồ sơ `results/T-077/trien-khai.md` dòng 33 ghi một lần restart Grafana thành công với `restarts=0`. Vì vậy, ngay cả khi số đếm bằng nhau, nó chưa đủ để bỏ qua một `StartedAt` mới hoặc một container mới mang lại tên cũ.

**Sửa tối thiểu.** Tận dụng A1 và lần kiểm sau A4 để lưu ID, thời điểm khởi động và số đếm của đúng các container ở obs/app. Nếu identity, mốc khởi động hoặc trạng thái thay đổi, định vị bằng sự kiện hoặc log có giờ và so với *cửa sổ mất quan sát*. Nếu đã có lịch sử đầy đủ thì dùng thẳng lịch sử đó. Thiếu lịch sử và số đầu/cuối không phân xử được thì dùng nhánh “chưa chấm được” của bản 6. Không cần restart để kiểm. Phần so hai bộ nhận theo luật và `startsAt` đã sửa đúng.

### R5. Trạng thái cuối trên đĩa có thể còn nguyên sau khi bộ điều phối đã chết — CHẶN dùng B9.3 và C1 trên nhánh mất tiến trình

B9.3 (133) cho đi tiếp khi offset bằng cuối spool và không có ca `dang_chay`. Sau A7, nếu tiến trình chết trong lúc chưa có tin mới, hai điều kiện vẫn đúng đến lúc tiêm. Ở chiều ngược lại, C1 (177) đòi chờ hết `dang_chay` rồi mới dừng tiến trình. `orchestrator.py:101–115,159–167,208–214` lưu `dang_chay` khi bắt đầu bước, chỉ đổi thành `xong/loi` khi còn tiến trình để ghi. Nếu tiến trình chết giữa bước, trạng thái này có thể nằm trên đĩa vô thời hạn. B14/§5 đã bảo tiếp tục hoàn tác, nhưng C1 trong trường hợp đó có thể chờ mãi. E5 `e5/hoan-tac/s5-1-stop.txt` dòng 15 ghi lần cũ kết thúc khi đã hết ca đang chạy.

**Sửa tối thiểu.** Ghi PID và dấu nhận diện đúng tiến trình của lượt ở A7. Trong lần đọc B9.3, kiểm tiến trình còn sống và chưa có STOP chặn xử lý. Ở C1, nếu tiến trình còn làm ca thì chờ như hiện tại. Nếu đã chết thì giữ nguyên file ca dở, kiểm còn tiến trình con nào đang ghi và chỉ chuyển sang kiểm kê/hoàn tác phần đã xác minh an toàn. Không sửa tay trạng thái, không tự phát lại. Chi phí là đọc trạng thái tiến trình khi kiểm hiện hữu, không thêm ca.

## Đối chiếu các lượt trước

Bảng đánh giá phản hồi “đã sửa” của Claude trên bản 6. Lỗi ghi ở cột cuối là số mục của **REVIEW-16**.

| Điểm REVIEW-15 | Đánh giá | Bằng chứng và phạm vi |
|---|---|---|
| R1 | **Đúng một phần** | B9.6 bỏ import tạo thư mục, giữ mã thoát và giá trị từng nguồn. Còn phép đọc lease mơ hồ. C5 vẫn dùng lại hàm có thể báo sạch khi đọc lỗi. Xem R2. |
| R2 | **Đúng** | A2 dòng 116 lưu riêng hai chỉ mục và tập file. C1b dòng 179 so phần mới từ cùng mốc, báo riêng mã cũ biến mất. Kiểm bằng tập trong RAM cho ba trường hợp: xuất đủ và không sinh ca đều khớp, chỉ có file mới mà thiếu chỉ mục thì lệch. Đúng với thứ tự ghi ở `sau_v082.py:105–108` và `g1_b.py:191–198`. |
| R3 | **Đúng một phần** | B13/§5 thống nhất bỏ sót hợp lệ không lặp và P7 đã nhận diện được xét tiếp theo V082/G1. Giữ lượt đầu, cùng ô, giới hạn ba chu kỳ và điều kiện trình sau hai lần không tiêm được đã khớp E5. Còn phạm vi thời gian và trường hợp stage thử lại ở R1. |
| R4 | **Đúng một phần** | Đã dùng sự kiện có giờ, thừa nhận thiếu lịch sử và phân biệt giờ nhận với `startsAt`. Mốc so sánh ở A1 và điều kiện chuyển sang đọc lịch sử còn R4. |
| R5 | **Đúng** | Các lệnh trên máy ở D3, A0, A4, C2, C6 dùng đúng gốc lab. A4/C2 kiểm mã thoát của diff, ghép gốc vào đường dẫn khi đọc quyền. Quan hệ cha và ba diff trên repo local khớp phương án. |
| R6 | **Đúng một phần** | B11 đọc `buoc`, B13 dùng `t_hat` của sự cố, B10 yêu cầu đo NTP trước `mark`. A7 đã tìm đúng file nhưng chỉ nhận Test mở ca mới, xem R3. Mục ghi kết quả dòng 208 còn nói “nếu sát biên”, nên trỏ thẳng tới B10 để lưu phép đo đã lấy. |
| R7 | **Đúng về nhánh nhận tải** | B14/§5 giữ nguyên dữ liệu khi ID lệch, cho nhận lại đúng ID khi chỉ hỏng chuyển tệp và yêu cầu hoàn tác các phần đã bật. `tai_linux.py:303–355` từ chối ID lệch trước khi xuất, giữ bản xuất rồi kiểm hash sau chuyển. Trường hợp C1 không thể kết thúc khi mất tiến trình là R5, riêng với tính đúng của lệnh nhận lại. |
| N1 | **Đúng về dự toán và diff** | D10, §2, §3 thống nhất khoảng 80 phút cộng phần chờ. `(900 + {2190,2700,3000} + 120 + 600)/60` cho 63,5 / 72 / 77 phút. 120 s nhận file còn là giả định. So phần YAML có hiệu lực giữa E5 và DEMO chỉ khác UID và URL. Khi dẫn lịch sử nên ghi 80 phút là ước lượng hiện tại, REVIEW-7 dòng 50 từng đề xuất 75 phút. KHÔNG CHẶN C6. |

Các điểm cũ về ID tải, giữ G1, bộ nhận mới và đường quay về D3 được kiểm trên bản hiện tại. REVIEW-7/9 của T-076 và REVIEW/REVIEW-2 của T-077 cung cấp lịch sử các thay đổi này. REVIEW-11–13 thuộc PR và bước 9. Quyết định dừng phần đó của Minh vẫn có hiệu lực.

## Tuân thủ quy trình

Lượt này là REVIEW. LOG dòng 2142 ghi người làm đã nhận tóm tắt REVIEW-15 trước khi tự soát và thừa nhận giới hạn độc lập. Vì vậy sự đồng ý của hai bên chưa xác minh cách xử lý các nhánh lỗi. LOG dòng 2143, STATE và yêu cầu Minh giao khớp về bản, vai trò và bốn nơi được duyệt sửa. Đối chiếu phần REVIEW-15 trước bảng được điền với SHA-256 của bản Codex đã bàn giao thấy khớp từng byte, gồm cả prompt và đầu bảng. Sai khác runbook kiểm trực tiếp từ blob bản 5. Repo có thay đổi từ nhiều lượt, không có commit riêng để quy tất cả thay đổi LOG/STATE cho lần đáp này. Chưa thấy bằng chứng cụ thể về ghi vượt quyền.

Các sửa đề xuất trên tập trung trong `results/T-076/exp-app/runbook-online.md`. Dò manifest, plan và danh sách hash liên quan ở T-076/T-077/E5/Q4 không thấy khóa hash runbook hoặc REVIEW-16. Nếu Minh duyệt sửa, blob của bản trình D4 sẽ thay đổi. Cặp commit lab, tiêu chí E5 và các kết quả cũ dùng được nguyên trạng.

## Điều đã kiểm và thấy đúng

- **Toàn vẹn.** Tính SHA-256 từng tệp trong `results/T-073/e5/SHA256SUMS` (52/52), `e5/ca-7577dd5b.SHA256SUMS` (58/58), `results/T-070/don/q4/SHA256SUMS` (12/12). Bản khai và bản triển khai E5 khớp hash khóa ở LOG T-073 dòng 154, 209. `src/m1_ft/chay_ca.py` khớp bản chụp ổn định tại `results/T-073/kiem/ban-chup-b0f79a4d-exp-obs.sha256` dòng 115. Hai bản sao build manifest và TSV triển khai khớp `buoc-9/c5/sha256-tren-may.txt`. Hồ sơ T-077 và quy tắc `bang-o-e5.md` khớp blob HEAD cục bộ.
- **Cặp commit.** `git rev-parse origin/main 1bd83dc^ a7393bc^ t076-demo` xác nhận chuỗi cha. So toàn bộ blob JSON trong thư mục dashboards cho 4/4 dashboard HOAN-TAC khớp D3. Thay tên bộ hiển thị DEMO về `dev` trong RAM khớp 4/4 nội dung D3. `git diff --name-status eca2064 a7393bc` chỉ còn thêm tệp gỡ contact point, không thay luật. Đây là kiểm cấu hình local.
- **Nhãn, đồ thị và mục tiêu.** Bộ gom lấy `startsAt`, stage nhận mã ca mờ và t̂, V082 nhận dữ liệu cơ sở và gói bổ sung theo cấu hình ghim. G1 xuất hạng và cạnh từ đầu ra phương pháp. Đồ thị dịch vụ hiển thị quan hệ span của ca. Lệnh chấm mới đối chiếu sổ tiêm. Không thấy ô tiêm hoặc đáp án được truyền vào xếp hạng qua đường lệnh `orchestrator.py:117–155`. WHY-109 giải thích ghép ca, WHY-111 tách phủ đầu vào, WHY-112/113 khai thời điểm lựa chọn và khác biệt của bản demo. Không có cơ chế RCA hay ngưỡng mới được chọn trong cặp commit. Một ca đạt sẽ hỗ trợ phần tích hợp của P9/P10. Tác dụng tính toán của đồ thị, so sánh với baseline và chất lượng xếp hạng mà DT18/cô yêu cầu vẫn cần các gói đánh giá tương ứng.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. Đã kiểm bản 6 và từng phản hồi R1–R7/N1. Tiêu chí xong số 4 của SPEC cần lượt thực đạt C6 và `demo.md`. Bản nháp và lượt E5 cũ chưa đáp ứng tiêu chí đó.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-16.md`. Giữ lịch sử và bảng người làm để trống.
3. Đã kiểm Git, manifest, JSON ca E5, thời điểm stage và hai nhánh của bộ gom bằng dữ liệu trong RAM. Không kết nối các máy, chạy thực nghiệm, mở dữ liệu khóa, commit hoặc push.
4. **Đề xuất tiếp tục một lượt đáp tập trung vào các điểm còn chặn.** Minh quyết có cho sửa tiếp runbook trước D4 hay không. Đề xuất giữ cặp commit và khung ước lượng D10 hiện tại, xử lý các mâu thuẫn từ mã và tài liệu sẵn có. Chạy ngay sẽ buộc thao tác viên tự chọn quy tắc chấm hoặc xử lý ca dở khi lỗi đã xảy ra. Chi phí sửa và đối chiếu là công việc cục bộ, chưa cần thời gian máy thử. D2 vẫn cần kết luận riêng của Minh. Thời gian B14 thực, khả năng nền sạch trước hạn và việc mở đúng ca trước N chỉ phân xử được trên lượt diễn tập đã duyệt. Nếu cần trình bày trước khi có lượt đó, dùng chứng cứ E5 và ghi rõ là phát lại.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/, SPEC.md bản 6. Đầu ra là results/T-076/exp-app/runbook-online.md bản 6 và cặp commit lab DEMO/HOAN-TAC.
- Công đoạn: người làm đáp REVIEW-16 về phản hồi và bản sửa sau REVIEW-15.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude là người làm, Codex là người phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, results/T-076/exp-app/{runbook-online.md,ban-ghim-demo.md,buoc-9/}, results/T-073/{khai-truoc-e5.json,bang-o-e5.md,trien-khai-e5.md,e5/,dap-cx21/}, results/T-070/don/q4/, results/T-077/{README.md,trien-khai.md}, các mục liên quan trong docs/{MRP,WHY,DECISIONS,LESSONS}.md và hai tài liệu đề tài trong docs/reference/sources/.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW-7.md, tasks/T-077-don-lab-truoc-demo/{REVIEW.md,REVIEW-2.md}, tasks/T-076-pr17-otel-may-84/{REVIEW-9.md,REVIEW-11.md,REVIEW-12.md,REVIEW-13.md,REVIEW-15.md,REVIEW-16.md} và các bảng phản hồi đã có.
- Code và kết quả liên quan: repo lab D:/Project/flashticket-rca-lab tại eca2064, 1bd83dc và a7393bc, nhánh t076-demo. Xem ba diff, rca/online/, rca/batch/, rca/lib/, faults/injectors/docker/, load/controller/ và observability/. Repo RCA có src/m1_ft/chay_ca.py, bộ manifest E5, Q4 và bản chụp mã T-073. So runbook bản 5 ở blob 728d2325a với bản 6 ở file làm việc. Chỉ đọc cục bộ, không vào máy 84, exp-app, obs, máy tải.
- Phạm vi ghi được Minh cho phép trong lượt này: chỉ trả lời trong chat theo quyền đã cấp. Minh chưa duyệt ghi bảng REVIEW-16, LOG, STATE hoặc sửa tiếp runbook trong lượt đáp.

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
| R1 | **Đúng**; CHẶN chấm C6 và quyết định lặp | `orchestrator.py:223–225` chỉ xử lý sau t̂ + 600 + 150 s; tính lại trên `results/T-073/e5/su-co/bbc0a6d44f.json`: 753,55 s. Đã sửa (bản 7, Minh duyệt 29/11): B13 bước 1 tách loại (i) mất quan sát trong cửa sổ đã khóa và loại (ii) dịch vụ T-073 dừng vì hạ tầng xét tới khi có kết quả (E5 §5 mục 3, 4); `loai_loi` chỉ là phân loại sơ bộ. Stage thử lại (`orchestrator.py:164–175`): xét hạ tầng trước, không phải hạ tầng thì áp tiêu chí đã khóa (trượt) — ghi rõ **chờ Minh xác nhận ở D4**. | |
| R2 | **Đúng**; CHẶN B9.6 và xác nhận sạch sau gỡ | `test -e` vắng file trả 1, trùng mã lỗi; `inject.py:313–322` gỡ với `check=False` rồi gọi hàm có thể báo sạch khi đọc lỗi. Đã sửa: `kiem_demo.py sach` — lease ba trạng thái (`sudo -n ls -A` thư mục rồi mới xét tên; vắng / đọc được / lỗi), `inject-state/` liệt kê được, hạn pause đọc được; kiểm thử ls lỗi ≠ vắng, JSON hỏng, lease còn hạn/off, toxic, curl lỗi, hạn quá chưa gỡ, thư mục thiếu. C5: chạy `verify` để gỡ, xác nhận bằng `sach` (tối thiểu `pause_payment=false`). Chạy thật trên app 29/11: `sach`, đọc được hai lease `pool.hold` đã hết hạn từ lần thử hook. | |
| R3 | **Đúng**; CHẶN nghiệm thu A7 | Bộ gom có thể ghép Test vào ca có sẵn (`incidents.py:189–211`), khi đó không có dòng "sự cố mới". Đã sửa A7: `kiem_demo.py tim-test <OUT> <seq>` tìm theo `spool_seq` trong `su-co/*.json#/canh_bao`, chấp nhận mở ca mới hoặc ghép; kiểm thử trên ca E5 `bfa21268f6` (mở ca mới) và ca giả ghép sau `DatasourceNoData`. | |
| R4 | **Đúng**; CHẶN kết luận lượt hợp lệ khi thiếu lịch sử | Đã sửa: A1 `kiem_demo.py chup` trên obs và app (ID, `StartedAt`, `RestartCount`, trạng thái, image mọi container, gồm Collector agent), chụp lại sau A4 và sau B14; `so-chup` so cả ID và `StartedAt`, không chỉ số đếm (kiểm thử: cùng `RestartCount` nhưng `StartedAt` mới → phải định vị). Chạy thật 29/11: obs 6, app 14 container. | |
| R5 | **Đúng**; CHẶN B9.3 và C1 khi mất tiến trình | Đã sửa: A7 ghi PID; `kiem_demo.py dieu-phoi <OUT> <PID> <G1>` kiểm tiến trình đúng dòng lệnh còn sống, STOP (OUT và chung), offset theo byte dòng hoàn chỉnh, ca `dang_chay`, tiến trình con; B9.3 tách chờ (còn spool/ca chạy) với lỗi điều kiện chạy (chết/STOP). C1: tiến trình chết → không chờ, không sửa tay, không phát lại, giữ file ca dở, kiểm tiến trình con rồi hoàn tác. Kiểm thử tiến trình chết + `dang_chay`, offset trễ, dòng cuối chưa xong. | |
| N1 | **Điểm phụ**; KHÔNG CHẶN | §6 trỏ phép đo NTP ở B10 ("độ lệch NTP đo ở B10"). Thêm: kiểm thử cục bộ 21 ca đạt; chạy thật chỉ đọc `sach`, `chup`, `g1-a2` (bộ `dev`, ba bản đều khớp ba tập), `bo-nhan` (cửa sổ bước 9). Phát hiện khi chạy thật: `bo-nhan` với thư mục spool không tồn tại báo "lệch" thay vì "chưa xác minh" → đã sửa và thêm kiểm thử; đầu ra thử `thu-tren-may/bo-nhan-buoc9.json` là của bản trước sửa (giữ lại, luật cứng 10). | |

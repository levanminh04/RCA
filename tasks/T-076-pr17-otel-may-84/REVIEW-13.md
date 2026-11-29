# Phản biện T-076 — lượt 13

- **Người phản biện** Codex. **Người làm** Claude. **Ngày** 29/11/2026. Các giờ dưới đây là UTC.
- **Công đoạn** Kiểm phản hồi và sửa sau REVIEW-12, SPEC bản 6, P9/P10. Minh cho ghi riêng bản lượt này.
- **Nguồn** AGENTS, STATE, SPEC, LOG, DT18 §2, hướng dẫn giảng viên §1–2, MRP P9/P10, LESSONS QT16–19, khối DECISIONS T-076 ngày 29/11 và WHY-112/113. Đã đọc mô tả PR local và trên GitHub, bản ghim demo, file gốc bước 9 và manifest T-067. Mốc so diff repo RCA là `4ba7e52`. Mã CD là đầu PR `401a177` trên main `befe155`. Hai bản lab đối chiếu là `f7f9a0b` và `eca2064`.
- **Tự soát độc lập** Đọc bản sửa, kiểm kê, script thu và lần đường điều khiển CD trước khi mở bảng phản hồi REVIEW-12. Sau đó ghép số liệu trực tiếp từ file gốc và kiểm từng phản hồi, kể cả N1. Dưới đây, `C5/` chỉ `results/T-076/exp-app/buoc-9/c5/`.

## Kết luận chung

Đề nghị Minh công nhận bằng chứng bước 9 cho bản đang chạy và **điều kiện bắt đầu lui về cả hai bản cũ tại 08:13:11Z**. WHY-112 đã ghi đúng thứ tự quyết định. Còn một câu sai trong mô tả PR ảnh hưởng lựa chọn đích khôi phục Ticket và một câu sai về số phận của index khi phục hồi DB. Chỉ câu thứ nhất ảnh hưởng quyết định dùng hướng dẫn CD trước merge.

## Các điểm

### R1. Ticket có thể đọc baseline của chính đích lui sau merge — CHẶN dùng nguyên hướng dẫn để quyết đường lui Ticket

**Ở đâu.** `results/T-076/mo-ta-pr17.md:87` và mô tả PR đã đăng nói `writer-baseline` chỉ được đọc khi `current` là snapshot cũ bật reader, nên sau khi phát PR thành công nhánh này không áp dụng. Phần ngay trước đó nói đúng rằng CD từ chối *đích* cũ bật reader.

**Đường thực thi.** Trong `deploy/scripts/deploy-k8s-service.sh`, biến `previous` ban đầu lấy từ `current` (dòng 26–29). Khi bấm rollback, `target` lại là thư mục revision lấy từ con trỏ `previous` đã lưu (299–304, 411). Có hai phép kiểm khác nhau:

1. Với C0 Ticket dạng cũ, reader **tắt**, profile recovery-1 và các điều kiện trước đó hợp lệ, nhánh 937–944 được bỏ qua nếu `current` mới không bật reader. Nhưng 945–948 vẫn kiểm file `target/writer-baseline` nếu có. Điều kiện `not legacy` ở đây loại riêng profile HPA 1–2 mô tả ở dòng 891–892. Một snapshot dùng khóa DB cũ vẫn có thể thỏa `not legacy`.
2. Sau khi Python kiểm xong, shell dòng 952 đọc **file của target** nếu có rồi gán lại `previous`. Điều này có thể đổi revision ghi vào con trỏ sau thành công (1060–1062) và đích CD thử khôi phục nếu áp workload lỗi (1082–1084). Có nguồn thật cho file này: script ở main cũ `88c6893` có nhánh ghi tên chính revision vào `target/writer-baseline` khi lui từ reader về writer. Đích như vậy có thể đã tồn tại trước PR.

**Hệ quả.** Một baseline của đích không hợp lệ có thể làm CD dừng trước khi áp. Nếu baseline hợp lệ trỏ chính C0, khi áp C0 lỗi, điều kiện `previous != target` không đạt. Khi đó CD có thể báo `NO_PREVIOUS_K8S_REVISION` thay vì tự quay về bản mới vừa chạy. Đây là hệ quả đọc được từ mã. Chưa có bằng chứng C0 trên 84 có file ấy hoặc đã gặp lỗi. Khi triển khai *mới* từ PR, thư mục revision mới được tạo và nhánh định dạng mới không tạo file baseline. Điểm đã sửa về lần phát mới vẫn đúng.

**Sửa tối thiểu.** Thay câu dòng 87 ở bản local và trên PR bằng hai điều kiện riêng: C0 cũ bật reader bị loại; với C0 cũ tắt reader, xem profile và baseline lưu **tại C0** nếu có vì nó có thể quyết định cả đích khi phục hồi lỗi. Khi nhóm ghi nhận C0 theo bước 6, chỉ cần xác định trường hợp này đối với Ticket. Nếu C0 đã xác nhận ở định dạng mới và không có baseline thì tình huống nêu trên không cản đường lui đó. Giữ PR revert là phương án phát mới qua CD. Không cần thay script hay diễn tập trên 84 để sửa câu này.

### R2. Đối tượng tạo sau dump có thể bị xóa cùng bảng — KHÔNG CHẶN demo và đường lui chỉ đổi image

**Ở đâu.** `results/T-076/exp-app/ban-ghim-demo.md:73` đã thu hẹp đúng tác dụng trực tiếp của `pg_restore --clean` về các đối tượng trong archive, nhưng ghi đối tượng không có trong dump “vẫn còn”. Phần nói về lỗi phụ thuộc và khả năng hủy cả giao dịch cũng đúng.

**Phản ví dụ ngay trong task.** Migration `deploy/postgres/migrations/2026-11-21-event-seats-event-id-index.sql` tạo `seats_event_idx` trên `event_schema.tbl_event_seats` **sau** dump. Nếu phục hồi thành công với thao tác xóa rồi dựng lại bảng này, PostgreSQL xóa cả index đang gắn vào bảng. Archive trước migration không dựng lại index mới đó. Một đối tượng độc lập tạo sau dump thì có thể tồn tại tiếp. Phép kiểm ở `C5/lay-app.out`, mục `db-sau-migration`, cho thấy index đã hiện diện sau migration. Chưa có lần phục hồi nào để ghi nhận mất dữ liệu. [PostgreSQL 16 — pg_restore](https://www.postgresql.org/docs/16/app-pgrestore.html), [PostgreSQL 16 — DROP TABLE](https://www.postgresql.org/docs/16/sql-droptable.html)

**Sửa tối thiểu.** Đổi phần trong ngoặc thành “đối tượng độc lập ngoài dump có thể còn; index hoặc ràng buộc gắn vào bảng bị xóa có thể mất cùng bảng”. Giữ điều kiện Minh duyệt riêng nhánh (b), so mục lục dump và quan hệ phụ thuộc khi cần phục hồi. Điểm này chặn khẳng định mọi đối tượng mới đều được giữ. Nó không yêu cầu chạy phục hồi hay trì hoãn REVIEW-9.

## Đối chiếu các lượt trước

| Điểm REVIEW-12 | Kết luận và bằng chứng ở lượt này |
|---|---|
| R1 | **Đúng một phần về bản sửa.** Workflow lấy đúng `ENV_<SVC>` và ghi env-file cho lần Maven build/deploy hoặc recreate (`_deploy-service.yml:163,230–235`). Kiểm Ticket/Payment cũ bật reader, hợp đồng Booking chỉ cho đích mới, các khóa Event và mặc định pool Payment 10/10 đều đối chiếu được trong script và `payment-service/src/main/resources/application.yaml`. Phần còn sai là đọc baseline của đích Ticket ở R1 trên. |
| R2 | **Đúng, đã xử lý trong phạm vi kiểm kê.** ID từ lệnh inspect khớp manifest cả 14 tag, đúng file Compose và đúng tên env. Đã có ID đầy đủ cho bảy thành phần hạ tầng. Bản ghim phân biệt điều kiện bắt đầu với hành vi sau khi lui. Không còn yêu cầu bổ sung kiểm kê này. |
| R3 | **Đúng, đã xử lý.** WHY-112 dòng 1576 trở đi ghi bốn mốc. `f7f9a0b` có hai pool cùng PostgreSQL cho Event/Payment. LOG 01:17Z và 01:19Z ghi lỗi 503 rồi mới cấp quyền. LOG 01:42Z ghi trùng tên pool trước khi đổi host đọc. `git diff f7f9a0b eca2064 -- test-environment/overrides` tách được hai file sửa và hai file mới của Ticket/Booking sau rebase. Lượt 001 và 002 dùng cấu hình khác nhau. WHY-113 chỉ kết luận hook giữ kết nối pool ghi trong điều kiện đã thử. |
| R4 | **Đúng một phần về bản sửa.** Đã phân biệt mất dữ liệu trên bảng được phục hồi với lệch thời điểm giữa các DB. Từ “vẫn còn” tạo nhận định mới quá rộng, xem R2 trên. |
| N1 của người làm | **Đúng.** Bản tin thay thế tại LOG dòng 1820 chỉ đúng GitHub Secret cần xác nhận và phân biệt Secret của C0. Khớp workflow và các mẫu `deploy/k8s/examples/*.secret.env.example` của bốn service. STATE đã cập nhật nguồn cấu hình và bỏ mục chờ DECISIONS đã ghi. Chứng cứ chỉ cho thấy có nháp tin mới. Việc gửi do Minh quyết. |

Với REVIEW-11 R1–R7, số liệu HTTP, quyền SQL Payment, Eureka, mốc lab và mốc cảnh báo đã được phân xử riêng ở REVIEW-12. C5 lần này bổ sung đích lui. Các điểm lịch sử của REVIEW 1–8, 10 và T-077 REVIEW-2 đã có bảng đối chiếu ở REVIEW-11, tiếp nối tại REVIEW-12. Gói sửa mới không thay code listener, hook, phương pháp hay runbook. N3–N5 của T-077 thuộc lượt kiểm runbook bản 4 tại REVIEW-9.

## Tuân thủ quy trình

Minh duyệt gói sửa ngày 29/11. Đối chiếu file làm việc và phạm vi gói cho thấy thay đổi tương ứng với bốn file kiểm kê mới, bản ghim, mô tả PR, WHY, dòng T-076 của STATE, phần nối LOG và bảng trả lời REVIEW-12. LOG ghi rõ người làm đã thấy tóm tắt phản biện trước khi tự soát. Vì vậy N1 có căn cứ ở mã workflow, nhưng không dùng phản hồi như một lần xác nhận độc lập thứ hai. Việc ghi WHY sau kết quả đã được khai đúng thời điểm. DECISIONS lưu quyền dùng đầu PR cho demo. Chưa thấy thay đổi thuật toán, dữ liệu khóa, nhãn, đặc trưng đồ thị hay cách chấm trong gói này.

Rà tên hai file văn bản được đề nghị sửa trong manifest, danh sách SHA và kế hoạch của T-076 không thấy chúng là đầu vào được ghim của job. Sửa hai câu làm đổi nội dung hai tài liệu. Phần PR cần đồng bộ lại sau khi Minh duyệt. Các bằng chứng kiểm kê và kết quả thực nghiệm vẫn dùng được.

## Điều đã kiểm và thấy đúng

- **Hai đích lui.** Đọc riêng hai khối `image` trong `C5/dich-lui.out`, ghép theo service với `C5/manifest-t076.json` và `results/T-067/build/build-manifest-dem-lai.json`. Kết quả 7/7 cho từng bản. Đối chiếu thêm `C5/dich-lui-doi-chieu.json#/t076/<svc>/id_manifest` và `#/t067/<svc>/id_manifest_T067`. SHA-256 của manifest T-067 khớp `results/T-067/build/hash-tren-may.sha256`. Với manifest t076, có bản chép và đối chiếu độc lập các ID qua inspect; hồ sơ mới không kèm hash tại nguồn cho toàn bộ byte của manifest này.
- **Compose, env và hạ tầng.** Trong khối `compose`, 14/14 dòng có hash SHA-256, tag và đường dẫn env theo đúng service. Trong khối `env`, hai thư mục đều có mode 700, chủ ubuntu, mỗi thư mục liệt kê 11 tên, gồm đủ bảy tên env được tham chiếu. Script dùng phép thử đọc cho YAML và liệt kê tên env. Kết quả không xác nhận nội dung hay quyền đọc từng file env. Khối `ha tang` có bảy container với image ID, RepoDigest đầy đủ, restarts 0 và tiền tố khớp bảng ghim. Đây là trạng thái tại giờ kiểm kê.
- **Bản demo hiện tại.** Tính lại SHA-256 hai file manifest build và TSV triển khai theo `C5/sha256-tren-may.txt`, cùng ba file SQL lấy từ Git tại `401a177`: cả năm khớp. Ghép ID giữa manifest, dòng END và container của bảy service đều khớp. Đếm trường `ket_qua` trong `buoc-9/kiem-tin-hieu{,-2}.json` được 38/38 đạt ở mỗi lượt. Tám dòng `method-output` trong `buoc-9/v082-so-chuan.out` khớp theo ca và tên file với `results/T-067/bao-ve-sau.sha256`.
- **PR.** Lệnh chỉ đọc `gh pr view 17` cho base `befe155`, head `401a177`, OPEN, draft, MERGEABLE, 14 kiểm thành công và một kiểm bỏ qua. Nội dung mô tả khớp file local sau chuẩn hóa xuống dòng. CI này không kiểm câu diễn giải ở dòng 87.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. Đã kiểm độc lập gói sửa và đối chiếu đủ R1–R4, N1 của REVIEW-12.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-13.md`. Không commit, sửa PR, truy cập máy vận hành hay chạy thực nghiệm.
3. **Tiêu chí SPEC.** Tiêu chí 3 có đủ bằng chứng cho bản demo, tín hiệu, hồi quy dev và sự hiện diện của image, cấu hình cho hai đích lui ở giờ kiểm kê. Hành vi của bảy service sau khi lui trên DB hiện tại chưa được diễn tập. Tiêu chí 1 còn quyết định trước merge của Minh và nhóm. Tiêu chí 2 chỉ kiểm được sau merge trong cửa sổ C4. Tiêu chí 4 chờ runbook và C6. Hồ sơ tiêu chí 5 có từ lượt trước, nằm ngoài thay đổi lần này. Bước 9 phục vụ tích hợp P9 và phần quan sát theo DT18. Độ chính xác xếp hạng trên FlashTicket và kết quả demo P10 cần bằng chứng của phần đánh giá tương ứng.
4. **Đề nghị một lượt đáp tập trung vào R1 và R2.** Minh có thể công nhận ngay phần kiểm kê và WHY-112. Đề nghị sửa câu về Ticket trước khi nhóm dùng hướng dẫn quyết merge, và sửa câu về index trước khi dùng nhánh phục hồi DB. Nếu nhóm xác nhận C0 tránh trường hợp ở R1, Minh có thể quyết riêng việc merge dựa trên C4. Nhánh DB (b) có thể tiếp tục để mở. Không cần build lại, chạy tải, lui thử hay thu thêm dữ liệu chỉ để giải quyết hai sai lệch văn bản. Giữ thứ tự REVIEW-9 và quyền quyết bước 10 như Minh đã giao.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/, SPEC.md bản 6.
- Công đoạn: Người làm đáp REVIEW-13.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude làm, Codex phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, docs/{STATE,WHY,DECISIONS,LESSONS,MRP}.md, DT18 và hướng dẫn giảng viên trong docs/reference/sources/, results/T-076/mo-ta-pr17.md, results/T-076/exp-app/{ban-ghim-demo.md,buoc-9/}, results/T-067/build/, mô tả PR #17 và git diff so với 4ba7e52.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW.md, REVIEW-2.md đến REVIEW-8.md, REVIEW-10.md đến REVIEW-13.md và tasks/T-077-don-lab-truoc-demo/REVIEW-2.md. REVIEW-9 dành cho runbook.
- Code và kết quả liên quan: D:/Project/ft-pr17-dung-lai @401a177 trên befe155, PR https://github.com/levanminh04/flash-ticket-platform/pull/17, D:/Project/flashticket-rca-lab @eca2064, results/T-076/exp-app/buoc-9/c5/. Chỉ đọc, không vào máy 84, exp-app, obs hay máy tải.
- Phạm vi ghi được Minh cho phép trong lượt này: Chỉ trả lời trong chat, trừ khi Minh duyệt rõ phạm vi ghi cho lượt đáp.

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

| Điểm | Ý kiến người làm, mức chặn | Lý do, bằng chứng, hậu quả và phần còn thiếu | Minh quyết |
|---|---|---|---|
| R1 | **Đúng**; CHẶN dùng hướng dẫn để chọn đường lui Ticket | Đọc `deploy-k8s-service.sh` @`401a177`: 945–948 kiểm `target/writer-baseline` với đích cũ tắt reader (không phải profile `legacy` 1–2), 952 gán lại `previous` từ file đó, 1060–1062 ghi con trỏ sau lui, 1082–1084 khôi phục theo nó; `88c6893` có ghi file này (508–534). Câu cũ chỉ xét `current`, bỏ đích. Đã sửa (Minh duyệt 29/11): `results/T-076/mo-ta-pr17.md` thay câu bằng điều kiện C0 cũ tắt reader có file `writer-baseline` → kiểm và dùng làm `previous`, hệ quả `NO_PREVIOUS_K8S_REVISION` khi trỏ chính C0; khi ghi nhận C0 kiểm dạng, reader, có file baseline không. `gh pr edit` → PR khớp file. Chưa biết C0 trên 84 có file này không. | |
| R2 | **Đúng**; KHÔNG CHẶN | `seats_event_idx` tạo 00:56Z sau dump trên `tbl_event_seats`; `pg_restore --clean` xóa rồi dựng lại bảng có trong dump nên index mất theo bảng. Đã sửa câu trong ngoặc ở nhánh (b) của `ban-ghim-demo.md`: đối tượng độc lập ngoài dump có thể còn; index/ràng buộc gắn vào bảng được dựng lại mất theo bảng, nêu ví dụ này. | |

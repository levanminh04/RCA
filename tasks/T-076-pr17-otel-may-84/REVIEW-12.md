# Phản biện T-076 — lượt 12

- **Người phản biện** Codex. **Người làm** Claude. **Ngày** 29/11/2026. Giờ trong các bằng chứng là UTC.
- **Công đoạn** Kiểm phản hồi và sửa sau REVIEW-11, SPEC bản 6, P9/P10. Minh cho ghi riêng bản lượt này.
- **Nguồn** AGENTS, STATE, SPEC, LOG, DT18 §2, hướng dẫn giảng viên, MRP P9/P10, LESSONS, WHY-112/113 và khối DECISIONS T-076 ngày 29/11. Đã đối chiếu bản làm việc với RCA `4ba7e52`, mô tả PR đã đăng, mã CD ở `401a177` trên main `befe155`, repo lab ở `eca2064`, bản ghim và chứng từ bước 9. Dưới đây, `B/` là `results/T-076/exp-app/buoc-9/`.
- **Tự soát độc lập** Lần theo đường tạo Secret, chọn revision và từ chối rollback trong code. Đối chiếu các file gốc của C5 với bản ghim và thứ tự thay đổi trong Git/LOG trước khi đánh giá bảng trả lời của Claude.

## Kết luận chung

Bản `t076b` có bằng chứng đủ để xác nhận bảy image chạy đúng bản build, bộ kiểm tín hiệu đạt và hai ca dev V082 lặp lại đầu ra cũ. Còn hai quyết định cần giữ mở: dùng hướng dẫn hoàn tác để quyết merge (R1) và nghiệm thu phần “bản cũ còn hoàn tác được” của tiêu chí 3 (R2). Bước 9 đóng góp bằng chứng tích hợp cho DT18 và P9. Hiệu quả chẩn đoán đầu cuối trong buổi demo P10 còn phụ thuộc C6.

## Các điểm

### R1. Hướng dẫn chọn đích hoàn tác vẫn có thể dẫn tới revision bị CD từ chối — CHẶN dùng hướng dẫn để quyết merge

**Đích Ticket.** `results/T-076/mo-ta-pr17.md`, mục Hoàn tác, nói rằng nếu snapshot C0 cũ bật `TICKET_LIST_REPLICA_ENABLED` thì CD đòi `writer-baseline`. Tại `deploy/scripts/deploy-k8s-service.sh:855–860,891–899`, đích định dạng mới thoát riêng. Với đích cũ bật reader và đã qua các kiểm trước, tổ hợp `mode == 'rollback' and use_reader` dừng ngay bằng `TICKET_ROLLBACK_REQUIRES_WRITER_REVISION`. Thêm một baseline hợp lệ cũng không làm C0 đó trở thành đích được phép. Mã gần giống `TICKET_WRITER_REVISION_REQUIRED` có ở các nhánh khác, gồm kiểm một đích writer ở dòng 937–948. Tìm thấy chuỗi trong script chưa kiểm được nhánh sẽ chạy. Đây là lỗi của hướng dẫn đã đăng. Chưa có sự cố rollback trên 84 được quan sát.

**Các service và nguồn cấu hình.** Payment cũng từ chối snapshot cũ có cờ reader khác `false` (vắng cờ thì mặc định `false`), dòng 1043–1048. Booking kiểm hợp đồng image với đích rollback định dạng mới, còn snapshot cũ đi nhánh riêng ở dòng 519–534. Với lần phát mới, nguồn vào là GitHub Secret `ENV_<SVC>` được workflow ghi ra env-file, rồi CD dựng Secret đích (`.github/workflows/_deploy-service.yml:163,230–235`, script CD dòng 325–369). Xem tên khóa trong Secret đang chạy chỉ mô tả một phần trạng thái C0. Chẳng hạn Event và Payment đều kiểm hai host khác nhau, Event còn kiểm pool tối đa 5/2 (dòng 598–608, 1007–1017). Người giữ cấu hình có thể xác nhận các điều kiện này mà không công bố giá trị.

**Đề xuất.** Sửa mục Hoàn tác ở bản local và PR cùng một lần: tách nguồn cấu hình lần phát mới khỏi snapshot C0, ghi điều kiện loại đích Ticket/Payment, giới hạn hợp đồng Booking và chỉ đúng nhánh còn đọc baseline. Giữ các phần đã đúng về `previous` sau phát thành công, Discovery và khả năng khôi phục thất bại. Khi cập nhật trạng thái, sửa chỉ dẫn cũ ở dòng T-076 của STATE còn yêu cầu xác nhận reader bốn service và đọc baseline chung. Việc chọn đích thực tế vẫn cần nhóm xác nhận snapshot/profile tương ứng. Chỉ cần đọc mã để sửa hướng dẫn.

### R2. Có bằng chứng cho bản đang chạy, còn thiếu bằng chứng về đích lui — CHẶN nghiệm thu đủ tiêu chí 3

**Phạm vi.** SPEC dòng 99 yêu cầu kiểm tag image cũ còn tồn tại. Dòng 132 yêu cầu bản cũ còn hoàn tác được. Bản ghim chỉ hai đích gồm `t076` và `t067` cùng thư mục Compose/env tương ứng. Dữ liệu T-067 và LOG 01:09–01:16 xác nhận các bản cũ từng triển khai được. Phép đọc trong `B/c5/lay-app.sh` chỉ lấy ID của bảy container đang chạy và hash YAML của `t076b`. Nó không kiểm tag của hai đích cũ sau khi thay container. Bảng “Thành phần giữ nguyên” cũng chỉ dẫn LOG với các digest rút gọn. Bảy ID trong C5 thuộc bảy service ứng dụng, nên phép ghép đó không xác nhận riêng các digest hạ tầng.

**Hậu quả.** Ở lab `test-environment/scripts/deploy.sh:16–24`, script xét tag của *từng* service ngay trước khi thay container đó. Nếu một tag sau bị thiếu, những service trước có thể đã đổi. Đó là tình huống chưa kiểm. Hồ sơ không cho thấy tag nào đã mất. Hai endpoint Event `t067` trả 200 ngay sau migration là bằng chứng tương thích có giới hạn, ở thời điểm trước tải.

**Đề xuất.** Công nhận phần bản mới ngay. Với đích lui Minh muốn giữ, ưu tiên dẫn bản kiểm kê **đã có** nếu ghi đủ thời điểm, tag → ID của bảy service và khả năng đọc bộ Compose/env đúng đích. Nếu thiếu, Minh có thể cho trích chỉ đọc các mục đó cùng ID hạ tầng cần ghim, không lấy nội dung env. Chi phí là một lượt đọc, không dừng service. Có thể chọn chỉ ghi “đã triển khai trước đây, chưa xác nhận còn sẵn” và giữ phần tiêu chí này mở. Kể cả đủ file và tag cũng chỉ chứng minh điều kiện để bắt đầu lui. Xác nhận cả hành vi nghiệp vụ sau khi lui trên DB hiện tại cần bằng chứng vận hành riêng; không đề nghị diễn tập chỉ để hoàn tất lượt phản biện này.

### R3. WHY-112 gộp cấu hình chọn trước build với hai sửa sau khi có kết quả — CHẶN dùng câu “lựa chọn không đổi” cho toàn cấu hình

**Bằng chứng.** WHY-112 dòng 1574–1578 mô tả chung một PostgreSQL, quyền đọc trực tiếp và host `localhost`. Phần chọn một PostgreSQL, không SSL và `targetServerType=any` đúng là có trước build đầu. Nhưng LOG 01:17Z ghi Event trả 503, 01:19Z mới có “Duyệt cấp quyền”. Lúc 01:42Z ghi hai pool trùng tên, rồi Minh chọn H1 và đổi host đọc. `git diff f7f9a0b eca2064 -- test-environment/overrides/event-service.yml` cho thấy host đọc đổi từ `127.0.0.1` sang `localhost`. Hai quyết định đến sau giải thích vì sao lần kiểm sau có thể đọc được và phân biệt được số liệu của hai pool. WHY-113 đã ghi đúng thứ tự riêng của việc sửa hook.

**Đề xuất.** Giới hạn “không đổi” vào kiến trúc một DB. Ghi cấp quyền sau lỗi đọc, đổi host sau khi quan sát trùng nhãn, rồi mở rộng Ticket/Booking theo main mới. DECISIONS đã tách các lần duyệt. Sửa WHY đủ để người đọc biết phần nào được chọn trước từng phép thử. Giữ nguyên kết quả hai lượt và kết luận hook ở điều kiện không tải.

### R4. Mô tả tác dụng của phục hồi DB rộng hơn lệnh thực hiện — KHÔNG CHẶN demo hoặc đường lui chỉ đổi image

Bản ghim đã tách đúng hai đường lui và nêu nguy cơ lệch dữ liệu giữa các DB. Riêng nhánh (b) còn nói lệnh đưa “toàn bộ các đối tượng” của `event_db` về giờ dump. Với `--clean`, PostgreSQL xóa các đối tượng **sẽ được phục hồi từ archive**. Ví dụ, một schema độc lập tạo sau dump có thể còn nguyên. Nếu có phụ thuộc cản việc xóa, phục hồi một giao dịch có thể thất bại toàn bộ. Chưa có lần phục hồi hay mất dữ liệu nào trong hồ sơ. Đề nghị đổi câu trên, giữ cảnh báo dữ liệu Event phát sinh trên bảng được phục hồi có thể mất và ba DB kia vẫn ở thời điểm mới. Nếu sau này chọn nhánh (b), cần đối chiếu mục lục dump, dữ liệu và quyền liên quan trước khi quyết. [Tài liệu PostgreSQL 16 về pg_restore](https://www.postgresql.org/docs/16/app-pgrestore.html)

## Đối chiếu các lượt trước

| Điểm REVIEW-11 | Kết luận về phản hồi và bản sửa |
|---|---|
| R1 | **Đúng một phần.** Đã sửa lần phát mới của Booking/Ticket và ý nghĩa C0. Đích reader cũ và cách xác nhận đầu vào phát mới còn R1 lượt này. Bản PR trên GitHub khớp file local. |
| R2 | **Đúng** về các thiếu sót đã nêu và bằng chứng mới cho `t076b`. Chuỗi ID, cấu hình, schema/index và Eureka đã kiểm được. Phần còn lại của tiêu chí 3 xem R2 lượt này. |
| R3 | **Đúng một phần.** Tách lui image khỏi phục hồi DB, giới hạn bằng chứng tương thích và nêu rủi ro thu quyền là đúng. Câu về toàn bộ đối tượng còn R4 lượt này. |
| R4 | **Đúng** về kết quả đã sửa. Trong `B/c5/lay-obs.out`, hai mục `http_req_failed` đều có `value=0`, `passes=0`, `fails` lần lượt 3.332 và 3.325. Với metric này, mẫu mang giá trị true mới là request lỗi. Hai hash summary ở mỗi lượt khớp giữa phép băm tại nguồn và manifest của lượt. Các trường `journey_failed`, `dropped_iterations` trích ra null. Không dùng null để tính số lỗi. |
| R5 | **Đúng** về chứng cứ hiện tại. `B/cap-quyen-doc.out` giữ lỗi tên bảng ban đầu. `B/c5/lay-app.{sh,out}` cho thấy giao dịch chỉ đọc dưới role `payment_admin` đếm được 0 dòng ở `tbl_refunds`. Phần đếm quyền trả Event 12/12, Payment 13/13. Kiểm SQL này chưa đi qua đường đọc của ứng dụng Payment. Các lệnh chỉ nhắc từ chat ở R4/R5 không cần dùng làm bằng chứng. |
| R6 | **Đúng.** `B/tai-start-2.out#/result/labCommit` ghi phiên bản của lượt 002. Hai biên nhận `B/lab-eca2064-{obs,tai}.out` và LOG ghi mốc đồng bộ sau đó. Sáu file của `git diff --name-only ba1e4cb eca2064` đều dưới `test-environment/`. D1/D3 trong runbook bản 4 phân biệt đầu PR và bản lab. |
| R7 | **Đúng.** Trong `B/c5/lay-obs.out`, bốn sự kiện resolved của đợt p95 đầu lượt 002 có `endsAt` từ 02:52:50 đến 02:55:40. Đợt Payment sau có `startsAt` 02:58:40, `endsAt` 02:59:10, nhận resolved 02:59:28. Hai lượt tải chưa xác định được một thời lượng làm ấm luôn đủ. |

Bảng trả lời REVIEW-11 có R1–R7, không có dòng N mới. Với REVIEW 1–8, 10 và T-077 REVIEW-2, đối chiếu từng điểm đã lưu ở REVIEW-11, mục “Đối chiếu các lượt trước”. Diff từ `4ba7e52` của lượt sửa không đổi code listener, hook, thuật toán hay ngưỡng. Điểm thay đổi ảnh hưởng kết luận lịch sử là quy tắc CD trên main hiện tại (R1). Ba sửa N3–N5 của T-077 nằm trong runbook bản 4. REVIEW-9 còn dành cho bản runbook đó.

## Tuân thủ quy trình

Minh duyệt ghi khối DECISIONS và gói sửa REVIEW-11. Các đầu ra C5, bảng trả lời, phần LOG nối thêm, hai mục WHY và phần mô tả PR thuộc gói được giao. Runbook bản 4 và chứng từ đồng bộ là việc đã có ở lượt trước. LOG chủ động khai Minh đã dán tóm tắt của Codex trước bước tự soát của Claude, nên không tính phản hồi đó là lần xác nhận độc lập. LOG làm rõ đề xuất rebase đã bao gồm mở rộng và kiểm lại, còn push dựa vào kế hoạch H1 duyệt trước. DECISIONS lưu riêng việc Minh cho dựng từ đầu PR. Chưa thấy căn cứ kết luận người làm tự ý đổi mục tiêu hay dùng dữ liệu khóa. Luật ghi WHY trước khi dùng kết quả đã không đạt ở thời điểm chạy. Bổ sung WHY khôi phục được lý do, còn trình tự của WHY-112 cần sửa như R3.

Dòng T-076 trong STATE vừa chỉ đúng thứ tự REVIEW-12 rồi REVIEW-9, vừa còn chữ chờ ghi DECISIONS dù khối này đã có. Đề nghị xử lý cùng chỉ dẫn trước merge ở lần cập nhật dòng này được phép. Khi rà tên mô tả PR, bản ghim và WHY trong các manifest/hash/plan của T-076, chưa thấy chúng được dùng làm đầu vào ghim của job. Sửa văn bản sẽ đổi hash của chính văn bản và cần đồng bộ lại mô tả PR nếu Minh duyệt. Các SHA của image, SQL và YAML thuộc bằng chứng đã thu.

## Điều đã kiểm và thấy đúng

- Kiểm bằng Python chỉ đọc: băm byte hai file `B/c5/build-manifest.json`, `t076b-trien-khai-1.tsv` theo `sha256-tren-may.txt`. Hai file khớp. Băm ba SQL từ `git show 401a177:deploy/postgres/migrations/<tên>`, cả ba khớp. Bản dump và bảy YAML chỉ có dấu băm ghi tại nguồn. Với YAML đã so từng dấu băm đó với `so-sanh-an-toan.json#/service/<svc>/sha256_cau_hinh`.
- Ghép theo tên service giữa manifest, dòng END trong TSV, `container.txt` và `ghep-image.json`: cả bảy cùng tag và ID tương ứng, cùng commit nguồn, arm64, Maven/Docker rc 0, container chạy và restarts 0. Sáu Eureka đạt, Discovery được bỏ qua theo thiết kế. Sáu cờ cấu hình mỗi service đều true. Chỉ Booking/Event có profile `rca-test` và bốn lớp hook trong JAR.
- Đếm đệ quy trường `ket_qua` trong `B/kiem-tin-hieu{,-2}.json`: mỗi file 38/38 đạt. Hai lượt cùng 721 hành trình bắt đầu và hoàn tất. Tám dòng băm `method-output` trong `B/v082-so-chuan.out` khớp theo ca và tên file với `results/T-067/bao-ve-sau.sha256`. Đây là hồi quy lõi trên hai ca dev đã có. Tên ca dùng để so đầu ra đã lưu. Không có thay đổi luồng đặc trưng, cạnh đồ thị hay xếp hạng trong bản sửa này.
- `gh pr view 17` ghi OPEN, draft, MERGEABLE, đúng base/head, 14 kiểm thành công và một kiểm bỏ qua. Mô tả khớp file local sau chuẩn hóa xuống dòng. CI kiểm code, còn finding R1 dựa trên đường điều khiển thực tế tại cùng head.

## Báo cáo lượt và đề xuất tiếp tục/dừng

1. Đã kiểm lại gói sửa, từng phản hồi và phần tiêu chí SPEC còn phụ thuộc.
2. Chỉ tạo `tasks/T-076-pr17-otel-may-84/REVIEW-12.md`. Không vào máy, chạy thực nghiệm, sửa PR hay commit.
3. Phần chạy bản mới của tiêu chí 3 có chứng cứ. Tiêu chí 1 còn chờ sửa hướng dẫn, xác nhận của nhóm và Minh quyết merge. Tiêu chí 2 cần kiểm sau merge. Tiêu chí 4 chờ REVIEW-9, Minh duyệt và kết quả C6. Hồ sơ mở rộng 84 của tiêu chí 5 đã có từ lượt trước, không có thay đổi liên quan trong gói sửa này.
4. **Đề nghị tiếp tục một lượt đáp.** Trước mắt Minh có thể công nhận phần chạy bản mới, giữ mở khả năng lui và cho người làm đáp R1–R4. Ưu tiên sửa hướng dẫn CD và thứ tự quyết định trong WHY. Xác minh bổ sung đích lui theo R2 chỉ cần nếu Minh muốn kết luận đích cũ hiện còn sẵn. Chờ tới khi cần mới lấy chứng cứ quyền/đối tượng để quyết nhánh phục hồi DB. Chạy lại build, tải hay V082 không phân xử các điểm này. Thứ tự soát runbook giữ theo Minh quyết.

## Prompt bàn giao cho người làm

```text
Bạn thực hiện một lượt đánh giá độc lập trong repo D:\RCA-flashticket.
Đọc AGENTS.md trước. Giữ đúng vai trò và phạm vi đã được Minh duyệt.

Thông tin lượt này:
- Task hoặc đề xuất: T-076, tasks/T-076-pr17-otel-may-84/, SPEC.md bản 6.
- Công đoạn: Người làm đáp REVIEW-12.
- Gói/cổng: P9/P10, tích hợp ngoài G0–G4.
- Người làm và người phản biện chính thức: Claude làm, Codex phản biện.
- Tài liệu gốc: tasks/T-076-pr17-otel-may-84/{SPEC.md,LOG.md}, docs/{STATE,WHY,DECISIONS,LESSONS,MRP}.md, nguồn DT18 và hướng dẫn của cô, results/T-076/mo-ta-pr17.md, results/T-076/exp-app/{ban-ghim-demo.md,buoc-9/}, mô tả PR #17 và git diff so với 4ba7e52.
- Phản biện và phản hồi trước: tasks/T-076-pr17-otel-may-84/REVIEW.md, REVIEW-2.md đến REVIEW-8.md, REVIEW-10.md, REVIEW-11.md, REVIEW-12.md và tasks/T-077-don-lab-truoc-demo/REVIEW-2.md. REVIEW-9 dành cho runbook.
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
| R1 | **Đúng**; CHẶN dùng hướng dẫn để quyết merge | Đọc `deploy-k8s-service.sh` @`401a177`: Ticket snapshot cũ bật reader bị từ chối thẳng (`TICKET_ROLLBACK_REQUIRES_WRITER_REVISION`, dòng 897–898); Payment snapshot cũ có `PAYMENT_REPORT_REPLICA_ENABLED` khác `false` bị từ chối (`PAYMENT_ROLLBACK_REQUIRES_WRITER_REVISION`, 1043–1046) — tôi bỏ sót; Event, Payment kiểm RW khác RO, Event pool ≤ 5/2. Đã sửa (Minh duyệt 29/11): `results/T-076/mo-ta-pr17.md` thêm đoạn "Nguồn cấu hình của lần phát mới" (`ENV_<SVC>` → env-file → Secret revision; xác nhận nội dung `ENV_<SVC>`, không phải Secret đang chạy); bảng Event/Payment đủ điều kiện và mã; đích C0 dạng cũ ghi theo từng service (Ticket/Payment bị từ chối khi bật reader, Booking không kiểm hợp đồng, Event cần khóa reader cũ hợp lệ); `writer-baseline` chỉ khi `current` là snapshot cũ bật reader (937–952), không áp dụng sau merge; hệ quả: lui bằng PR revert. Mọi mã dừng CD trích trong mục đều có trong script (grep; tên `ENV_<SVC>` lấy từ workflow, `EVENT_READ_REPLICA_ENABLED` là tiền tố + `ENABLED`). `gh pr edit` → PR khớp file. STATE sửa chỉ dẫn cũ. Còn thiếu: nhóm xác nhận `ENV_<SVC>` và C0 của bốn service trên 84. | |
| R2 | **Đúng**; CHẶN nghiệm thu đủ tiêu chí 3 (phần "bản cũ còn hoàn tác được") | Hồ sơ chưa kiểm tag/cấu hình hai đích sau triển khai. Đã lấy chỉ đọc (`buoc-9/c5/dich-lui.{sh,out}`, `dich-lui-doi-chieu.json`): đủ 14 tag (`t076`, `t067`); ID trùng manifest gốc (`c5/manifest-t076.json` từ máy; `results/T-067/build/build-manifest-dem-lai.json`) 14/14; 14 file cấu hình đọc được, trỏ đúng tag và thư mục env (700, 11 file; không đọc nội dung); digest đủ của 7 container hạ tầng. Bản ghim ghi đây là điều kiện bắt đầu lui, không chứng minh hành vi sau lui; nêu rủi ro `deploy.sh` đổi dở khi thiếu tag ở giữa. Không diễn tập (đồng ý với Codex). | |
| R3 | **Đúng**; CHẶN dùng câu "không đổi" cho toàn cấu hình | LOG: 503 lúc 01:17Z → cấp quyền 01:19Z; trùng `pool_name` 01:42Z → đổi host đọc (`git diff f7f9a0b eca2064 -- test-environment/overrides/`). Đã sửa WHY-112: tiêu đề và mục "Thời điểm và trình tự" tách 4 phần — (1) lõi trước build, không đổi; (2) cấp quyền sau lỗi; (3) host `localhost` sau quan sát; (4) mở rộng Ticket/Booking khi rebase; mục hệ quả ghi lượt 001 chạy với (1)+(2), lượt 002 với (1)–(4). | |
| R4 | **Đúng**; KHÔNG CHẶN | `--clean` chỉ xóa đối tượng có trong archive; phụ thuộc có thể làm giao dịch thất bại. Đã sửa nhánh (b) của bản ghim: "các đối tượng có trong bản dump", đối tượng tạo sau dump vẫn còn, khả năng thất bại cả giao dịch, giữ cảnh báo mất dữ liệu trên bảng được phục hồi và lệch giữa các DB, đối chiếu `pg_restore -l`, dữ liệu, quyền trước khi chọn; dẫn tài liệu PostgreSQL 16. | |
| N1 | **Người làm tự tìm**; KHÔNG CHẶN PR, CHẶN dùng tin báo nhóm đã soạn | Tin báo nhóm soạn 29/11 (chat, chưa gửi được xác nhận) bảo đổi Secret trên cụm sang `PG_*`. Nguồn của lần phát mới là GitHub Secret `ENV_<SVC>` (`_deploy-service.yml:163, 230–235`); Secret trên cụm thuộc revision đang chạy. Sửa: soạn lại điểm 2 của tin báo nhóm (sửa `ENV_EVENT_SERVICE`, `ENV_TICKET_SERVICE`, `ENV_BOOKING_SERVICE`, `ENV_PAYMENT_SERVICE`); mô tả PR đã ghi đúng nguồn (R1). | |

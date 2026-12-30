# Web đợt 3 · Mỗi nhu cầu một trang

- **Tạo lúc** 2026-12-30 08:45 (UTC+07:00)
- **Lệnh** Chủ dự án 30/12 08:07 và 08:23: người tìm «xây dựng thế giới» thì gặp đúng trang nói về việc đó; tạo các phiếu thiết kế mới.

Người viết không gõ tên Lilikan. Họ gõ điều đang làm họ mất ngủ: tên của ba đời một dòng họ, một mốc thời gian không khớp, một thế giới to quá không biết bắt đầu từ đâu. Mỗi phiếu ở đợt này thiết kế **một trang đón đúng người đó**. Trang chủ vẫn là một trang riêng.

## 1. Các phiếu

| Phiếu | Người mở trang đang nghĩ gì | Hình chính |
|---|---|---|
| [P-W28](phieu/P-W28-tra-cum-tu-tim-kiem.md) | Tra cứu: người viết Việt gõ gì khi tìm (không thiết kế) | — |
| [P-W29](phieu/P-W29-xay-dung-the-gioi.md) | «Thế giới của mình to dần, mình bắt đầu lạc trong đó.» | Nơi chốn, nhiều bộ lịch |
| [P-W30](phieu/P-W30-nhan-vat-va-quan-he.md) | «Người này là gì của người kia nhỉ?» | Mạng quan hệ, gia phả |
| [P-W31](phieu/P-W31-dong-thoi-gian.md) | «Chương này xảy ra trước hay sau đêm đó?» | Mạch truyện trên trục thời gian |
| [P-W32](phieu/P-W32-ai-biet-dieu-gi.md) | «Lúc ấy cô ta đã biết chưa?» | Bảng ai biết gì |
| [P-W33](phieu/P-W33-nhung-nga-re.md) | «Nếu hôm đó nhân vật chọn khác đi thì sao?» | Cây cảnh, bản đồ phiên bản |
| [P-W34](phieu/P-W34-viet-truyen-dai.md) | «Mình đã bỏ dở ba lần rồi.» | Trang viết, danh sách Chương |
| [P-W35](phieu/P-W35-trang-chu-tu-mot-cau.md) | Mẫu trang chủ: một câu chuyện lớn dần từ một câu | Cả trang là một sơ đồ |
| [P-W36](phieu/P-W36-bo-so-do-ve-lai.md) | Bộ sơ đồ vẽ lại bằng SVG, mọi trang dùng chung | Sáu sơ đồ |

Chín phiếu độc lập, nhận song song. Một phiên chỉ làm một phiếu.

## 2. Một trang có gì

Áp cho P-W29 đến P-W34. Thứ tự và cách trình bày tùy ý chính của phiếu.

1. **Màn hình đầu:** tên Lilikan; tiêu đề riêng của trang, nói đúng điều người xem đang nghĩ; câu giới thiệu «Một không gian sáng tác biết ghi nhớ.» đứng gần tên, cỡ nhỏ hơn tiêu đề; nút «Sắp có bản thử».
2. **Một phần có ích ngay,** kể cả khi họ không bao giờ dùng Lilikan: một cách nghĩ, vài câu hỏi để tự trả lời, một mẫu ghi chép bằng giấy bút. Tự viết, không chép bài của người khác.
3. **Sơ đồ chính,** lớn, đọc được chữ, vẽ bằng SVG hoặc HTML theo màu của trang. Có đúng một chỗ người xem chạm vào được, ví dụ bấm một nhân vật thì các đường nối của người đó sáng lên. Tắt JavaScript vẫn thấy sơ đồ đầy đủ.
4. **Hôm nay Lilikan giúp được gì:** ít nhất hai điều trong «Làm được hôm nay» của [`tinh-nang.md`](tai-nguyen/tinh-nang.md), gắn với nhu cầu của trang. Sơ đồ nào thuộc phần «Đang làm» thì ghi «Đang làm» ngay cạnh, đọc được mà không cần rê chuột.
5. «Truyện nằm trên máy bạn», một đoạn ngắn.
6. Ba câu hỏi nhanh đúng nhu cầu này; hai liên kết sang trang nhu cầu khác; chân trang.

**Để người tìm kiếm gặp được:** một `h1`; `title` dưới 60 ký tự và mô tả dưới 155 ký tự, viết như lời nói; cụm từ người ta hay gõ nằm tự nhiên trong tiêu đề phần và đoạn đầu, không lặp cho nhiều. Chữ quan trọng là chữ thật, không nằm trong ảnh. Mỗi sơ đồ có một câu tả bằng lời bên dưới.

## 3. Quy tắc

- [Giọng kể](giong-ke.md) áp đủ. Ở đợt này tiêu đề riêng của trang là chữ lớn nhất, thay cho ô đầu tiên trong mục Tự kiểm; riêng P-W35 là trang chủ nên giữ nguyên ô đó.
- [README](README.md) mục 5, 6, 7 áp đủ; ô «Đủ bảy phần ở mục 3» đổi thành «đủ sáu phần ở mục 2 của tệp này». P-W35 vẫn theo bảy phần của README, P-W28 và P-W36 theo ô của phiếu.
- README mục 4 (các nếp phải tránh) áp đủ. Thêm: **không** xếp thành lưới thẻ tính năng, không để sơ đồ thành ảnh trang trí mờ phía sau chữ.
- **Hình:** [36 ảnh sơ đồ của app](tai-nguyen/anh/giao-dien/README.md) để hiểu và vẽ lại; [ảnh bàn vẽ, giấy ghi chú](tai-nguyen/anh/README.md) nếu hợp.
- **Truyện mẫu** ghi ở từng phiếu. Được thêm tên, quan hệ, mốc cho đủ sơ đồ, miễn là không trái với chữ đã có; ghi phần thêm ở `ghi-chu.md`.
- **Màu, phông:** tự chọn, nhiều nhất sáu màu, đo tương phản. Phông theo mục 4 của [y-tuong.md](y-tuong.md). Các trang sau này đứng chung một web, nên giữ đầu trang và chân trang giản dị, để phần giữa mang ý riêng.
- Trang nào dựa nhiều vào phần «Đang làm» thì thiết kế trước, **chỉ đưa lên mạng khi app có phần đó**. Chủ dự án quyết.

## 4. Nộp

Như mục 6 của README, ở `mau/<mã>/`. `ghi-chu.md` tới 500 chữ, có thêm: `title`, mô tả, năm cụm từ trang này nhắm tới, và phần nào của trang có ích cho người chưa dùng Lilikan. Thân PR có dòng «Khoảnh khắc mở đầu»: một câu tả người mở trang đang ở đâu, lúc mấy giờ, vướng gì.

## 5. Nghiệm thu thêm

- [ ] Đọc riêng màn hình đầu, người đang có đúng nỗi băn khoăn đó nhận ra trang này viết cho mình.
- [ ] Bỏ hết câu nhắc tới Lilikan, phần 2 vẫn đáng đọc.
- [ ] Sơ đồ chính đọc được ở 390 px: vẽ lại bố cục cho màn hẹp hoặc kéo ngang trong khung riêng, không thu nhỏ cả hình.
- [ ] Chỗ chạm vào dùng được bằng bàn phím và đọc được bằng trình đọc màn hình.
- [ ] Mọi điều nói về app có trong `tinh-nang.md`; phần «Đang làm» ghi rõ.
- [ ] `title`, mô tả đúng độ dài; một `h1`.
- [ ] **Người kiểm:** chủ dự án xem, chọn trang hoặc phần muốn giữ.

## 6. Prompt

**Làm một phiếu** (thay `P-W29` bằng mã phiếu):

```text
Bạn nhận phiếu P-W29 của trang web Lilikan, ứng dụng viết truyện dài trên Windows.
Mọi thứ ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Lấy main mới nhất. Không có quyền đẩy thì dừng, báo lại.
Tìm PR đang mở có mã P-W29 ở kho đó; có rồi thì dừng, báo lại. Chưa có thì mở PR nháp ngay.
Đọc trọn thiet-ke/trang-nhu-cau.md, thiet-ke/giong-ke.md, thiet-ke/README.md, phiếu thiet-ke/phieu/P-W29-*.md, rồi truyện mẫu, ảnh và tài liệu phiếu nêu.
Trước khi dựng, ghi vào PR: «Khoảnh khắc mở đầu», bố cục trong một câu, chỗ người xem chạm vào được, ba thứ sẽ không làm.
Viết chữ trước, dựng sau. Chữ có cảm xúc: bắt đầu từ một khoảnh khắc của người viết rồi mới tới Lilikan làm gì. Đừng liệt kê tính năng.
Không xem mẫu của phiếu khác.
Dựng xong phải mở bằng trình duyệt thật, chụp 1.440 và 390 px, đọc thành tiếng cả trang, tự nhìn lại như người lạ và sửa ít nhất một lượt rồi mới nộp.
Kết thúc bằng: liên kết PR, ô Nghiệm thu nào chưa đạt, câu hỏi cho TL nếu có.
```

**Duyệt,** bằng phiên khác phiên đã làm:

```text
Bạn duyệt PR của phiếu P-W29 ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Bạn không phải phiên đã làm PR này.
Đọc thiet-ke/trang-nhu-cau.md, thiet-ke/giong-ke.md, thiet-ke/README.md mục 4 đến 7, phiếu thiet-ke/phieu/P-W29-*.md, thiet-ke/tai-nguyen/tinh-nang.md.
Mở sản phẩm bằng trình duyệt thật, ngoại tuyến, ở 360, 390, 768, 1.440, 1.920 px; thử bàn phím, giảm chuyển động, tắt JavaScript. Kiểm từng ô Nghiệm thu chung, thêm và riêng của phiếu.
Đọc thành tiếng mọi câu: câu chỉ nêu tính năng thì ghi vào Nên sửa kèm lý do. Nói quá điều app làm được, hoặc thiếu chữ «Đang làm», là lỗi Chặn.
Không sửa mã, không gộp. Đăng một Review: dòng đầu «Đạt» hoặc «Cần sửa» kèm commit đủ 40 ký tự, rồi mục Chặn, Nên sửa, mỗi mục có cách tái hiện.
Đẹp hay xấu để chủ dự án chọn.
```

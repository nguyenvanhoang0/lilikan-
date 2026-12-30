# Web đợt 2 · Tám mẫu trang chủ theo thể loại

- **Tạo lúc** 2026-12-29 10:20 (UTC+07:00)
- **Lệnh** Chủ dự án 29/12 10:13: làm vòng hai, thiết kế theo nhiều thể loại truyện, đặt ở kho này thay cho kho app.

Đợt 1 có ba mẫu (P-W02, P-W03, P-W04) ở kho Lilikan. Ba mẫu ấy sạch và dễ đọc nhưng gần giống nhau. Đợt này mỗi mẫu là **thế giới của một thể loại**: người viết thể loại đó mở trang ra là thấy mình.

Mọi thứ của đợt 2 nằm trong thư mục `thiet-ke/` này: phiếu, tài nguyên, tài liệu, mẫu nộp. Không cần mở kho app.

## 1. Các phiếu

| Phiếu | Thể loại | Ý chính | Truyện mẫu |
|---|---|---|---|
| [P-W14](phieu/P-W14-ky-ao.md) | Kỳ ảo | Tấm bản đồ có con đường chạy suốt trang | «Người giữ lửa Hạ Đăng» |
| [P-W15](phieu/P-W15-co-tich.md) | Cổ tích | Sách cắt giấy nhiều lớp | «Nàng Út và cái gáo dừa» |
| [P-W16](phieu/P-W16-chien-tranh.md) | Chiến tranh | Chồng thư xếp theo ngày | «Thư qua ngã ba Cây Thị» |
| [P-W17](phieu/P-W17-trinh-tham.md) | Trinh thám | Hồ sơ vụ án và bốn mươi mốt chiếc đồng hồ | «Chiếc đồng hồ chạy sớm» |
| [P-W18](phieu/P-W18-tinh-cam.md) | Tình cảm | Hai giọng kể, hai cột chạm nhau | «Hai ô cửa sổ» |
| [P-W19](phieu/P-W19-vien-tuong.md) | Khoa học viễn tưởng | Nhật ký trực trạm trên một quỹ đạo | «Trạm Mù U gọi về» |
| [P-W20](phieu/P-W20-kinh-di.md) | Kinh dị | Mặt bằng ngôi nhà, đếm cửa | «Nhà chín cửa» |
| [P-W21](phieu/P-W21-kiem-hiep.md) | Kiếm hiệp | Một nét đao vạch chéo trang | «Đao gãy qua sông» |

**Thêm sáu phiếu ý tưởng, P-W22 đến P-W27** (29/12 23:05): người làm đọc tài liệu của Lilikan rồi tự chọn ý. Cách làm, danh sách và prompt ở [y-tuong.md](y-tuong.md); tài liệu chép sẵn ở [`tai-lieu/`](tai-lieu/README.md).

**Đợt 3, P-W28 đến P-W36** (30/12 08:45): mỗi nhu cầu tìm kiếm một trang, thêm một mẫu trang chủ và bộ sơ đồ vẽ lại. Cách làm, danh sách và prompt ở [trang-nhu-cau.md](trang-nhu-cau.md).

**Đợt 4, P-W37 đến P-W49** (30/12 10:21) đứng riêng ở [`khong-khi/`](../khong-khi/README.md), có quy tắc của chính nó.

Tám phiếu độc lập, nhận song song. **Một phiên chỉ làm một phiếu** và không xem mẫu của phiếu khác, kể cả ba mẫu đợt 1, để tám bản không kéo về giống nhau.

## 2. Tài nguyên

| Tệp | Dùng khi |
|---|---|
| `tai-nguyen/xem-truoc.html` | Xem nhanh màu và phông của cả tám |
| `tai-nguyen/mau/<thể loại>.css` | Bảy biến màu và phông tiêu đề. Dán nguyên |
| `tai-nguyen/phong-nhung/chung.css` | Be Vietnam Pro 400, 600 và Source Serif 4, khoảng 180 KB. Dán nguyên |
| `tai-nguyen/phong-nhung/<thể loại>.css` | Phông tiêu đề, 20 đến 80 KB. Dán nguyên |
| `tai-nguyen/truyen/<thể loại>.md` | Chữ của truyện, câu mồi, ví dụ tìm, ví dụ ý tưởng |
| `tai-nguyen/tinh-nang.md` | Được nói gì, không được nói gì về app |
| `tai-nguyen/mau-sac-app.css` | Màu năm chủ đề của app, chỉ dùng trong phần «Chọn màu trang viết» |
| `tai-nguyen/logo/` | Dấu Lilikan |
| [`tai-nguyen/anh/giao-dien/`](tai-nguyen/anh/giao-dien/README.md) | 36 ảnh sơ đồ và màn hình trong thiết kế của app: mạng quan hệ, gia phả, Timeline, lịch, «ai biết gì», cây cảnh. Đọc dòng «Trên app» trước khi dùng |
| [`tai-nguyen/anh/bo-cong-cu/`](tai-nguyen/anh/bo-cong-cu/README.md) | Mười ba gói theo thể loại của app: mỗi thể loại Lilikan mở công cụ nào, kèm ảnh. Đọc trước khi chọn nội dung của trang |
| [`tai-nguyen/anh/`](tai-nguyen/anh/README.md) | Bàn vẽ, giấy ghi chú, tĩnh vật |

- **Màu:** `--nen` nền trang, `--giay` nền phần nổi, `--chu`, `--chu-phu`, `--nhan` (nút, chỗ quan trọng), `--chu-tren-nhan`, `--nhan-hai`. Được thêm tối đa **hai** màu cho hình vẽ, ghi ở `ghi-chu.md`. Trang chỉ có một bảng màu, không theo chế độ sáng tối của máy.
- **Phông:** tiêu đề dùng phông của thể loại, đoạn truyện dùng Source Serif 4, còn lại Be Vietnam Pro. Phông tiêu đề chỉ có một độ đậm, không ép đậm hay nghiêng giả. Tất cả theo SIL OFL 1.1, giấy phép ở `tai-nguyen/phong/`.
- **Logo:** `logo-sang.svg` trên nền sáng, `logo-toi.svg` ở Kỳ ảo, Khoa học viễn tưởng, Kinh dị. Từ trên 24 px; không đổi màu, không vẽ lại theo thể loại.

Tương phản đã đo, chữ thường cần từ 4,5:

| Thể loại | Chữ / nền | Chữ / giấy | Chữ phụ / nền | Chữ phụ / giấy | Nhấn / nền | Nhấn / giấy | Chữ trên nhấn | Nhấn hai / nền | Nhấn hai / giấy |
|---|---|---|---|---|---|---|---|---|---|
| Kỳ ảo | 10,6 | 9,2 | 7,6 | 6,7 | 7,0 | 6,1 | 7,7 | 5,9 | 5,2 |
| Cổ tích | 11,3 | 14,1 | 6,8 | 8,4 | 4,9 | 6,1 | 6,4 | 6,6 | 8,2 |
| Chiến tranh | 8,4 | 10,9 | 5,3 | 6,9 | 4,8 | 6,2 | 8,4 | 5,1 | 6,6 |
| Trinh thám | 15,3 | 18,5 | 6,7 | 8,1 | 15,3 | 18,5 | 14,2 | 6,7 | 8,1 |
| Tình cảm | 10,8 | 13,1 | 5,8 | 7,0 | 5,1 | 6,3 | 6,5 | 6,0 | 7,3 |
| Khoa học viễn tưởng | 15,0 | 13,0 | 8,6 | 7,5 | 13,8 | 11,9 | 13,8 | 8,4 | 7,2 |
| Kinh dị | 14,0 | 12,5 | 7,5 | 6,7 | 11,3 | 10,2 | 11,1 | 9,3 | 8,3 |
| Kiếm hiệp | 12,5 | 15,4 | 6,2 | 7,6 | 5,6 | 6,9 | 7,5 | 6,2 | 7,7 |

## 3. Phần phải có

Thứ tự và cách trình bày tùy ý chính của phiếu, miễn là đủ:

1. Tên Lilikan, câu giới thiệu **«Một không gian sáng tác biết ghi nhớ.»** và nút «Sắp có bản thử». Cả ba thấy ngay khi mở, ở cả 1.440 và 390 px.
2. Một câu nói rõ đây là ứng dụng viết truyện dài trên Windows. Thể loại chỉ là không khí: viết thể loại nào cũng dùng được.
3. Ít nhất ba tính năng, có hình minh họa bằng HTML và CSS theo giao diện thật, dùng chữ của truyện mẫu.
4. «Chọn màu trang viết»: năm chủ đề của app trên cùng một đoạn văn, đổi được, nằm gọn trong một khung.
5. Ô gõ thử, vẽ tĩnh, ghi là minh họa.
6. «Truyện nằm trên máy bạn».
7. Hỏi nhanh, ba đến năm câu; chân trang.

## 4. Khác đợt 1 ở đâu

- **Không lặp lại** các nếp của đợt 1: chữ bên trái và tranh bên phải, dòng nhãn nhỏ viết hoa có gạch ngang phía trên tiêu đề, các dải ngang đều nhau, thẻ bo góc có bóng đổ, cảnh sông nước có mặt trời và hàng dừa.
- Bố cục phải đến từ ý chính. Bỏ hình đi mà trang thành một trang giới thiệu thường thì chưa đạt.
- Một chỗ thật táo bạo, phần còn lại lặng. Đừng rải trang trí khắp nơi.
- Chữ của trang viết theo [giọng kể](giong-ke.md): có cảm xúc, có cảnh, không phải bản liệt kê tính năng. Riêng nút bấm, nhãn và hướng dẫn vẫn rõ ràng, không nhại giọng thể loại.

## 5. Quy tắc giữ nguyên

- Chỉ nói điều có trong `tinh-nang.md`. Không số liệu, lời khen, giải thưởng khi chưa có thật; không hứa ngày; không so với sản phẩm khác.
- Hình do người làm phiếu tự vẽ, tự tạo cho phiếu này, hoặc lấy trong `tai-nguyen/anh/`; ghi cách làm, tên ảnh ở `ghi-chu.md`. Không dùng nhân vật, tranh, bìa sách, phim, trò chơi có thật; không vẽ theo phong cách của một tác giả cụ thể.
- Không gọi mạng, không thư viện ngoài. JavaScript dưới 20 KB, viết tay.
- Nhiều nhất một chuyển động tự chạy, dưới 1,5 giây, chạy một lần. Khách bật giảm chuyển động thì không có. Tắt JavaScript vẫn đọc đủ.
- Không cuộn cưỡng ép, video hay tiếng tự phát, nền hạt bay, con trỏ tùy biến.
- Kho này công khai: không đưa khóa, mã truy cập, địa chỉ riêng vào.

## 6. Nhận và nộp

1. Tìm PR đang mở có mã phiếu ở kho này. Có rồi thì dừng, báo lại.
2. Mở PR nháp **trước khi làm**: nhánh `lam/<mã>-<thể loại>`, tiêu đề `<mã> · <tên phiếu>`, thân PR ghi tài khoản và kế hoạch 5 đến 10 dòng, gồm một câu tả bố cục.
3. Nộp trong `thiet-ke/mau/<mã>/`, không chạm chỗ khác:
   - `index.html` tự chứa, mở trực tiếp được, dưới 1,2 MB;
   - `ghi-chu.md` dưới 300 chữ: ý, màu thêm, cách làm hình, chỗ khó khi dựng thật;
   - ảnh trọn trang `1440.png`, `390.png` và màn hình đầu `dau-1440.png`, `dau-390.png`.
4. Tự kiểm theo mục 7, điền Bàn giao ở thân PR, bỏ nháp, bình luận «Xin duyệt · commit <mã>».

Phiếu không nói rõ thì chọn cách hẹp nhất, ghi vào Câu hỏi cho TL rồi làm tiếp. Không tự gộp, không sửa phiếu.

## 7. Nghiệm thu chung

- [ ] Mở `index.html` bằng trình duyệt thật, ngoại tuyến: không lỗi ở bảng điều khiển, không gọi mạng.
- [ ] 360, 390, 768, 1.440, 1.920 px: không cuộn ngang, chữ không đè hình.
- [ ] Ở 1.440 × 900 và 390 × 844: tên, câu giới thiệu, nút thấy ngay, không bị cắt.
- [ ] Đủ bảy phần ở mục 3.
- [ ] Chữ đạt các ô ở mục 6 của [giọng kể](giong-ke.md).
- [ ] Mọi chữ tương phản từ 4,5:1, kể cả chữ nằm trên hình; đích bấm từ 44 px trên điện thoại; dùng được bằng bàn phím, thấy rõ chỗ đang chọn.
- [ ] Tiêu đề có dấu chồng (ẫ, ổ, ữ) không bị cắt ở dòng đầu hay đè dòng trên.
- [ ] Giảm chuyển động thì đứng yên; tắt JavaScript vẫn đọc đủ.
- [ ] Ảnh nộp chụp từ đúng commit xin duyệt.
- [ ] **Người kiểm:** chủ dự án xem trên máy và điện thoại, chọn mẫu hoặc phần muốn giữ.

## 8. Prompt

**Làm một phiếu** (thay `P-W14` bằng mã phiếu):

```text
Bạn nhận phiếu P-W14 của trang web Lilikan, ứng dụng viết truyện dài trên Windows.
Mọi thứ ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Lấy main mới nhất. Không có quyền đẩy thì dừng, báo lại.
Đọc trọn thiet-ke/README.md và thiet-ke/giong-ke.md, rồi phiếu thiet-ke/phieu/P-W14-*.md, truyện mẫu và tài nguyên phiếu nêu. Mở thiet-ke/tai-nguyen/xem-truoc.html để thấy màu và phông, xem ảnh sơ đồ ở thiet-ke/tai-nguyen/anh/giao-dien/.
Viết chữ có cảm xúc: bắt đầu từ một khoảnh khắc của người viết rồi mới tới Lilikan làm gì. Đừng liệt kê tính năng.
Không xem mẫu của phiếu khác, kể cả đợt 1.
Trước khi viết mã, ghi vào PR nháp: bố cục trong một câu, chỗ táo bạo duy nhất, và ba thứ sẽ không làm. Sau đó mới dựng.
Dựng xong phải mở bằng trình duyệt thật, chụp 1.440 và 390 px, tự nhìn lại ảnh như người lạ và sửa ít nhất một lượt rồi mới nộp.
Làm trọn phiếu trong phiên này theo mục 6, 7 của README.
Kết thúc bằng: liên kết PR, ô Nghiệm thu nào chưa đạt, câu hỏi cho TL nếu có.
```

**Duyệt một mẫu,** bằng phiên khác phiên đã làm:

```text
Bạn duyệt PR của phiếu P-W14 ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Bạn không phải phiên đã làm PR này.
Đọc thiet-ke/README.md, thiet-ke/giong-ke.md và phiếu thiet-ke/phieu/P-W14-*.md.
Mở index.html bằng trình duyệt thật, ngoại tuyến, ở 360, 390, 768, 1.440, 1.920 px; thử bàn phím, giảm chuyển động, tắt JavaScript. Kiểm từng ô Nghiệm thu chung và riêng, đối chiếu mọi câu nói về app với tai-nguyen/tinh-nang.md.
Không sửa mã, không gộp. Đăng một Review: dòng đầu «Đạt» hoặc «Cần sửa» kèm commit, rồi mục Chặn, Nên sửa, mỗi mục có cách tái hiện.
Đọc thành tiếng mọi câu trên trang: câu nào chỉ nêu tính năng, thay tên app khác vào vẫn đúng, thì ghi vào Nên sửa kèm lý do. Đẹp hay xấu để chủ dự án chọn. Riêng việc lặp lại nếp đợt 1 (mục 4) hoặc bố cục không theo ý chính của phiếu thì là lỗi Chặn.
```

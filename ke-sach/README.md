# Web đợt 5 · Kệ sách

- **Tạo lúc** 2026-12-30 15:20 (UTC+07:00)
- **Lệnh** Chủ dự án 30/12 15:03 và 15:04: web đang đúng hướng, nhưng nhiều màn dùng ảnh trông quá AI (P-W37, 38, 39, 41, 44, 45, 49). Trang chính là Lilikan với những giá sách; bấm một cuốn, hoặc vào bằng từ khóa tương ứng, thì tới trang thể loại. Các mẫu đẹp, dùng làm tham khảo về **hình**, nội dung chưa đúng: P-W02, 15, 18, 23, 24. Mẫu P-W46 cũng rất ổn.

**Đang mở là [đợt 7 «Mảng màu»](dot-7.md),** phiếu P-W77 đến P-W93. Đợt đó cho dùng ảnh AI có giới hạn và thay mục 1, 2, 4, 7, 9, 10 dưới đây.

**Đợt 6, phiếu P-W63 đến P-W76, dùng chung quy tắc ở đây;** phần thêm ở [dot-6.md](dot-6.md).

**Đợt này đứng riêng.** Quy tắc ở tệp này và ở phiếu. Nội dung vẫn theo tinh thần đợt 4: không khí và công cụ, không dẫn vào một câu chuyện hay một cách làm.

## 1. Điều đổi so với đợt 4: hình

Đã mở mã các mẫu để xem vì sao. Sáu mẫu được khen đều **vẽ bằng nét SVG**: mảng phẳng, ít màu, hình dáng rõ. Các mẫu bị chê gần như đều dùng **ảnh do máy tạo**, hoặc cảnh dựng bằng mã cho giống ảnh. Đổi câu lệnh tạo ảnh không sửa được; phải đổi cách làm.

| Làm thế này | Không làm thế này |
|---|---|
| ![](tham-khao/P-W15-co-tich.webp) | ![](tham-khao/khong-lam-the-nay.webp) |

**Bắt buộc:**

- **Mọi hình là SVG tự vẽ,** nhúng trong trang. Không ảnh tạo bằng AI, không ảnh chụp, không ảnh điểm (PNG, JPEG, WebP), không cảnh dựng bằng Canvas hay WebGL.
- **Mảng phẳng, mép rõ.** Mỗi hình một màu. Bóng đổ mỏng, cứng ở mép như giấy cắt thì được; không chuyển sắc trên vật, không làm nhòe, không quầng sáng, không hạt bụi, không sương.
- **Nhiều nhất sáu màu một trang,** tính cả chữ và nền: năm màu ở phiếu và một màu tự chọn. Riêng P-W59 giữ màu của mẫu.
- **Một kiểu nét cho cả trang:** cùng độ dày, cùng kiểu đầu nét, cùng độ bo góc. Hình to và hình nhỏ do cùng một tay vẽ.
- **Vẽ ít mà đúng.** Một hình lớn có ý hơn mười chi tiết vụn. Lá, cửa sổ, ngói, sóng được lặp, nhưng đổi nhịp để không đều tăm tắp.

**Các dấu làm người xem nghĩ ngay là ảnh AI, tránh hết:** trăng hay mặt trời khổng lồ sau một công trình; lâu đài, đảo bay, thác; vàng kim phát sáng trên nền tối; dải sáng uốn lượn; núi xếp lớp mờ dần trong sương; nắng xiên qua cửa sổ, rèm bay; khung hoa văn bốn góc; sao bốn cánh rải khắp nơi.

**Phép thử:** đổi cả trang thành hai màu đen trắng. Hình còn đọc ra ngay thì đạt; thành một đám xám thì vẽ lại.

## 2. Tham khảo

| Mẫu | Học ở đó | Đừng lấy |
|---|---|---|
| [P-W02 · Kệ sách](tham-khao/P-W02-ke-sach.webp) | Cuốn sách là hình khối đơn giản, mỗi gáy một biểu tượng; dấu lili thành kệ | Nội dung các phần dưới |
| [P-W15 · Cổ tích](tham-khao/P-W15-co-tich.webp) | Cắt giấy nhiều lớp, màu mạnh mà vẫn ấm; mỗi phần đổi nền bằng một đường cong | Truyện Nàng Út |
| [P-W18 · Hai ô cửa](tham-khao/P-W18-hai-o-cua.webp) | Bóng người, cửa sổ, phố xa chỉ bằng bốn màu; bố cục hai nửa kể được quan hệ | Hai nhân vật có tên |
| [P-W23 · Cánh phượng](tham-khao/P-W23-canh-phuong.webp) | Vẽ kỹ một loài hoa rồi để nó tràn mép trang; chữ ở giữa vẫn thoáng | Chuyện cuốn sổ |
| [P-W24 · Đàn én](tham-khao/P-W24-dan-en.webp) | Một đường chỉ nối cả trang; vật bay ra ngoài khung | Trò chọn màu chỉ |
| [P-W46 · Đồng nhân](tham-khao/P-W46-dong-nhan.webp) | Sơ đồ công cụ và tranh là một; có chỗ kéo được | — |

Sáu mẫu này khác hẳn nhau. Các trang của đợt này cũng vậy: chung một cách làm hình, **không** chung một bức tranh. Đừng để trang nào cũng có hoa lá hai bên và chữ ở giữa.

## 3. Cả trang web

**Trang chủ là kệ sách, mỗi cuốn là một trang thể loại.** Có hai đường vào:

- vào trang chủ, bấm một cuốn;
- tìm «viết truyện tiên hiệp» trên mạng, vào **thẳng** trang Tiên hiệp. Người này chưa thấy trang chủ, nên trang thể loại phải tự nói được nó là gì, và có lối ra kệ.

| Cuốn | Địa chỉ | Màu gáy | Phiếu |
|---|---|---|---|
| Kỳ ảo | `/viet-truyen-ky-ao/` | `#1F2A5A` chàm | [P-W52](phieu/P-W52-ky-ao.md) |
| Khoa học viễn tưởng | `/viet-truyen-khoa-hoc-vien-tuong/` | `#2A9D8F` lam ngọc | [P-W53](phieu/P-W53-vien-tuong.md) |
| Tiên hiệp | `/viet-truyen-tien-hiep/` | `#1D5B4F` lục thẫm | [P-W54](phieu/P-W54-tien-hiep.md) |
| Trinh thám | `/viet-truyen-trinh-tham/` | `#F5C636` vàng | [P-W55](phieu/P-W55-trinh-tham.md) |
| Ngôn tình | `/viet-truyen-ngon-tinh/` | `#8C1C4A` mận | [P-W56](phieu/P-W56-ngon-tinh.md) |
| LitRPG | `/viet-truyen-litrpg/` | `#4BD0A0` bạc hà | [P-W57](phieu/P-W57-litrpg.md) |
| Lịch sử | `/viet-truyen-lich-su/` | `#7A1E1E` nâu đỏ | [P-W58](phieu/P-W58-lich-su.md) |
| Đồng nhân | `/viet-truyen-dong-nhan/` | `#B9B4F5` tím nhạt | [P-W59](phieu/P-W59-dong-nhan.md) |
| Đời thường | `/viet-truyen-doi-thuong/` | `#FF8A4C` cam | [P-W60](phieu/P-W60-doi-thuong.md) |
| Đăng từng kỳ | `/viet-truyen-dang-ky/` | `#23408E` xanh lam | [P-W61](phieu/P-W61-dang-ky.md) |
| Nhiều Quyển | `/viet-truyen-dai-nhieu-quyen/` | `#F4EAD5` giấy | [P-W62](phieu/P-W62-nhieu-quyen.md) |

Hai phiếu trang chủ để chọn một: [P-W50 · Bức tường sách](phieu/P-W50-trang-chu-buc-tuong-sach.md), [P-W51 · Một hàng gáy](phieu/P-W51-trang-chu-mot-hang-gay.md).

Mười ba phiếu độc lập, nhận song song. Một phiên chỉ làm một phiếu, không xem mẫu đợt 5 của phiếu khác.

## 4. Phần chung của mọi trang thể loại

Để mười một trang do mười một phiên vẽ vẫn là một trang web:

1. **Đầu trang:** dấu lili và chữ Lilikan ở trái, dẫn về trang chủ; «Một không gian sáng tác biết ghi nhớ.» cỡ nhỏ cạnh tên; nút «Sắp có bản thử» ở phải. Cao 72 px ở màn rộng, 60 px ở màn hẹp. Không menu.
2. **Cuốn sách của trang** có mặt ở màn hình đầu: đang mở, đang đứng, hay làm khung cho cả cảnh, tùy phiếu. Vẽ đủ **gáy** (tỉ lệ 1 : 4) và **bìa** (tỉ lệ 3 : 4), tách thành hai `<symbol>` tên `gay` và `bia`, để trang chủ lấy dùng.
3. **Dải kệ cuối trang,** ngay trên chân trang: một tầng kệ thấp với các cuốn còn lại, cuốn của trang này để trống chỗ. Mẫu dùng gáy trơn đúng màu ở mục 3 kèm tên; hình ở gáy ghép sau. Mỗi cuốn là một liên kết.
4. **Chân trang:** dấu lili, và «Viết không cần mạng. Truyện nằm trên máy bạn.»

Phần giữa tự do theo phiếu.

## 5. Nội dung và chữ

- Màn hình đầu: `h1` theo phiếu; «Công cụ viết truyện dài trên Windows»; nút bản thử.
- Ba hoặc bốn điều Lilikan làm được, điều dẫn đầu lớn hơn hẳn. **Sơ đồ là một phần của tranh,** cùng nét, cùng màu; chữ trong sơ đồ là chữ thật.
- Cả trang dưới **220 chữ,** không tính nhãn trong sơ đồ và dải kệ.
- Không nhân vật có tên riêng, cốt truyện, đoạn trích, lời thoại; không gán nỗi lo hay câu hỏi cho người viết; không mẹo viết; không Hỏi nhanh.
- Nói việc công cụ làm bằng lời thường. Không dùng tên kỹ thuật («Mệnh đề», «Dữ kiện theo mốc», «Canon»).
- **Nói thật:** điều app chưa có thì ghi «Đang làm» ngay cạnh. Tra ở [bộ công cụ theo thể loại, mục 2](../thiet-ke/tai-nguyen/anh/bo-cong-cu/README.md). Không nói ngày ra mắt, giá, số người dùng, máy khác ngoài Windows, app viết hộ.

## 6. Để người tìm kiếm gặp được

- Một `h1` đúng như phiếu. `title` như phiếu, dưới 60 ký tự. Mô tả dưới 155 ký tự, viết như lời nói, có tên thể loại.
- Tên thể loại và điều dẫn đầu là chữ thật trong trang, không nằm trong hình. Mỗi hình lớn có `<title>` tả bằng một câu.
- Cách người ta hay gõ, tra ở phiếu [P-W28](../thiet-ke/phieu/P-W28-tra-cum-tu-tim-kiem.md) và [PR #27](https://github.com/nguyenvanhoang0/lilikan-/pull/27). Dùng tự nhiên, không lặp cho nhiều.

## 7. Kỹ thuật và cách nộp

- `index.html` tự chứa, mở trực tiếp được, dưới **600 KB** kể cả phông. Không gọi mạng, không thư viện. JavaScript viết tay, dưới 20 KB.
- Phông chọn trong [`tai-nguyen/phong/`](../thiet-ke/tai-nguyen/phong/) hoặc phông SIL OFL đủ dấu tiếng Việt kèm giấy phép, cắt chỉ còn ký tự cần. Logo ở [`tai-nguyen/logo/`](../thiet-ke/tai-nguyen/logo/), không vẽ lại.
- Nhiều nhất một chuyển động tự chạy, dưới 1,2 giây, một lần. Giảm chuyển động thì đứng yên; tắt JavaScript vẫn đủ.
- Nộp ở `ke-sach/mau/<mã>/`: `index.html`; `ghi-chu.md` dưới 300 chữ (ý của hình trong một câu, sáu màu và số tương phản, cách vẽ, chỗ khó khi dựng thật); ảnh `1440.png`, `390.png`, `dau-1440.png`, `dau-390.png`, `hai-mau.png` (phép thử ở mục 1).
- **Nhận phiếu:** tìm PR đang mở có mã phiếu ở kho này, có rồi thì dừng. Chưa có thì mở PR nháp ngay: nhánh `lam/<mã>-<tên ngắn>`, tiêu đề `<mã> · <tên phiếu>`. Xong thì bỏ nháp, bình luận «Xin duyệt · commit <mã đủ>». Không tự gộp, không sửa phiếu.

## 8. Cách vẽ cho ra hình

Thứ tự này giúp tránh hình vụn và hình giống khuôn:

1. Phác ba bố cục khác hẳn nhau, mỗi cái **chỉ gồm năm đến tám hình khối lớn** hai màu. Chụp lại, chọn một, ghi lý do vào PR.
2. Tô sáu màu vào khối. Chưa đẹp ở bước này thì thêm chi tiết cũng không cứu được.
3. Mới thêm chi tiết, từ to tới nhỏ, dừng khi hình đã đủ. Chi tiết nào bỏ đi không ai nhận ra thì bỏ.
4. Đặt chữ thật vào từ bước 1, không vẽ xong rồi mới tìm chỗ cho chữ.
5. Mở ở 390 px: **sắp lại** các khối cho màn hẹp, không thu nhỏ bức tranh.

Người, chim, vật khó vẽ thì đơn giản thành bóng hoặc hình ghép; đừng cố tả thật.

## 9. Nghiệm thu chung

- [ ] Không có `<img>` trỏ ảnh điểm, không `data:image/png`, `jpeg`, `webp`, không `<canvas>`; không `blur`, không quầng sáng. Dán lệnh đã dùng để kiểm vào PR.
- [ ] Đếm được nhiều nhất sáu màu (không tính độ trong và dải kệ). Có `hai-mau.png`, hình còn đọc ra ngay.
- [ ] Không rơi vào dấu nào ở danh sách cuối mục 1.
- [ ] **Thử mười giây:** đưa màn hình đầu cho một phiên khác chưa đọc phiếu. Họ nói được: thể loại gì, đây là công cụ viết truyện, và nó làm được điều gì. Chép câu trả lời vào PR.
- [ ] Đủ bốn phần chung ở mục 4 (phiếu trang chủ: theo phiếu).
- [ ] Dưới 220 chữ; không tên riêng nhân vật, câu trích, câu hỏi gán cho người viết, mẹo viết.
- [ ] Mọi điều nói về app đúng bảng tra; chỗ đang làm có ghi.
- [ ] `h1`, `title`, mô tả đúng mục 6.
- [ ] 360, 390, 768, 1.440, 1.920 px: không cuộn ngang ngoài ý muốn, chữ không đè hình, sơ đồ đọc được.
- [ ] Tương phản chữ từ 4,5 : 1; dùng được bằng bàn phím; dấu tiếng Việt không bị cắt.
- [ ] Không lỗi ở bảng điều khiển, không gọi mạng; giảm chuyển động và tắt JavaScript đều ổn.
- [ ] **Người kiểm:** chủ dự án xem trên máy và điện thoại, chọn trang hoặc phần muốn giữ.

## 10. Prompt

**Làm một phiếu** (thay `P-W54`):

```text
Bạn nhận phiếu P-W54 của trang web Lilikan, công cụ viết truyện dài trên Windows.
Mọi thứ ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Lấy main mới nhất. Không có quyền đẩy thì dừng, báo lại.
Tìm PR đang mở có mã P-W54 ở kho đó; có rồi thì dừng, báo lại. Chưa có thì mở PR nháp ngay.
Đọc trọn ke-sach/README.md và phiếu ke-sach/phieu/P-W54-*.md. Mở xem đủ sáu ảnh trong ke-sach/tham-khao/ và mẫu đợt 4 phiếu dẫn. Không xem mẫu đợt 5 của phiếu khác.
TUYỆT ĐỐI không dùng công cụ tạo ảnh. Mọi hình là SVG do bạn viết: mảng phẳng, mép rõ, nhiều nhất sáu màu.
Làm đúng thứ tự ở mục 8: ba phác thảo chỉ gồm khối lớn hai màu, chụp lại, chọn một, ghi lý do vào PR; rồi tô màu; rồi mới thêm chi tiết.
Sau mỗi bước mở bằng trình duyệt thật, chụp 1.440 và 390 px, tự nhìn lại như người lạ. Sửa ít nhất ba lượt rồi mới nộp.
Không kể chuyện, không đặt tên nhân vật, không nêu nỗi lo của người viết, không dạy cách làm.
Kết thúc bằng: liên kết PR, ý của hình trong một câu, ô Nghiệm thu nào chưa đạt, câu hỏi cho TL nếu có.
```

**Duyệt,** bằng phiên khác phiên đã làm:

```text
Bạn duyệt PR của phiếu P-W54 ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Bạn không phải phiên đã làm PR này.
TRƯỚC KHI đọc phiếu: mở index.html bằng trình duyệt thật ở 1.440 px, nhìn màn hình đầu mười giây, ghi lại: thể loại gì, đây là thứ gì, nó làm được gì, và hình này trông như người vẽ hay máy tạo, vì sao.
Rồi mới đọc ke-sach/README.md và phiếu ke-sach/phieu/P-W54-*.md, mở sáu ảnh trong ke-sach/tham-khao/ để so. Kiểm từng ô Nghiệm thu ở 360, 390, 768, 1.440, 1.920 px; thử bàn phím, giảm chuyển động, tắt JavaScript.
Lỗi Chặn: có ảnh điểm hay ảnh tạo bằng AI; quá sáu màu; rơi vào một dấu ở cuối mục 1; phép thử hai màu không đọc ra hình; thiếu phần chung ở mục 4; có nhân vật tên riêng, cốt truyện, nỗi lo hay mẹo viết; nói quá điều app làm được hoặc thiếu «Đang làm».
Không sửa mã, không gộp. Đăng một Review: dòng đầu «Đạt» hoặc «Cần sửa» kèm commit đủ 40 ký tự; điều đã ghi lúc đầu; rồi mục Chặn, Nên sửa, mỗi mục có cách tái hiện.
Đẹp hay xấu để chủ dự án chọn.
```

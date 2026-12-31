# P-W55 · Trang thể loại · Trinh thám

**Ý của hình:** nhìn qua lỗ khóa thấy một bóng người đứng trong vệt sáng cửa chớp, rồi chính những lá chớp ấy thành bảng ai biết gì: lá đen là biết, lá đỏ nghiêng là tin sai, chỗ hở là chưa biết.

## Sáu màu

| Màu | Dùng cho | Tương phản |
|---|---|---|
| `#F5C636` vàng bìa | nền trang, chỗ hở | chữ đen trên vàng 11,18 : 1 |
| `#16161A` đen | chữ, lỗ khóa, lá «Biết» | — |
| `#C8203A` đỏ, đậm hơn phiếu | lá «Tin sai», «Lộ sớm», băng mũ | chữ giấy trên đỏ 5,01 : 1 |
| `#F7F1E3` giấy | vệt sáng, dải lá chớp | chữ đen trên giấy 16,02 : 1 |
| `#435363` xám lam, đậm hơn phiếu | hàng «Độc giả», nơi chốn, lời đáp | chữ giấy trên xám 7,02 : 1 |

Màu thứ sáu không dùng. Dải kệ giữ màu gáy ở README, chữ thấp nhất 5,43 : 1.

## Cách vẽ

Mọi hình là SVG viết tay, mảng phẳng, góc vuông, một nét 3 px. Bóng người là một đường `path`; vệt sáng là các hình bình hành cắt theo bóng bằng `clipPath`. Lá «Tin sai» dùng `pattern` sọc xiên nên bản hai màu vẫn tách khỏi lá «Biết». Gáy và bìa là hai `symbol` tên `gay` (1 : 4) và `bia` (3 : 4).

Bảng là lưới CSS, chữ thật. Chọn cảnh bằng sáu nút radio, không JavaScript. Không có chuyển động tự chạy.

Phông Big Shoulders Stencil Display (tiêu đề) và Be Vietnam Pro, cắt còn ký tự dùng trên trang. Tệp 66 KB.

## Chỗ khó khi dựng thật

- Dấu lili dùng đúng hình trong kho nhưng đổi sang đen và đỏ của trang để không vượt sáu màu.
- Chữ «TRINH THÁM» trong hai `symbol` cần phông tiêu đề; trang chủ lấy dùng phải nhúng phông này hoặc đổi chữ thành nét.
- Bảng thật có nhiều người và nhiều cảnh hơn sáu cột; ở màn hẹp cần cuộn ngang trong bảng.
- Nút bản thử trỏ `/tai-lilikan/`, dải kệ mới có mười cuốn của đợt 5.
- Ảnh `1440.png`, `390.png` chụp ở mật độ 2.

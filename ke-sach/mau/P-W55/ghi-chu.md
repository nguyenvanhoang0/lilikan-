# P-W55 · Trang thể loại · Trinh thám

**Ý của hình:** nhìn qua lỗ khóa thấy một bóng người đứng trong vệt sáng cửa chớp, rồi chính những lá chớp ấy thành bảng ai biết gì: lá đen là biết, lá đỏ nghiêng là tin sai, chỗ hở là chưa biết.

## Màu

| Màu | Dùng cho | Tương phản chữ |
|---|---|---|
| `#F5C636` vàng | nền, chỗ hở | đen trên vàng 11,18 |
| `#16161A` đen | chữ, lỗ khóa, «Biết» | — |
| `#C8203A` đỏ, đậm hơn phiếu | «Tin sai», «Lộ sớm» | giấy trên đỏ 5,01 |
| `#F7F1E3` giấy | vệt sáng, lá chớp | đen trên giấy 16,02 |
| `#435363` xám lam, đậm hơn phiếu | «Độc giả», nơi chốn | giấy trên xám 7,02 |

Không dùng màu thứ sáu. Chữ trên dải kệ thấp nhất 5,43.

## Cách vẽ

SVG viết tay, mảng phẳng, góc vuông, một nét 3 px. Bóng người là một `path`; vệt sáng là hình bình hành, cắt theo bóng bằng `clipPath`. «Tin sai» dùng `pattern` sọc xiên nên bản hai màu vẫn tách khỏi «Biết». Gáy và bìa là `symbol` tên `gay`, `bia`.

Bảng là lưới CSS, chữ thật; chọn cảnh bằng nút radio, không JavaScript, không chuyển động tự chạy. Phông Big Shoulders Stencil Display và Be Vietnam Pro, đã cắt. Tệp 66 KB.

## Chỗ khó khi dựng thật

- Dấu lili giữ hình trong kho, đổi sang đen và đỏ để không vượt sáu màu.
- Chữ trong hai `symbol` cần phông tiêu đề; trang chủ phải nhúng phông hoặc đổi chữ thành nét.
- Bảng thật nhiều người, nhiều cảnh hơn; màn hẹp cần cuộn ngang trong bảng.
- Nút bản thử trỏ `/tai-lilikan/`; dải kệ mới có mười cuốn đợt 5.

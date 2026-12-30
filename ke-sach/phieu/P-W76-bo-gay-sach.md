# P-W76 · Bộ hình chung · Gáy sách, biểu tượng, ảnh chia sẻ, trang lạc đường

- **Tạo lúc** 2026-12-30 16:10 (UTC+07:00)
- **Đợt** Web đợt 6 «Kệ sách, tầng hai» · **Cỡ** M · **Trạng thái** sẵn sàng · **Cần có trước** không
- **Lệnh** Chủ dự án 30/12 16:02: viết một đợt phiếu thiết kế mới cho web. Tiếp hướng «Kệ sách» chốt 15:03: hình bớt chất AI; trang chủ là giá sách; bấm sách hoặc vào bằng từ khóa thì tới đúng trang.

Đọc [README chung](../README.md) và [trang của đợt](../dot-6.md) trước, rồi phiếu này.

## Vì sao cần

Mười tám trang do mười tám phiên vẽ, mỗi trang một chất liệu. Trên kệ, chúng phải đứng cạnh nhau mà vẫn là **một** bộ sách. Phiếu này vẽ bộ gáy chung đó, và vài hình nhỏ mà trang nào cũng dùng.

## Vẽ những gì

1. **Mười chín gáy sách:** mười một cuốn ở [README chung](../README.md) mục 3, bảy cuốn có màu ở [trang của đợt](../dot-6.md), và cuốn trắng. Mỗi gáy: tỉ lệ 1 : 4, tên thể loại viết dọc hoặc ngang, **một** biểu tượng, một hoa văn dải ở đầu và chân gáy. Cao thấp, dày mỏng khác nhau, nhưng cùng một độ dày nét, một kiểu bo góc.
2. **Mười chín biểu tượng** đứng riêng, đọc được ở 24 px. Gợi ý: Kỳ ảo tháp canh; Khoa học viễn tưởng vòng quỹ đạo; Tiên hiệp bậc thang; Trinh thám lỗ khóa; Ngôn tình hai khuôn cửa; LitRPG ô vuông tách nhánh; Lịch sử con thuyền; Đồng nhân hai tờ giấy lệch; Đời thường xe đạp; Đăng từng kỳ chim én; Nhiều Quyển hai dải ruy băng; Thế giới trang sách dựng hình; Nhân vật con rối giấy; Dòng thời gian khúc sông; Viết truyện dài chồng giấy; Cổ tích cái giếng; Truyện ngắn nhành cây; Dịch truyện con đò; cuốn trắng để trống.
3. **Ảnh chia sẻ** 1.200 × 630 cho mọi trang, một khuôn chung: gáy sách lớn bên trái, `h1` bên phải, dấu lili ở góc. Khuôn là một tệp SVG đổi được chữ; kèm ba ảnh PNG mẫu.
4. **Trang lạc đường (404):** một chỗ trống trên kệ. «Không có cuốn nào ở đây.» và lối về kệ.

**Màu:** mỗi gáy nhiều nhất ba màu, trong đó có màu gáy đã ghi. Chữ trên gáy đạt 4,5 : 1.

**Tham khảo cách vẽ:** [P-W02](../tham-khao/P-W02-ke-sach.webp).

## Nộp

Ở `ke-sach/mau/P-W76/`: `gay.svg` (mỗi gáy một `<symbol>`, tên như `gay-tien-hiep`), `bieu-tuong.svg`, `chia-se.svg`, `404.html`, và `index.html` bày tất cả: cả kệ mười chín cuốn ở nền sáng, nền tối, 1.440 và 390 px. Ghi chú và ảnh chụp theo mục 7 của README chung.

## Nghiệm thu riêng

- [ ] Đặt mười chín cuốn cạnh nhau: cùng một bộ sách, mà không hai cuốn nào lẫn nhau khi che tên.
- [ ] Mọi biểu tượng đọc được ở 24 px, một màu.
- [ ] `gay.svg` dùng được bằng `<use>`, dưới 120 KB, không có chữ nằm ngoài khung khi đổi phông dự phòng.
- [ ] Các ô ở mục 9 của README chung áp được cho bộ hình: không ảnh điểm (trừ ba ảnh chia sẻ mẫu), không nhòe, không quầng sáng, đủ tương phản, không gọi mạng.

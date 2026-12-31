# P-W80 · Bộ hình chung · Kệ, gáy sách, hoa lá và khung theo chất liệu mới

- **Tạo lúc** 2026-12-31 10:25, sửa 10:35 (UTC+07:00)
- **Đợt** Web đợt 7 «Mảng màu» · **Cỡ** M · **Trạng thái** tạm dừng, chưa nhận (chủ dự án 31/12) · **Cần có trước** không
- **Lệnh** Chủ dự án 31/12 10:13: lấy trang P-W65 làm trang chủ gốc, vẫn chỉnh lại chất liệu; mở đợt 7; được dùng ảnh AI nhưng có giới hạn, ảnh theo phong cách bộ ảnh vừa đưa vào kho: các mảng màu mịn, phẳng. 10:26: không dùng trực tiếp ảnh gốc, chỉ lấy chất liệu và phong cách.

Đọc [trang của đợt](../dot-7.md) trước, rồi phiếu này.

## Vì sao cần

Mười sáu phiên khác vẽ mười sáu trang. Phiếu này làm bộ hình mà trang nào cũng ghép vào được, để cả web trông như một người vẽ. Hình phẳng SVG, **không ảnh AI**.

## Vẽ những gì

1. **Mười chín gáy và bìa sách,** màu ở [README chung](../README.md) mục 3 và [đợt 6](../dot-6.md). Dáng, tên, biểu tượng theo [trang chủ gốc](../goc/index.html); gáy có mặt sáng, cạnh tối, một dải trơn ở đầu và chân. Xem thêm bộ P-W76, [PR #68](https://github.com/nguyenvanhoang0/lilikan-/pull/68): lấy biểu tượng nào rõ hơn.
2. **Hai tầng kệ,** kéo dài được mà không méo.
3. **Mười hai mảnh hoa lá** rời: bốn hoa, sáu lá, hai cành; mỗi mảnh ba sắc độ, đổi màu được bằng biến CSS.
4. **Nút, ô nội dung, nhãn «Đang làm», dải chân trang.**
5. **Sợi chỉ đỏ:** ba đoạn mẫu (cong, vòng, nối hai cột) và cách nối.
6. **Bảng chất liệu:** một trang bày cách chia ba sắc độ trên khối tròn, khối hộp, lá, vải, đất nung, nước; đặt cạnh [mẫu chất liệu](../tham-khao/mang-mau.webp).

## Nộp

Ở `ke-sach/mau/P-W80/`: `gay.svg`, `ke.svg`, `hoa-la.svg` (mỗi hình một `<symbol>`), `khung.css`, và `index.html` bày tất cả ở 1.440 và 390 px, nền sáng và nền tối.

## Nghiệm thu riêng

- [ ] Mười chín cuốn cạnh nhau là một bộ; che tên vẫn không lẫn cuốn nào.
- [ ] Biểu tượng đọc được ở 24 px, một màu.
- [ ] Đặt một mảnh lá SVG cạnh [`rung-day-leo-hoa-cam`](../tham-khao/phong-cach/rung-day-leo-hoa-cam.webp): cùng cách chia mảng, cùng độ mịn. Chụp lại, dán vào PR; ảnh chụp này chỉ để so, không đưa vào bộ hình.
- [ ] Cả bộ dưới 200 KB; không nhòe, không chuyển sắc, không khung khâu đứt nét.

Nộp xong thì các trang khác ghép dần, không ai phải chờ phiếu này.

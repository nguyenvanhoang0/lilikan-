# P-W65 · Trang chủ · Kệ sách thêu

- **Tạo lúc** 2026-12-30 16:10 (UTC+07:00)
- **Đợt** Web đợt 6 «Kệ sách, tầng hai» · **Cỡ** M · **Trạng thái** sẵn sàng · **Cần có trước** không
- **Lệnh** Chủ dự án 30/12 16:02: viết một đợt phiếu thiết kế mới cho web. Tiếp hướng «Kệ sách» chốt 15:03: hình bớt chất AI; trang chủ là giá sách; bấm sách hoặc vào bằng từ khóa thì tới đúng trang.

Đọc [README chung](../README.md) và [trang của đợt](../dot-6.md) trước, rồi phiếu này.

## Ý

Một tấm vải lớn thêu một giá sách. Mỗi gáy là một băng hoa văn khác nhau; một sợi chỉ chạy suốt trang, nối cuốn này sang cuốn kia rồi thêu thành câu giới thiệu.

**Chất liệu vẽ:** thêu tay trên vải: hình ghép từ mũi chỉ thẳng, mũi móc xích, hạt nút; vẽ bằng nét SVG lặp có nhịp, không dùng ảnh vải.

**Dáng trang:** Nền vải kem, giá sách ở giữa thoáng rộng, hoa lá ở mép. Sợi chỉ đi xuống các phần dưới, thành đường gạch chân, dấu nối, khung của bốn gáy. Chuyển động duy nhất: sợi chỉ thêu nốt chữ cuối, dưới 1,2 giây.

**Màu:** `#F7F0E0` vải, `#A33B2E` chỉ đỏ, `#2F5D50` chỉ lục, `#D99A2B` chỉ vàng, `#26364F` chỉ chàm. Màu riêng của từng cuốn sách không tính vào sáu màu.

**Tham khảo cách vẽ:** [P-W24](../tham-khao/P-W24-dan-en.webp) (đường chỉ), [P-W23](../tham-khao/P-W23-canh-phuong.webp) (hoa tràn mép).

**Tránh:** Chép nguyên một hoa văn thổ cẩm có thật của một dân tộc; khung hoa văn bốn góc; vân vải bằng ảnh.

## Trên trang

Năm phần như [P-W50](P-W50-trang-chu-buc-tuong-sach.md), mục «Trên trang»: chỗ để sách chiếm màn hình đầu và «Một không gian sáng tác biết ghi nhớ.» là chữ lớn nhất; mười một cuốn thể loại và một cuốn trắng; bấm thì mở rồi sang trang; bốn gáy Viết, Nhớ, Tìm, Giữ; chân trang. Thêm **tầng hai** với bốn cuốn việc viết và ba thể loại mới ở [trang của đợt](../dot-6.md), nhỏ hơn tầng thể loại.

Không xem mẫu của P-W50, P-W51 và ba phiếu trang chủ kia.

## Nghiệm thu riêng

- [ ] Phóng to 200 %, hình vẫn đọc ra là mũi chỉ. Tệp vẫn dưới 600 KB: dùng lại mũi chỉ bằng `<symbol>`, `<use>`.
- [ ] Nhìn mười giây rồi quay đi: kể lại được ít nhất ba thể loại, và nói được đây là công cụ viết truyện.
- [ ] Mỗi cuốn là một liên kết thật; đi hết bằng bàn phím theo đúng thứ tự mắt nhìn; vùng bấm từ 44 px.
- [ ] Ở 390 px bố cục được sắp lại, không phải bức tranh thu nhỏ; vẫn thấy ít nhất bốn cuốn ở màn hình đầu.
- [ ] Mọi ô ở mục 9 của README chung.

Nộp ở `ke-sach/mau/P-W65/`.

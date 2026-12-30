# P-W66 · Trang chủ · Một ngày bên kệ sách

- **Tạo lúc** 2026-12-30 16:10 (UTC+07:00)
- **Đợt** Web đợt 6 «Kệ sách, tầng hai» · **Cỡ** M · **Trạng thái** sẵn sàng · **Cần có trước** không
- **Lệnh** Chủ dự án 30/12 16:02: viết một đợt phiếu thiết kế mới cho web. Tiếp hướng «Kệ sách» chốt 15:03: hình bớt chất AI; trang chủ là giá sách; bấm sách hoặc vào bằng từ khóa thì tới đúng trang.

Đọc [README chung](../README.md) và [trang của đợt](../dot-6.md) trước, rồi phiếu này.

## Ý

Vẫn giá sách đó, căn phòng đó, ở ba thời điểm: sáng, chiều, khuya. Khách mở trang lúc nào thì thấy lúc đó.

**Chất liệu vẽ:** bột màu phẳng: ba, bốn mảng lớn, ít nét viền, sáng tối tách bằng một đường cắt rõ.

**Dáng trang:** Giá sách ở bên phải, cửa sổ và bàn viết ở bên trái. Ba nút «Sáng», «Chiều», «Khuya» đổi cả cảnh: màu tường, hình cắt của nắng trên sàn, cuốn sách nào đang để mở trên bàn. Mặc định theo giờ của máy; máy đang dùng nền tối thì mở «Khuya». Không tải gì, không lưu gì ngoài lựa chọn trên máy.

**Màu:** mỗi thời điểm sáu màu riêng, cùng một bộ hình. Sáng: `#FFF4DC`, `#F2B84B`, `#3E7C6A`. Chiều: `#F6D6B8`, `#D8643F`, `#5A3E5C`. Khuya: `#1E2A3A`, `#E7A95B`, `#7F9AA8`. Ba màu còn lại tự chọn. Màu riêng của từng cuốn sách không tính vào sáu màu.

**Tham khảo cách vẽ:** [P-W18](../tham-khao/P-W18-hai-o-cua.webp) (phòng, cửa sổ, đèn).

**Tránh:** Tia nắng chuyển sắc, bụi sáng, rèm bay, cốc cà phê bốc khói, thành phố lung linh ngoài cửa.

## Trên trang

Năm phần như [P-W50](P-W50-trang-chu-buc-tuong-sach.md), mục «Trên trang»: chỗ để sách chiếm màn hình đầu và «Một không gian sáng tác biết ghi nhớ.» là chữ lớn nhất; mười một cuốn thể loại và một cuốn trắng; bấm thì mở rồi sang trang; bốn gáy Viết, Nhớ, Tìm, Giữ; chân trang. Thêm **tầng hai** với bốn cuốn việc viết và ba thể loại mới ở [trang của đợt](../dot-6.md), nhỏ hơn tầng thể loại.

Không xem mẫu của P-W50, P-W51 và ba phiếu trang chủ kia.

## Nghiệm thu riêng

- [ ] Ba thời điểm khác nhau rõ khi đặt cạnh nhau ở cỡ nhỏ; cả ba đều qua phép thử hai màu và đủ tương phản. Tắt JavaScript thì thấy «Sáng», đủ nội dung.
- [ ] Nhìn mười giây rồi quay đi: kể lại được ít nhất ba thể loại, và nói được đây là công cụ viết truyện.
- [ ] Mỗi cuốn là một liên kết thật; đi hết bằng bàn phím theo đúng thứ tự mắt nhìn; vùng bấm từ 44 px.
- [ ] Ở 390 px bố cục được sắp lại, không phải bức tranh thu nhỏ; vẫn thấy ít nhất bốn cuốn ở màn hình đầu.
- [ ] Mọi ô ở mục 9 của README chung.

Nộp ở `ke-sach/mau/P-W66/`.

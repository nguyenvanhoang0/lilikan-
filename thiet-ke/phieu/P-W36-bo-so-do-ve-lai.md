# P-W36 · Bộ sơ đồ vẽ lại cho web

- **Tạo lúc** 2026-12-30 08:45 (UTC+07:00)
- **Đợt** Web đợt 3, bộ hình dùng chung · **Cỡ** M · **Trạng thái** sẵn sàng · **Cần có trước** không
- **Lệnh** Chủ dự án 30/12 08:23: tạo các phiếu thiết kế mới.

## Đọc trước

1. [Cách làm đợt 3](../trang-nhu-cau.md), [giọng kể](../giong-ke.md), [quy tắc chung](../README.md) mục 4 đến 7.
2. Ảnh: cả thư mục [`anh/giao-dien/`](../tai-nguyen/anh/giao-dien/README.md).
3. Truyện mẫu: [«Người giữ lửa Hạ Đăng»](../tai-nguyen/truyen/ky-ao.md), [«Chiếc đồng hồ chạy sớm»](../tai-nguyen/truyen/trinh-tham.md), [«Đao gãy qua sông»](../tai-nguyen/truyen/kiem-hiep.md), [«Hai ô cửa sổ»](../tai-nguyen/truyen/tinh-cam.md).
4. [Được nói gì về app](../tai-nguyen/tinh-nang.md).

## Kết quả cần có

Sáu sơ đồ vẽ lại bằng SVG, chữ sắc nét ở mọi cỡ, đổi được màu, để dựng web thật thì lấy ra dùng ngay. Ảnh chụp từ app cho thấy đúng; bộ này phải cho thấy **đẹp và có chuyện để kể**.

| Tệp | Sơ đồ | Điều sơ đồ kể |
|---|---|---|
| `quan-he.svg` | Mạng quan hệ | Hai người cùng yêu một người, chỉ một người nói ra |
| `gia-pha.svg` | Gia phả ba đời | Một cái tên bị gạch, và đứa con nuôi ngồi cạnh |
| `thoi-gian.svg` | Mạch chính, hồi tưởng, nhảy thời gian | Cảnh kể sau cùng lại xảy ra đầu tiên |
| `ai-biet-gi.svg` | Bảng ai biết gì | Người duy nhất tin sai là người đang cầm chìa khóa |
| `nga-re.svg` | Cây cảnh | Hai lựa chọn khác nhau cùng dẫn về một cánh cửa |
| `nhieu-lich.svg` | Hai bộ lịch neo vào nhau | Một năm của rồng bằng cả đời người bán bánh |

## Cách làm

- Màu lấy từ biến CSS `--nen`, `--giay`, `--chu`, `--chu-phu`, `--nhan`, `--nhan-hai`, có giá trị mặc định. Đặt vào trang nền tối thì đổi biến là đủ.
- Mỗi sơ đồ có bản rộng và bản hẹp cho 390 px, tức là mười hai tệp; bản hẹp thêm `-hep`.
- Chữ là chữ thật, phông Be Vietnam Pro, có `title` và `desc` tiếng Việt.
- Không mã chạy trong SVG, không ảnh nhúng, mỗi tệp dưới 40 KB. Các cụm có `id` rõ nghĩa, viết không dấu, để trang gắn hiệu ứng sau.
- `index.html` bày cả bộ trên nền sáng và nền tối, kèm câu chuyện của từng sơ đồ.

## Nghiệm thu

- [ ] Đủ mười hai tệp; mở riêng từng tệp bằng trình duyệt vẫn đúng, đủ dấu tiếng Việt khi máy không có Be Vietnam Pro.
- [ ] Ở bản hẹp chữ nhỏ nhất từ 13 px khi hiện rộng 358 px.
- [ ] Nền sáng và nền tối: chữ từ 4,5:1, đường nối mang nghĩa từ 3:1.
- [ ] Che màu đi vẫn phân biệt được các loại quan hệ, các trạng thái biết và chưa biết.
- [ ] Người chưa biết Lilikan nhìn mười giây, kể lại được «điều sơ đồ kể».
- [ ] Trình đọc màn hình đọc được nội dung chính của từng sơ đồ.
- [ ] **Người kiểm:** chủ dự án chọn sơ đồ giữ, sơ đồ vẽ lại.

## Tránh

Bóng đổ, chuyển màu, khối nổi, biểu tượng người mặc định, nét vẽ tay giả.

Nộp ở `thiet-ke/mau/P-W36/`.

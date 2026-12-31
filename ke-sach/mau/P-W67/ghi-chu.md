# P-W67 · Ghi chú mẫu «Xây dựng thế giới cho truyện»

**Ý của hình.** Cuốn sách nâu mở trên bàn, cả một thế giới bằng giấy gấp dựng lên từ trang sách, mỗi thứ cắm một lá nhãn bấm được.

**Sáu màu.** Giấy `#F1E4C6`, mật `#9C6B30`, lục `#2E5E4E`, đất nung `#C9573B`, mực `#1F2B2A`; màu thứ sáu tự chọn là nước `#6FA8A6`. Bóng và mặt khuất là mực giảm độ đục.

**Tương phản.** Mực trên giấy 11,59. Giấy trên lục 5,89. Mực trên nước 5,45. Mực trên nền mật nhạt 8,29. Tên sách ở dải kệ nằm trên nhãn giấy, vì hai màu gáy không đạt 4,5 với chữ nào.

**Cách vẽ.** SVG viết tay: đa giác phẳng, một kiểu nét mực 2 px đầu tròn, không chuyển màu, không mờ. Núi, thành, hải đăng, thuyền, cây là mảnh dùng lại qua `<use>`; sông sinh từ đường tâm. Nhãn là liên kết HTML đặt theo phần trăm trên hình. Điện thoại có hình riêng. Chuyển động duy nhất: các mảnh dựng lên một lần, xong sau 1,06 giây. Thẻ đổi bằng 1,1 KB JS; tắt JS thì sáu thẻ xếp lưới. Thanh Chương chỉ dùng CSS.

**Khó khi dựng thật.**
- Dấu lili tô lại bằng mực và đất nung của trang để giữ sáu màu; cần TL chốt.
- Nhãn đặt theo phần trăm: đổi tỉ lệ hình phải tính lại.
- Phông nhúng là tập con theo đúng chữ của trang; đổi chữ phải cắt lại.
- Địa chỉ nút và dải kệ là dự kiến.
- `gay` và `bia` dùng phông của trang, đem sang trang chủ cần phông đó.
- Tên trong thẻ (Người lái đò, Con dấu, Hội buôn) là ví dụ chung, chờ TL duyệt.

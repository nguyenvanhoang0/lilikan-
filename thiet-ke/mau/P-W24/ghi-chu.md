# Đường chỉ của đàn én

Viết đến Chương 2 rồi vẫn có thể đổi ý về màu của một đường thêu. Người xem chọn màu cho đàn én ở đầu trang, gặp lại nó trong ý tưởng và lời văn, rồi tháo chỉ nếu muốn. Câu chuyện vẫn đọc được khi chưa quyết màu.

## Căn cứ

| Phần | Điều đã đọc và cách dùng |
|---|---|
| Lời hứa, nút và Windows | 00, phần mở đầu và README §3 đặt việc viết ngay lên trước. Nút dẫn đến câu hỏi về bản thử. |
| Chọn và tháo chỉ | Hồ sơ sáng tác §0, §2 tách lựa chọn công cụ khỏi tình trạng bản thảo. 01 §6 và 07 §1.3 gợi cách nói rõ điều trang nhớ. Đây là trò thử riêng trên web. |
| Ghi ý tưởng | 01 §1 WF-01, WF-09 và Hồ sơ sáng tác §4 gợi một ghi chú gắn thẻ trước khi biết đặt vào Chương nào. |
| Phiên viết, Viết tiếp | 01 §2–3 và Hồ sơ sáng tác §10 ca I gợi hai buổi cách nhau và một đoạn để đọc lại. Chỉ minh họa mở đúng Chương theo tinh-nang.md. |
| Chọn màu, ô gõ thử | README §3.4–5 và 01 §4 gợi giữ nguyên đoạn thoại, thụt đầu dòng khi đổi chủ đề. |
| Truyện trên máy, Hỏi nhanh | 07 §1.3, 01 §6 và tinh-nang.md cho căn cứ về viết ngoại tuyến, sao lưu, tìm và xuất. Chân trang giúp về đầu để chọn lại. |

## Hình và chữ

Tự viết truyện «Áo may cho hai người». Tự vẽ én, đường chỉ, cánh hoa và lá bằng đường cong SVG, lặp các nét gân và xoay cánh hoa. Hoa lá chỉ để đẹp. Ba hình giao diện là HTML/CSS với dữ liệu hư cấu. Dùng logo sáng nguyên bản, Cormorant Infant, Be Vietnam Pro và Source Serif 4 từ tài nguyên của kho.

## Tương phản

Tỷ số WCAG trên nền kem #faf6e9 của mực #233d32, nâu #a4572f và rêu #526e51 lần lượt là 10,88, 4,88 và 5,24. Mực trên thẻ #c5d1b4 đạt 7,37. Cam #df572f chỉ vẽ hình.

Riêng khung thử dùng mau-sac-app.css. Ba cột lần lượt đo chữ trên nền, chữ trên giấy và nhấn trên giấy.

| Chủ đề | Nền | Giấy | Nhấn |
|---|---:|---:|---:|
| Sáng | 12,62 | 13,84 | 7,31 |
| Giấy ấm | 11,34 | 12,49 | 6,61 |
| Ngà | 11,72 | 12,16 | 5,95 |
| Đồng cỏ | 11,94 | 12,99 | 5,84 |
| Tối | 13,76 | 11,87 | 8,38 |

## Khi dựng thật

Tách màu chỉ khỏi chủ đề để tháo chỉ không đổi màu giấy. Lựa chọn chỉ nằm trong nút radio của trang đang mở. CSS dùng `:has()`, cần trình duyệt có hỗ trợ. Không lưu hay gửi lựa chọn. Sau lần chụp đầu, đã tách hoa và chỉ khỏi dấu chữ trên điện thoại, đổi chấm chọn chủ đề theo màu thực và đưa hình sát mép màn hình rộng.

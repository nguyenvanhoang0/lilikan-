# P-W63 · Trang chủ · Hiệu sách góc phố · ghi chú

- **Tạo lúc** 2026-12-30 22:30 (UTC+07:00)
- **Phiếu** [P-W63](../../phieu/P-W63-trang-chu-hieu-sach-goc-pho.md)
- **Trạng thái** xin duyệt

## Ý của hình

Mặt tiền một hiệu sách nhà phố nhìn thẳng: biển hiệu là câu định vị, tủ kính là kệ mười hai cuốn bấm được, cửa chớp hé là lối cuộn vào trong.

## Sáu màu

| Màu | Dùng cho | Tương phản |
|---|---|---|
| `#F6EBD3` kem | giấy, biển, nhãn vở | với lục đậm 9,94 |
| `#233D32` lục đậm | chữ, khung kính, bên trong | với kem 9,94 |
| `#C8553D` gạch | bạt hiên, chậu | không đặt chữ nhỏ |
| `#E9B44C` vàng | tường, thẻ «Đang làm» | với lục đậm 6,22 |
| `#7FA79A` lục xám | kính, cửa, chân tường | với lục đậm 4,42, chỉ chữ lớn đậm |
| `#A4572F` nâu | ván kệ, khung cửa | không đặt chữ |

Màu bìa sách lấy theo từng phiếu thể loại, không tính vào sáu màu. Tên sách luôn là chữ lục đậm trên nhãn kem.

## Cách vẽ

- Ba phác thảo hai màu (`phac-thao.png`), chọn «Mặt tiền ngang», tô màu (`buoc-2.png`), rồi mới thêm chi tiết.
- Mảng chữ nhật lớn (tường, biển, bìa, cửa) là khối CSS cắt mép bằng `clip-path`, lệch vài px theo hạt cố định, bóng cứng lệch một phía. Mọi hình có dáng (xe đạp, cột điện, cây quất, quạt trần, cầu thang, biểu tượng bìa) là SVG viết tay.
- Màn hẹp xếp lại thành nhà ống: tủ ba cột, cửa nằm trong lưới ở góc dưới phải.
- Không có chuyển động tự chạy. Bấm một cuốn: nhấc lên, lật bìa, 0,7 giây thì sang trang.

## Chỗ khó khi dựng thật

- Chiều cao sách tính từ `svh` và `vw`; màn rất thấp hoặc rất dài cần thử lại.
- Dòng dẫn chỉ hiện khi rê chuột hoặc đi bằng bàn phím; màn chạm không thấy.
- Liên kết đang trỏ `../P-Wxx/index.html`; dựng thật phải đổi sang địa chỉ ở mục 6.
- Phông cắt theo đúng chữ đang có; đổi chữ phải cắt lại.

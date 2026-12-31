# P-W63 · Trang chủ · Hiệu sách góc phố · ghi chú

- **Tạo lúc** 2026-12-30 22:30 (UTC+07:00)
- **Phiếu** [P-W63](../../phieu/P-W63-trang-chu-hieu-sach-goc-pho.md)

## Ý của hình

Mặt tiền một hiệu sách nhà phố nhìn thẳng: biển hiệu là câu định vị, tủ kính là kệ mười hai cuốn bấm được, cửa chớp hé là lối cuộn vào trong.

## Sáu màu

| Màu | Dùng cho | Tương phản với lục đậm |
|---|---|---|
| `#F6EBD3` kem | giấy, biển, nhãn | 9,94 |
| `#233D32` lục đậm | chữ, khung kính, bên trong | |
| `#C8553D` gạch | bạt hiên, chậu | không đặt chữ |
| `#E9B44C` vàng | tường, thẻ «Đang làm» | 6,22 |
| `#7FA79A` lục xám | kính, cửa, chân tường | 4,42, chỉ chữ lớn đậm |
| `#A4572F` nâu | ván kệ, khung cửa | không đặt chữ |

Màu bìa lấy theo phiếu thể loại, không tính vào sáu màu. Tên sách luôn nằm trên nhãn kem.

## Cách vẽ

- Ba phác thảo hai màu (`phac-thao.png`), chọn «Mặt tiền ngang», tô màu (`buoc-2.png`), rồi thêm chi tiết.
- Mảng chữ nhật lớn là khối CSS cắt mép bằng `clip-path`, lệch vài px, bóng cứng một phía. Hình có dáng (xe đạp, cột điện, cây quất, quạt trần, cầu thang, biểu tượng bìa) là SVG viết tay.
- Màn hẹp xếp lại thành nhà ống: tủ ba cột, cửa ở góc dưới phải.
- Không có chuyển động tự chạy. Bấm một cuốn: nhấc lên, lật bìa, 0,7 giây thì sang trang.

## Chỗ khó khi dựng thật

- Chiều cao sách tính từ `svh` và `vw`; màn rất thấp hoặc rất dài cần thử lại.
- Dòng dẫn chỉ hiện khi rê chuột hoặc đi bằng bàn phím; màn chạm không thấy.
- Liên kết đang trỏ `../P-Wxx/index.html`, dựng thật phải đổi.
- Phông cắt theo chữ đang có; đổi chữ phải cắt lại.

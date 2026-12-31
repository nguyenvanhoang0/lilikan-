# P-W74 · Trang chung · Bản thử · ghi chú

- **Tạo lúc** 2026-12-30 21:58 (UTC+07:00)
- **Phiếu** [P-W74](../../phieu/P-W74-sap-co-ban-thu.md)

**Ý của hình:** cuốn sách trắng vừa rút khỏi kệ nằm mở trong một bìa thư mục trên mặt bàn, trang đầu còn trống, bút đã kề sẵn; máy, thư mục kho và trang viết lồng vào nhau như câu dẫn đầu.

## Sáu màu

| Màu | Dùng cho | Tương phản |
|---|---|---|
| `#F4EFE4` kem | nền | lục trên kem 10,26 |
| `#FFFFFF` trắng | sách | lục trên trắng 11,76 |
| `#233D32` lục đậm | mặt bàn, chữ, nét | kem trên lục 10,26 |
| `#A4572F` nâu đỏ | ruy băng, bút, nút | trên trắng 5,27; trên kem 4,60 |
| `#C9D8C5` lục nhạt | phiếu, lọ mực, khăn | lục trên nó 7,91 |
| `#E3B04B` vàng, tự chọn | bìa thư mục | lục trên nó 5,93 |

Bóng là lục đậm trong 22%.

## Cách vẽ

- SVG viết tay, mảng phẳng; nét dày 3, đầu tròn. Nét chấm nghĩa là «chưa có»: chỗ hở trên kệ, ô nút tải, các cuốn «Đang làm».
- Kệ nhìn ngang, mặt bàn nhìn từ trên. Sách, bìa thư mục, phiếu là `rect` theo phần trăm; bút, lọ mực, khăn, ruy băng là mảnh rời, màn hẹp đặt lại chỗ.
- `gay` hiện trong lối «Cả kệ sách», `bia` cạnh nút tải.
- Hai trạng thái chồng trong một ô lưới, đổi bằng `:target`; `#da-co` mở bản xem trước (ảnh `da-co.png`).
- Không JavaScript. Một chuyển động 0,7 giây. Phông Source Serif 4, Be Vietnam Pro, cắt còn 157 ký tự; tệp 115 KB.
- Ba phác thảo và bước tô màu ở `phac/`.

## Chỗ khó khi dựng thật

- Trạng thái nên do máy chủ quyết, không để `#da-co` công khai.
- `h1` ở trạng thái «Đã có» chưa có trong phiếu.
- Hai trang cạnh nhau cần từ 1.120 px; hẹp hơn thì sách mở dọc.

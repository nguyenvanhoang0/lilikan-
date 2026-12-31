# Web đợt 7 · Mảng màu

> **Tạm dừng từ 31/12 22:03.** Chưa nhận phiếu nào của đợt này cho tới khi chủ dự án nói xong ý tưởng.

- **Tạo lúc** 2026-12-31 10:25, sửa 10:35 (UTC+07:00)
- **Lệnh** Chủ dự án 31/12 10:13: lấy trang P-W65 làm trang chủ gốc, vẫn chỉnh lại chất liệu; mở đợt 7; được dùng ảnh AI nhưng có giới hạn, ảnh theo phong cách bộ ảnh vừa đưa vào kho: các mảng màu mịn, phẳng. 10:26: không dùng trực tiếp ảnh gốc, chỉ lấy chất liệu và phong cách.

Mười bảy phiếu độc lập, nhận song song, một phiên một phiếu. **Tệp này đứng trước [README chung](README.md):** chỗ nào khác nhau thì theo đây. Ở README chung chỉ còn dùng mục 3 (địa chỉ, màu gáy), mục 5 (nội dung), mục 6 (tìm kiếm) và mục 8 (thứ tự vẽ).

## 1. Trang chủ gốc và chất liệu mới

[P-W65 · Kệ sách thêu](goc/index.html) là trang chủ gốc: xem [ảnh màn rộng](goc/1440.webp), [ảnh màn hẹp](goc/390.webp). Giữ bộ khung, thay chất liệu. **Chưa phải bản chốt** (chủ dự án 31/12 16:06): đây là bản để làm tiếp, trang chủ còn có thể đổi.

| Giữ | Đổi | Bỏ |
|---|---|---|
| Câu giới thiệu lớn ở giữa, chữ «ghi nhớ» nghiêng đỏ | Hoa, lá, kệ, cuộn chỉ, gối ghim: từ mũi thêu sang mảng màu | Khung khâu đứt nét ở gáy, nút, ô, đầu và chân trang |
| Hai tầng kệ, mười hai cuốn và bảy cuốn, thứ tự, màu, tên và biểu tượng trên gáy | Gáy sách: một mặt sáng, một cạnh tối, dải trơn ở hai đầu | Kệ móc xích, băng hoa văn vụn ở mỗi gáy |
| Sợi chỉ đỏ nối từ chữ xuống kệ, tới cuối trang | Bốn ô Viết, Nhớ, Tìm, Giữ: mảng màu, không viền | Lưới vân vải trên nền, tia khắc trắng trên cánh hoa và lá |
| Bấm sách thì bìa mở rồi sang trang | Tên «Tầng hai»: thay bằng lời nói được trong đó có gì | Câu «Viết không cần mạng» lặp hai lần |

**Mảng màu mịn, phẳng nghĩa là:**

- Mỗi vật gồm **hai hoặc ba sắc độ của một màu:** sáng, vừa, tối. Ranh giới là một đường cắt dứt khoát, thẳng hoặc cong rộng.
- Trong một mảng, màu đều như sơn. Không vân, không hạt, không nét cọ, không chuyển sắc, không nét viền.
- Mép mảng mịn và gọn. Hình to, ít chi tiết; chi tiết dồn vào một chỗ, chỗ khác để nghỉ.
- Một hướng sáng cho cả trang. Bóng đổ là một mảng màu cứng.

Mẫu chất liệu: [sáu mảnh cắt ở cỡ thật](tham-khao/mang-mau.webp) từ bộ ảnh của chủ dự án.

![](tham-khao/mang-mau.webp)

## 2. Ảnh AI: được dùng tới đâu

**Bộ ảnh của chủ dự án chỉ để học chất liệu và phong cách.** Mười ba ảnh xem ở [`tham-khao/phong-cach/`](tham-khao/phong-cach/). Không đưa ảnh nào trong đó lên trang, kể cả cắt nhỏ, lật, đổi màu; không vẽ lại cảnh, bố cục hay vật trong ảnh; không đưa ảnh vào công cụ để biến đổi từ nó. Được cho công cụ xem làm mẫu **phong cách,** nếu ảnh ra là một cảnh khác hẳn.

**Hình của mười mẫu cũ thì được dùng thẳng** (chủ dự án 31/12 11:00): P-W15, 16, 18, 19, 23, 24, 26, 42, 43, 46. Hình nào cho trang nào và dùng ra sao: [`anh-duoc-dung/`](anh-duoc-dung/README.md). Phiếu có tên ở đó chọn **một:** hình này, hoặc cảnh riêng dưới đây.

**Mỗi trang có một cảnh riêng,** ghi ở phiếu. Cảnh đó tạo bằng AI hoặc vẽ SVG đều được.

| Được | Không |
|---|---|
| Nhiều nhất **một** ảnh AI mỗi trang, ở màn hình đầu; thêm nhiều nhất một mảnh cắt nhỏ của chính ảnh đó ở phần sau | Hai ảnh AI trong một trang; ảnh làm nền suốt trang |
| Ảnh là phong cảnh, cây cỏ, nhà cửa, đồ vật, chim thú nhỏ | Mặt người, nhân vật, bàn tay, đám đông |
| Sách, kệ, biểu tượng, sơ đồ, nút, logo, chữ: SVG và HTML | Ảnh có chữ, logo, giao diện app, sơ đồ; ảnh vẽ cuốn sách thay cho SVG |
| Cắt khung, cắt theo mép vật, đổi cỡ ảnh mình tạo | Phủ lớp mờ, làm nhòe, chỉnh màu cả ảnh |

P-W79 và P-W80 không dùng ảnh AI.

**Ảnh và hình vẽ phải thành một bức:** màu của trang lấy từ ảnh; ít nhất một thứ trong ảnh đi tiếp ra ngoài mép ảnh bằng SVG cùng màu (con đường, bậc đá, cành cây, bức tường). Không đặt ảnh trong khung bo góc như thẻ. Chữ nằm ở chỗ thoáng của ảnh, hoặc trên mảng phẳng nối liền với một mảng trong ảnh.

**Khi tạo ảnh:**

- Mở xem mẫu chất liệu ở mục 1 trước. Câu lệnh theo khuôn dưới, điền cảnh và năm màu của phiếu.
- Tạo nhiều nhất **bốn** ảnh rồi chọn một. Không đạt thì đổi sang SVG, đừng tạo mãi.
- Không ghi tên họa sĩ, xưởng phim, trò chơi, tác phẩm nào vào câu lệnh.
- Xem ảnh ở 100 %, từng góc: lá dính vào nhau, chim thừa chân, bóng ngược hướng sáng thì bỏ.
- Ghi vào `ghi-chu.md`: công cụ, câu lệnh cuối, số ảnh đã tạo. Nộp ảnh gốc PNG và hai bản WebP.
- Tránh: trăng hay mặt trời khổng lồ, lâu đài, đảo bay, sao bốn cánh, nét vàng trang trí, tia sáng, núi mờ dần trong sương, vân đá. Bộ ảnh mẫu có vài thứ đó; đừng lấy theo.

```text
Flat illustration built only from large, smooth, solid shapes of color with crisp clean edges, like poster gouache or cut paper.
Every object uses two or three tones of one hue (light, mid, shadow) separated by one decisive cut line.
Limited palette: <five hex colors>. One light source from <left/right>.
Simplified shapes, few details, detail gathered in one area; keep <the center / the left half> calm and almost empty for text.
No texture, no grain, no visible brush strokes, no gradients, no blur, no glow, no light rays, no outlines.
No people, no text, no logo, no books, no frame, no gold ornament, no stars.
Scene: <one sentence>. Aspect ratio <16:9 or 2:3>.
```

## 3. Các phiếu

**Trang chủ, ba cách xử lý chất liệu; chủ dự án chọn một.** Cùng bố cục, nên đặt cạnh nhau sẽ thấy rõ chất liệu nào hợp.

| Mẫu | Ảnh | Phiếu |
|---|---|---|
| Hoa mảng màu | một ảnh cành hoa, hoặc SVG | [P-W77](phieu/P-W77-trang-chu-hoa-mang-mau.md) |
| Kệ sách trong vườn | một ảnh vườn lá mới, nền màn hình đầu | [P-W78](phieu/P-W78-trang-chu-ke-sach-trong-vuon.md) |
| Mở sách ra là tranh | không ảnh AI, bìa vẽ SVG | [P-W79](phieu/P-W79-trang-chu-mo-sach-ra-la-tranh.md) |

**Bộ hình chung:** [P-W80](phieu/P-W80-bo-hinh-mang-mau.md), kệ, gáy, hoa lá, khung, bảng chất liệu.

**Mười ba trang thể loại,** mỗi trang một cảnh riêng:

| Cuốn | Địa chỉ | Cảnh | Phiếu |
|---|---|---|---|
| Kỳ ảo | `/viet-truyen-ky-ao/` | Cây cầu đá nhiều nhịp bắc qua một thung lũng cỏ, bên kia là ngôi làng nhỏ mái nhọn nép vào sườn đồi | [P-W81](phieu/P-W81-ky-ao.md) |
| Khoa học viễn tưởng | `/viet-truyen-khoa-hoc-vien-tuong/` | Đồng muối phẳng màu lam ngọc trên một hành tinh khác, giữa đồng có một cột mốc cao; ba nguồn sáng nên cột đổ ba cái bóng dài ngắn khác nhau | [P-W82](phieu/P-W82-vien-tuong.md) |
| Tiên hiệp | `/viet-truyen-tien-hiep/` | Bậc đá men theo sườn núi trồng thông, cứ một quãng lại có một chiếu nghỉ với mái đình nhỏ; bốn chiếu nghỉ nhìn thấy cùng lúc | [P-W83](phieu/P-W83-tien-hiep.md) |
| Trinh thám | `/viet-truyen-trinh-tham/` | Mặt ngoài một nhà trọ ba tầng ban đêm, nhìn thẳng | [P-W84](phieu/P-W84-trinh-tham.md) |
| Ngôn tình | `/viet-truyen-ngon-tinh/` | Con hẻm nhìn từ trên xuống, hai ban công đối diện nhau, giàn hoa giấy leo từ ban công này bắc sang ban công kia | [P-W85](phieu/P-W85-ngon-tinh.md) |
| LitRPG | `/viet-truyen-litrpg/` | Một cây lớn đứng một mình trên đồi, thân tách ba nhánh, mỗi nhánh đeo một loại quả hình khối và màu khác nhau; vài quả còn là nụ | [P-W86](phieu/P-W86-litrpg.md) |
| Lịch sử | `/viet-truyen-lich-su/` | Bờ sông sạt lộ, nhìn ngang vào mặt cắt của đất | [P-W87](phieu/P-W87-lich-su.md) |
| Đồng nhân | `/viet-truyen-dong-nhan/` | Đường mòn chạy giữa đồi hoa tím rồi rẽ đôi | [P-W88](phieu/P-W88-dong-nhan.md) |
| Đời thường | `/viet-truyen-doi-thuong/` | Hiên nhà buổi chiều | [P-W89](phieu/P-W89-doi-thuong.md) |
| Đăng từng kỳ | `/viet-truyen-dang-ky/` | Đàn én đậu thành hàng trên dây điện, trời sớm chia hai, ba dải phẳng, ngọn cây và mái ngói thấp ở mép dưới | [P-W90](phieu/P-W90-dang-tung-ky.md) |
| Nhiều Quyển | `/viet-truyen-dai-nhieu-quyen/` | Một dải bờ biển dài | [P-W91](phieu/P-W91-nhieu-quyen.md) |
| Cổ tích | `/viet-truyen-co-tich/` | Sườn đồi sáu thửa bậc thang, mỗi thửa một thứ | [P-W92](phieu/P-W92-co-tich.md) |
| Truyện ngắn | `/viet-truyen-ngan-tan-van/` | Một chiếc ô khép tựa vào hiên, dưới chân có một vũng nước nhỏ | [P-W93](phieu/P-W93-truyen-ngan.md) |

Bảy trang còn lại (Thế giới, Nhân vật, Dòng thời gian, Viết truyện dài, Dịch truyện, Bản thử, Truyện của bạn) mở sau khi chủ dự án chọn chất liệu cho trang chủ.

## 4. Phần chung của mọi trang

Trang thể loại phải trông như bước ra từ trang chủ gốc:

1. **Phông:** Cormorant Infant 600 cho tiêu đề, một cụm nghiêng; Be Vietnam Pro cho chữ thường; Source Serif 4 cho tên sách. Có đủ ở [`tai-nguyen/phong/`](../thiet-ke/tai-nguyen/phong/). Không phông khác.
2. **Đầu trang:** dấu lili và chữ Lilikan ở trái, dẫn về trang chủ; nút tròn dài «Sắp có bản thử» ở phải. Nền trong hoặc phẳng, không vạch khâu. Cao 72 px, màn hẹp 60 px.
3. **Cuốn sách của trang** có mặt ở màn hình đầu, bìa và gáy đúng màu, dáng như ở trang gốc.
4. **Sợi chỉ đỏ** đi từ tiêu đề, qua điều dẫn đầu, tới dải kệ. Đây là đường nét trang trí duy nhất; biểu tượng và đường trong sơ đồ không tính.
5. **Dải kệ cuối trang:** các cuốn còn lại cùng tầng, mỗi cuốn một liên kết, chừa chỗ cuốn này, thêm lối «Cả kệ sách».
6. **Chân trang:** dấu lili, «Truyện nằm trên máy bạn.»

Màu: năm màu lấy từ cảnh, cộng kem `#F7F0E0` và đỏ `#A33B2E` của sợi chỉ. Mỗi màu được có ba sắc độ. Màu gáy sách không tính.

Phần giữa tự do. Mười ba trang **không** cùng một bố cục: phiếu đã ghi cách đặt ảnh khác nhau.

## 5. Kỹ thuật và cách nộp

- Nộp ở `ke-sach/mau/<mã>/`: `index.html`; ảnh trong `anh/` cạnh đó; `ghi-chu.md` dưới 300 chữ (ý của hình, màu và tương phản, ảnh nào, cắt ra sao); `1440.png`, `390.png`, `dau-1440.png`, `dau-390.png`, `canh-mau.png` (màn hình đầu đặt cạnh sáu mẫu ở mục 1).
- `index.html` mở trực tiếp được, kể cả phông dưới **400 KB**. Ảnh WebP qua `<picture>` hoặc `srcset`: bản 1600 dưới 230 KB, bản 800 dưới 95 KB. Có `width`, `height`, `alt` tả bằng một câu. Tải lần đầu dưới 700 KB.
- Không gọi mạng, không thư viện. JavaScript viết tay dưới 20 KB. Nhiều nhất một chuyển động tự chạy, dưới 1,2 giây. Ảnh đứng yên: không trôi, không phóng, không bay theo chuột.
- **Nhận phiếu:** tìm PR đang mở có mã phiếu ở kho này, có rồi thì dừng. Chưa có thì mở PR nháp ngay: nhánh `lam/<mã>-<tên ngắn>`, tiêu đề `<mã> · <tên phiếu>`. Xong thì bỏ nháp, bình luận «Xin duyệt · commit <mã đủ>». Không tự gộp, không sửa phiếu.

## 6. Nghiệm thu chung

- [ ] Đúng cảnh ghi ở phiếu, hoặc đúng hình dành cho phiếu ở `anh-duoc-dung/`; nhiều nhất một ảnh AI. Không mặt người, không chữ trong ảnh.
- [ ] **Không có ảnh nào của bộ mẫu trên trang,** nguyên hay cắt; đặt cảnh của trang cạnh mười ba ảnh mẫu thì là một cảnh khác.
- [ ] **Phép thử cùng chất liệu:** `canh-mau.png` đưa cho một phiên chưa đọc phiếu, hỏi hình nào khác cách vẽ với các hình còn lại. Chép câu trả lời vào PR.
- [ ] Che ảnh đi, phần còn lại vẫn là một trang đẹp và đủ nghĩa.
- [ ] Hình vẽ thêm không có chuyển sắc, nhòe, quầng sáng, vân, nét viền, khung khâu đứt nét. Dán lệnh đã dùng để kiểm.
- [ ] Ít nhất một thứ trong ảnh đi tiếp ra ngoài bằng SVG, chỗ nối khớp màu ở 390, 1.440 và 1.920 px.
- [ ] Đủ sáu phần chung ở mục 4 (trang chủ và bộ hình: theo phiếu).
- [ ] **Thử mười giây:** một phiên khác nhìn màn hình đầu rồi nói được thể loại gì, đây là công cụ viết truyện, và nó làm được điều gì.
- [ ] Dưới 220 chữ. Không nhân vật tên riêng, cốt truyện, câu trích, lời thoại, câu hỏi gán cho người viết, mẹo viết.
- [ ] Mọi điều nói về app đúng [bảng tra](../thiet-ke/tai-nguyen/anh/bo-cong-cu/README.md); chỗ đang làm có ghi. `h1`, `title`, mô tả đúng phiếu và mục 6 của README chung.
- [ ] 360, 390, 768, 1.440, 1.920 px: không cuộn ngang, chữ không đè chi tiết của ảnh. Màn hẹp được sắp lại, ảnh có khung cắt riêng.
- [ ] Tương phản chữ từ 4,5 : 1, **đo trên ảnh thật ở chỗ xấu nhất** dưới chữ; dùng được bằng bàn phím; dấu tiếng Việt không bị cắt.
- [ ] Không lỗi ở bảng điều khiển, không gọi mạng; giảm chuyển động, tắt JavaScript, chặn ảnh đều còn dùng được.
- [ ] **Người kiểm:** chủ dự án xem trên máy và điện thoại.

## 7. Prompt

**Làm một phiếu** (thay `P-W85`):

```text
Bạn nhận phiếu P-W85 của trang web Lilikan, công cụ viết truyện dài trên Windows.
Mọi thứ ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Lấy main mới nhất. Không có quyền đẩy thì dừng, báo lại.
Tìm PR đang mở có mã P-W85 ở kho đó; có rồi thì dừng, báo lại. Chưa có thì mở PR nháp ngay.
Đọc trọn ke-sach/dot-7.md và phiếu ke-sach/phieu/P-W85-*.md; ở ke-sach/README.md chỉ đọc mục 3, 5, 6, 8. Mở ke-sach/goc/index.html bằng trình duyệt thật, xem ke-sach/tham-khao/mang-mau.webp và ảnh mẫu phiếu dẫn ở cỡ 100 %. Không xem mẫu đợt 7 của phiếu khác.
Ảnh mẫu CHỈ để học chất liệu và phong cách: không đưa lên trang, không cắt, không vẽ lại cảnh của nó. Tạo cảnh riêng ghi ở phiếu: nhiều nhất một ảnh AI theo mục 2, hoặc vẽ SVG. Phiếu có tên ở ke-sach/anh-duoc-dung/README.md thì được dùng hình dành cho nó thay cho cảnh riêng. Sách, kệ, sơ đồ, biểu tượng, chữ là SVG và HTML do bạn viết: mảng màu mịn, phẳng, hai hoặc ba sắc độ, mép rõ, không viền.
Làm theo thứ tự: ba phác thảo khối lớn quanh cảnh, chụp lại, chọn một, ghi lý do vào PR; rồi tô màu của phiếu; rồi mới thêm chi tiết.
Sau mỗi bước chụp 1.440 và 390 px, tự nhìn lại như người lạ: ảnh và hình vẽ có thành một bức không. Sửa ít nhất ba lượt rồi mới nộp.
Không kể chuyện, không đặt tên nhân vật, không nêu nỗi lo của người viết, không dạy cách viết.
Kết thúc bằng: liên kết PR, ý của hình trong một câu, ô Nghiệm thu nào chưa đạt, câu hỏi cho TL nếu có.
```

**Duyệt,** bằng phiên khác phiên đã làm:

```text
Bạn duyệt PR của phiếu P-W85 ở kho nguyenvanhoang0/lilikan- (dấu gạch ngang ở cuối là một phần của tên). Bạn không phải phiên đã làm PR này.
TRƯỚC KHI đọc phiếu: mở index.html bằng trình duyệt thật ở 1.440 px, nhìn màn hình đầu mười giây, ghi lại: thể loại gì, đây là thứ gì, nó làm được gì, chỗ nào trông như dán ảnh vào.
Rồi mới đọc ke-sach/dot-7.md và phiếu ke-sach/phieu/P-W85-*.md, mở ke-sach/goc/, ke-sach/tham-khao/mang-mau.webp và ke-sach/tham-khao/phong-cach/ để so. Kiểm từng ô ở mục 6 tại 360, 390, 768, 1.440, 1.920 px; đo tương phản chữ trên ảnh ở chỗ xấu nhất; thử bàn phím, giảm chuyển động, tắt JavaScript, chặn ảnh.
Lỗi Chặn: dùng ảnh trong bộ mẫu, hoặc vẽ lại gần giống một ảnh mẫu; sai cảnh; quá một ảnh AI; ảnh có mặt người hay chữ; lớp mờ, nhòe, quầng sáng; khung khâu đứt nét; thiếu phần chung ở mục 4; chữ dưới 4,5 : 1; có nhân vật tên riêng, cốt truyện, mẹo viết; nói quá điều app làm được hoặc thiếu «Đang làm».
Không sửa mã, không gộp. Đăng một Review: dòng đầu «Đạt» hoặc «Cần sửa» kèm commit đủ 40 ký tự; điều đã ghi lúc đầu; rồi mục Chặn, Nên sửa, mỗi mục có cách tái hiện.
Đẹp hay xấu để chủ dự án chọn.
```

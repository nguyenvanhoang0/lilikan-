"""Dựng mau/, phong-nhung/, bảng tương phản và xem-truoc.html. Chạy từ gốc kho: python3 thiet-ke/tai-nguyen/dung.py"""
import base64
from pathlib import Path

HERE = Path(__file__).parent
KEYS = ["nen", "giay", "chu", "chu-phu", "nhan", "chu-tren-nhan", "nhan-hai"]
# Mã thể loại: (mã phiếu, tên, phông tiêu đề, độ đậm, tệp phông, tối, bảng màu)
GENRES = {
    "ky-ao": ("P-W14", "Kỳ ảo", "Grenze Gotisch", 600, "grenze-gotisch", True,
              ["#113836", "#16423f", "#f3e9cf", "#b9cdbf", "#ecb84f", "#14302e", "#f49a7c"]),
    "co-tich": ("P-W15", "Cổ tích", "Bellota", 700, "bellota", False,
                ["#f8d684", "#fff0c9", "#3b1712", "#6a3826", "#ad221b", "#fff4da", "#1c4a70"]),
    "chien-tranh": ("P-W16", "Chiến tranh", "Big Shoulders Stencil Display", 700, "big-shoulders-stencil-display", False,
                    ["#bdb9a3", "#d5d1bd", "#1d1f17", "#3e4035", "#7a2c10", "#f5f0e0", "#36462a"]),
    "trinh-tham": ("P-W17", "Trinh thám", "IBM Plex Mono", 500, "ibm-plex-mono", False,
                   ["#e6eaed", "#ffffff", "#111417", "#4a5157", "#111417", "#ffe14a", "#7b2d8b"]),
    "tinh-cam": ("P-W18", "Tình cảm", "Cormorant Infant", 600, "cormorant-infant", False,
                 ["#f5d5ce", "#fdeeea", "#35203b", "#674763", "#a3284f", "#fff3f0", "#2f4d88"]),
    "vien-tuong": ("P-W19", "Khoa học viễn tưởng", "Chakra Petch", 600, "chakra-petch", True,
                   ["#17132f", "#241e49", "#ece9fa", "#b6afd8", "#d4ee5e", "#17132f", "#f59a7a"]),
    "kinh-di": ("P-W20", "Kinh dị", "Old Standard TT", 700, "old-standard-tt", True,
                ["#191213", "#261c1c", "#eaded1", "#b3a294", "#f0c56a", "#1c1412", "#9fbfb0"]),
    "kiem-hiep": ("P-W21", "Kiếm hiệp", "Charm", 700, "charm", False,
                  ["#cddbdd", "#e9f0f0", "#14191a", "#3f4d50", "#9b2118", "#fff5f0", "#1f5060"]),
}
RANGE = {
    "vietnamese": "U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, "
    "U+0303-0304, U+0306, U+0308-0309, U+031B, U+0323, U+1EA0-1EF9, U+20AB",
    "latin": "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, "
    "U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD",
}


def luminance(color):
    c = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    x, y = sorted((luminance(a), luminance(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def face(family, weight, style, pattern):
    out = []
    for subset, span in RANGE.items():
        data = base64.b64encode((HERE / "phong" / pattern.format(subset)).read_bytes()).decode()
        out.append(
            f'@font-face {{\n  font-family: "{family}";\n  font-style: {style};\n  font-weight: {weight};\n'
            f'  font-display: swap;\n  src: url("data:font/woff2;base64,{data}") format("woff2");\n  unicode-range: {span};\n}}\n'
        )
    return "".join(out)


def main():
    for folder in ("mau", "phong-nhung"):
        (HERE / folder).mkdir(exist_ok=True)
    body = face("Be Vietnam Pro", 400, "normal", "be-vietnam-pro-{}-400-normal.woff2")
    body += face("Be Vietnam Pro", 600, "normal", "be-vietnam-pro-{}-600-normal.woff2")
    body += face("Source Serif 4", "200 900", "normal", "source-serif-4-{}-wght-normal.woff2")
    (HERE / "phong-nhung" / "chung.css").write_text("/* Sinh bằng dung.py. Không sửa tay. */\n" + body, encoding="utf-8")
    cards, faces, rows = [], [], []
    for code, (ticket, name, family, weight, slug, dark, colors) in GENRES.items():
        v = dict(zip(KEYS, colors))
        lines = "\n".join(f"  --{k}: {v[k]};" for k in KEYS)
        (HERE / "mau" / f"{code}.css").write_text(
            f"/* {name}. Sinh bằng dung.py. Không sửa tay. */\n:root {{\n  color-scheme: {'dark' if dark else 'light'};\n{lines}\n"
            f'  --phong-tieu-de: "{family}", serif;\n}}\n', encoding="utf-8")
        display = face(family, weight, "normal", f"{slug}-{{}}-{weight}-normal.woff2")
        if code == "tinh-cam":
            display += face(family, weight, "italic", f"{slug}-{{}}-{weight}-italic.woff2")
        (HERE / "phong-nhung" / f"{code}.css").write_text("/* Sinh bằng dung.py. Không sửa tay. */\n" + display, encoding="utf-8")
        faces.append(display)
        pairs = [("chu", "nen"), ("chu", "giay"), ("chu-phu", "nen"), ("chu-phu", "giay"), ("nhan", "nen"), ("nhan", "giay"),
                 ("chu-tren-nhan", "nhan"), ("nhan-hai", "nen"), ("nhan-hai", "giay")]
        values = [ratio(v[a], v[b]) for a, b in pairs]
        assert min(values) >= 4.5, (code, [f"{a}/{b} {x:.2f}" for (a, b), x in zip(pairs, values)])
        rows.append(f"| {name} | " + " | ".join(f"{x:.1f}".replace(".", ",") for x in values) + " |")
        swatch = "".join(f'<i style="background:{v[k]}"></i>' for k in KEYS)
        cards.append(
            f'<article style="background:{v["nen"]};color:{v["chu"]}"><small style="color:{v["chu-phu"]}">{ticket} · {name}</small>'
            f'<h2 style="font-family:\'{family}\';font-weight:{weight}">Một không gian sáng tác biết ghi nhớ.</h2>'
            f'<b style="background:{v["nhan"]};color:{v["chu-tren-nhan"]}">Sắp có bản thử</b>'
            f'<em style="color:{v["nhan-hai"]}">{family}</em><p>{swatch}</p></article>')
    page = (
        '<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        "<title>Tám hướng màu và phông</title><style>" + body + "".join(faces) +
        "body{margin:0;font-family:'Be Vietnam Pro',sans-serif;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,560px),1fr))}"
        "article{padding:44px 40px;display:flex;flex-direction:column;align-items:flex-start;gap:20px}"
        "h2{margin:0;font-size:54px;line-height:1.15;text-wrap:balance}b{padding:12px 20px;font-size:16px;font-weight:600}"
        "em{font-style:normal;font-size:15px}small{font-size:15px}p{margin:0;display:flex}i{width:44px;height:28px;outline:1px solid rgb(0 0 0/.15)}"
        "</style>" + "".join(cards) + "</html>\n")
    (HERE / "xem-truoc.html").write_text(page, encoding="utf-8")
    print("| Thể loại | Chữ / nền | Chữ / giấy | Chữ phụ / nền | Chữ phụ / giấy | Nhấn / nền | Nhấn / giấy | Chữ trên nhấn | Nhấn hai / nền | Nhấn hai / giấy |")
    print("|---" * 10 + "|")
    print("\n".join(rows))


main()

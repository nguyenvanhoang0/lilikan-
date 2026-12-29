# Lilikan · Trang web

Mã của trang web giới thiệu và tải Lilikan, ứng dụng viết truyện dài chạy ngoại tuyến.

- Phiếu việc, quy tắc, nội dung và bản mẫu ở kho [Lilikan](https://github.com/nguyenvanhoang0/Lilikan/tree/main/docs/web).
- Người mới đọc [AGENTS.md](AGENTS.md) trước.

## Chạy tại máy

Dùng Node.js 24, pnpm 11.25.0 và Python 3. Từ gốc kho chạy hai lệnh sau rồi mở địa chỉ Astro in ra.

```sh
pnpm install --frozen-lockfile
pnpm dev
```

Các trang tiếng Việt ở `/`, dành `/en/` cho bản dịch sau. Trang chủ dùng mẫu dấu tiếng Việt trong Markdown. Các trang Tính năng, Tải và Hỏi đáp mới có tiêu đề.

## Kiểm trước khi mở PR

```sh
pnpm run check
pnpm run lint
pnpm run build
pnpm exec playwright install --with-deps chromium firefox webkit
pnpm run test
```

Chỉ cài trình duyệt lần đầu hoặc khi nâng Playwright. Bộ thử phục vụ `dist/` trên cổng 4173 với CSP đọc từ `dist/_headers` do bước dựng sinh ra. Cấu hình Workers chỉ dùng tệp tĩnh. Dung lượng tính bằng tổng số byte gzip từng phản hồi trước khi cuộn, tính cả mã nội tuyến vào hạn mức JavaScript.

## Đồng bộ màu

Nguồn [tokens.css dòng 82–227](https://github.com/nguyenvanhoang0/Lilikan/blob/4aba9ceb76276fe58f05cf2ec956d802e6106e5b/app/src/lib/ui/token/tokens.css#L82-L227) được lưu nguyên đoạn trong `scripts/tokens.css` để CI không cần truy cập kho app.
Khi đổi phiên bản, chép lại các khối màu trước truy vấn chế độ tối, cập nhật mã commit và đối chiếu hàm sinh với `docs/web/tai-nguyen/dung.py`. Chạy `scripts/sync-tokens`, so `src/styles/mau-sac.css` với `docs/web/tai-nguyen/mau-sac.css` cùng phiên bản. Không sửa tay tệp sinh.

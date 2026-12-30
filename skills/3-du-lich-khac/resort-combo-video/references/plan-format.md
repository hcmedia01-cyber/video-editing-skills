# plan.json

Mọi mốc thời gian tính bằng giây trên đồng hồ của video cuối, trùng với `voice/timeline.json` (lời bắt đầu ở giây 2,0).

| Khoá | Ý nghĩa |
|---|---|
| `end` | Tổng thời lượng video. Thường bằng thời điểm lời kết thúc + khoảng 4 giây |
| `xf` | Độ dài tan cảnh vào mỗi shot (0,27 giây) |
| `shots` | `[bắt đầu, tên clip trong assets/, điểm vào trong clip]`. Thêm phần tử thứ 4 là `top` (px) khi clip là video **ngang**: clip được đặt thành thẻ khung vàng 1000×558 trên nền chính nó làm mờ. Mẫu dùng 300 ở cảnh có tiêu đề/phụ đề dưới, 600 ở cảnh giữa |
| `subs` | `[bắt đầu, chữ]`, mỗi câu kéo dài tới câu sau. `**chữ**` hiện màu vàng: từ khoá giá, tên resort, ưu đãi |
| `sub_end` | Lúc câu phụ đề cuối tắt |
| `tags` | `[bắt đầu, kết thúc, CHỮ IN HOA]`: nhãn chương đỏ dưới logo, khoảng 6 nhãn cho 85 giây |
| `title` | Hook: `eyebrow` (chữ nhỏ giãn cách), `big` (tên resort, Playfair 150px), `sub` (nghiêng), `price` (`**` = vàng đậm) |
| `title_end` | Lúc hook tắt, ngay trước câu phụ đề đầu tiên |
| `end_card`, `end_text`, `phone` | Màn kết: "Đặt phòng ngay" + nút vàng có số điện thoại |
| `logo` | `main` / `sub`, ví dụ "TÊN" / "CÔNG TY" |
| `vo_start`, `vo_end` | Lời bắt đầu/kết thúc; nhạc tự giảm xuống `music_duck` trong khoảng này |
| `music_loud`, `music_duck` | Âm lượng nhạc khi không có lời / dưới lời (0,28 / 0,04) |

## Cách đặt cảnh
- Mỗi cảnh bắt đầu ở từ đầu tiên của ý mà nó minh hoạ, lấy mốc từ `timeline.json`. Một cảnh dài khoảng 1,5–3 giây.
- Phần hook (0–8,9 giây): khoảng 4 cảnh đẹp nhất (hồ bơi vô cực nhìn ra biển, flycam, phòng view biển).
- Không lặp một đoạn clip quá 2 lần. Cùng một clip thì phải dùng điểm vào khác nhau.
- Màn kết phải là nền đẹp, ít chi tiết để chữ dễ đọc.

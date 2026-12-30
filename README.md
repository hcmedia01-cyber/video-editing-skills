# Bộ skill dựng video: nói trước ống kính và du lịch

Skill dựng video dọc 9:16 cho Claude/Codex, xếp theo hai nhóm chính. Mỗi mẫu là một skill riêng, cài và gọi riêng được.

**[Tải toàn bộ (ZIP)](https://github.com/hcmedia01-cyber/video-editing-skills/archive/refs/heads/main.zip)** · [Tất cả bản tải](https://github.com/hcmedia01-cyber/video-editing-skills/releases)

```text
skills/
  1-video-noi-truoc-ong-kinh/   noi-1-studio-trang-do · noi-2-nhip-nhanh · noi-3-do-hoa-dong · noi-4-phu-de-karaoke · noi-5-hanta
  2-video-du-lich/              du-lich-1-vang-navy · du-lich-2-nhip-tiktok · du-lich-3-kinh-mo
  3-du-lich-khac/               tour-itinerary-video · tour-ad-vertical · itinerary-overlay-video
                                hop-tac-khach-san · resort-combo-video · buu-thiep-giang-sinh
```

## 1. Video nói trước ống kính

Gửi video quay mình nói. Skill tự chép lời bằng Whisper, cắt khoảng lặng, rồi thêm chữ, phụ đề, đồ hoạ và cảnh chèn bám theo lời nói.

### Mẫu 1 · Studio Trắng Đỏ — `noi-1-studio-trang-do`
Tách người (giữ cả ghế) đặt lên phông studio sáng, xen cảnh văn phòng thật; từ khoá đỏ hiện từng ký tự, thẻ ảnh, nhãn, checklist và tiếng ting theo lời. Hợp video giới thiệu sự kiện, khoá học hoặc dịch vụ. Dựng bằng HyperFrames; `setup.sh` tải mô hình tách người RVM và tách ghế SAM 2.1 (cần Python 3.10+, tách ghế cần Mac Apple Silicon).

### Mẫu 2 · Nhịp Nhanh — `noi-2-nhip-nhanh`
Hợp reel quảng cáo cần giữ người xem tới cuối. Dựng bằng HyperFrames.

### Mẫu 3 · Đồ Hoạ Động — `noi-3-do-hoa-dong`
Hợp giải thích khái niệm, so sánh, video thương hiệu chỉn chu. Dựng bằng HyperFrames.

### Mẫu 4 · Phụ Đề Karaoke — `noi-4-phu-de-karaoke`
Nhẹ và nhanh nhất. Hợp video dài, phỏng vấn, podcast cắt ngắn. Dựng bằng Remotion.

### Mẫu 5 · Hanta — `noi-5-hanta`
Dựng đúng bố cục và chuyển động của video Hanta AI. Dựng bằng Remotion.

## 2. Video du lịch

Gửi lịch trình hoặc poster tour. Skill viết lời đọc, lồng giọng VieNeu, tìm source TikTok sạch chữ, rồi dựng video dọc khoảng 55 giây: thẻ ngày, bản đồ mini, thanh tiến độ, khung "Tour đã gồm", phụ đề và màn kết giá. Ba mẫu dùng chung một `job.json`, chỉ khác hình thức. Dựng bằng HyperFrames.

### Mẫu 1 · Vàng Navy — `du-lich-1-vang-navy`

### Mẫu 2 · Nhịp TikTok — `du-lich-2-nhip-tiktok`

### Mẫu 3 · Kính Mờ — `du-lich-3-kinh-mo`

## 3. Du lịch khác

| Skill | Dùng khi |
|---|---|
| `tour-itinerary-video` | Video ngang 16:9 giới thiệu tour theo lịch trình (mẫu Cửu Trại Câu V6, Remotion) |
| `tour-ad-vertical` | Quảng cáo tour dọc theo công thức AIDA, giọng VieNeu, thẻ giá, lịch khởi hành (mẫu Nam Ninh 3N2Đ, Remotion) |
| `itinerary-overlay-video` | Đã có video sạch chữ kèm giọng đọc, chỉ cần chèn đồ hoạ lịch trình (mẫu Vietnam 10 ngày, HyperFrames) |
| `hop-tac-khach-san` | Nhân sự nói trước ống kính tại khách sạn: chữ khối vàng có sóng xanh, phụ đề Việt–Anh, cặp logo hai bên có vệt sáng lướt (HyperFrames) |
| `resort-combo-video` | Quảng cáo combo resort 80–95 giây có giọng đọc, nhãn chương, giá và nút đặt phòng (HyperFrames) |
| `buu-thiep-giang-sinh` | Video chúc Giáng sinh cho cả đội khoảng 22 giây: khung con tem, cành thông, tuyết, dấu bưu điện (HyperFrames) |

## Cài đặt

Giải nén ZIP, mở Terminal tại thư mục vừa giải nén (nơi có README.md), rồi chạy:

```bash
python3 scripts/validate_package.py
python3 scripts/install.py --target claude
```

Hoặc dùng Git:

```bash
git clone https://github.com/hcmedia01-cyber/video-editing-skills.git
cd video-editing-skills
python3 scripts/install.py --target claude
```

- Chỉ cài một nhóm: `--skill 1-video-noi-truoc-ong-kinh` (hoặc `2-video-du-lich`, `3-du-lich-khac`).
- Chỉ cài một mẫu: `--skill noi-2-nhip-nhanh`.
- Dùng `--target codex` hoặc `--target agents` cho môi trường khác.
- Đã có bản cũ thì thêm `--replace`; script sao lưu trước khi thay.

Sau khi cài, chạy `setup.sh` của từng skill một lần, ví dụ `bash ~/.claude/skills/noi-2-nhip-nhanh/scripts/setup.sh`, rồi `doctor.sh` để kiểm tra. Skill trong nhóm 1 và 2 cần Mac chip Apple (mlx-whisper; nhóm du lịch thêm giọng VieNeu), Node.js 20+ và FFmpeg.

Gọi skill bằng câu như:

```text
Dùng $noi-2-nhip-nhanh dựng video nói trước máy quay của tôi.
Dùng $du-lich-2-nhip-tiktok dựng video tour dọc theo lịch trình này.
```

Cập nhật: `git pull --ff-only` rồi `python3 scripts/install.py --target claude --replace`.

**Bản 1.7.0:** Thêm 3 mẫu trong nhóm 3: `hop-tac-khach-san`, `resort-combo-video`, `buu-thiep-giang-sinh`. Ví dụ dùng tên hư cấu; giá, số điện thoại và logo đối tác để trống cho bạn điền.

**Bản 1.6.0:** Mẫu 1 Chữ Vàng (`noi-1-chu-vang`) đã gỡ, thay bằng `noi-1-studio-trang-do`.

**Đổi tên từ bản 1.4.0:** `talking-head-editor` tách thành `noi-1` tới `noi-4`; `talking-head-reference-editor` đổi thành `noi-5-hanta`; `tour-itinerary-daily` tách thành `du-lich-1` tới `du-lich-3`. Bản cài cũ trên máy vẫn chạy, nhưng không được cập nhật nữa.

## Không có trong gói

Video người nói, footage TikTok, nhạc nền, file clone giọng, mô hình TTS/Whisper, khoá API. Các file đó là đầu vào tự cung cấp hoặc do `setup.sh` tải về.

## Kiểm thử kỹ thuật

```bash
python3 -m pip install -r tests/requirements.txt
python3 tests/make_fixtures.py /tmp/video-skills-test
python3 skills/1-video-noi-truoc-ong-kinh/noi-5-hanta/scripts/render.py /tmp/video-skills-test/hanta-smoke --setup-only
python3 skills/1-video-noi-truoc-ong-kinh/noi-5-hanta/scripts/render.py /tmp/video-skills-test/hanta-smoke test.mp4
python3 skills/3-du-lich-khac/tour-itinerary-video/scripts/render.py /tmp/video-skills-test/tour-smoke test.mp4
python3 tests/test_validation.py /tmp/video-skills-test
```

Các fixture chỉ là màu, pattern và tone tổng hợp. Sau kiểm kỹ thuật vẫn cần kiểm nội dung, vị trí người, chữ và âm thanh của từng job thực tế. Đã kiểm trên macOS Apple Silicon; chưa thử Windows/Linux. Mỗi nơi sử dụng tự xác minh quyền tư liệu và điều kiện giấy phép Remotion. Xem [thành phần bên thứ ba](docs/THIRD_PARTY.md) và [kiểm toán](docs/AUDIT.md).

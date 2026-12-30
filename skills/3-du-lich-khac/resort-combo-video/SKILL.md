---
name: resort-combo-video
description: Dựng video quảng cáo combo resort/khách sạn dọc 9:16 (Reels/TikTok, 80–95 giây) bằng HyperFrames theo mẫu combo nghỉ dưỡng đã duyệt - hook tiêu đề Playfair sang trọng, logo đỏ đô, nhãn chương, phụ đề hộp tối từ khoá vàng, giọng nữ VieNeu (Đoan Trang), cảnh khách gửi + TikTok nhiều like sạch chữ, video phòng ngang đặt thành thẻ khung vàng trên nền mờ, màn kết "Đặt phòng ngay" + số điện thoại. Dùng khi người dùng gửi thông tin giá/ưu đãi của một resort, khách sạn, villa hay combo nghỉ dưỡng và muốn có video quảng cáo dọc có lồng tiếng. Khác hop-tac-khach-san (có người nói trước ống kính, không lồng tiếng).
---

# Video quảng cáo combo resort dọc (combo nghỉ dưỡng)

Mẫu: `examples/mau/` (resort hư cấu, giá và số điện thoại để trống; mốc thời gian lấy từ video 85,3 giây, 1080×1920, 36 cảnh, 26 câu phụ đề, 6 nhãn chương). Đọc file `plan.json` của mẫu trước khi viết plan mới, rồi thay toàn bộ tên, giá, ngày, giờ xe và liên hệ bằng thông tin người dùng gửi.

## Cấu trúc một job

```
job-<ten-resort>/
  source/khach-gui/ cảnh khách gửi (ưu tiên số 1)
  source/raw/       cảnh TikTok tải về (<id>.mp4)
  source/screen/    kết quả lọc chữ (report.json + dải ảnh)
  voice/            script.json, takes/, analysis.json, pick.json, narration.wav, timeline.json
  plan.json         cảnh, phụ đề, nhãn, tiêu đề, màn kết
  hyperframes/      dự án HyperFrames (assets/, index.html sinh ra)
  work/             file tạm, ảnh kiểm tra
  out/              bản render
```

## Quy trình

Cài một lần bằng `bash scripts/setup.sh`, kiểm tra bằng `bash scripts/doctor.sh`. Tạo job bằng `bash scripts/new_job.sh job`. `TTS` = `~/.tour-ad-video/tts/bin/python`, `ASR` = `~/.tour-ad-video/asr/bin/python`.

### 1. Lời thoại
- Lấy giá, ưu đãi, điều kiện, giờ xe, liên hệ đúng như người dùng gửi. Không tự thêm ưu đãi.
- Bố cục: hook gọi thẳng nhu cầu và giá ("Du lịch nghỉ dưỡng biển [địa danh], ở [tên resort] mà chỉ [giá] một đêm…") → tiện ích → giá phòng/villa → ưu đãi trẻ em, phụ thu → xe đưa đón, số ghế có hạn → cách nhắn báo giá → gọi số điện thoại → câu chốt có tên resort và đơn vị.
- Video khoảng 85–95 giây thì cần khoảng 380–400 âm tiết.
- Viết `voice/script.json`: mỗi câu có `id`, `tts`, `pause`. Trong `tts`, viết số bằng chữ ("hai triệu", "hai mươi hai tháng mười hai"), số điện thoại đọc từng cụm ("không chín x x, x x x, x x x x"), tên nước ngoài phiên âm theo cách đọc Việt, "Ms" viết "Mít". Xem `examples/mau/script.json`.

### 2. Lồng tiếng (VieNeu + Whisper)
Claude không nghe được, nên tạo nhiều bản rồi để Whisper chấm:
```bash
$TTS scripts/voice_generate.py job/voice 4      # 4 bản mỗi câu
$ASR scripts/voice_analyze.py job/voice    # xếp hạng bản đọc đúng chữ
$ASR scripts/voice_assemble.py job/voice  # narration.wav + timeline.json
```
- Giọng mặc định là `"Đoan Trang"` (nữ nhẹ nhàng). Đổi ở `script.json` khi người dùng chọn giọng khác.
- Câu nào điểm `match` dưới khoảng 0,95 thì tạo thêm bản (`voice_generate.py job/voice 8 s07`) rồi phân tích lại đúng câu đó.
- Muốn chọn tay thì ghi `voice/pick.json`; không có file này thì lấy bản điểm cao nhất.
- `timeline.json` chứa mốc từng từ. Mọi mốc cảnh, phụ đề, nhãn đều lấy từ đây.

### 3. Source
- **Ưu tiên cảnh khách gửi** (`source/khach-gui/`). Chọn cảnh đẹp, sang, đắt tiền nhất của resort. Chỉ khi thiếu (thường là villa, trong phòng) mới tìm thêm trên TikTok.
- TikTok: lấy 10–20 video **nhiều like** đúng tên resort. Xem lượt like bằng `yt-dlp --skip-download --print "%(like_count)s|%(description).70s"`, rồi tải bằng `yt-dlp -f "bv*+ba/b" -o "raw/%(id)s.%(ext)s"`.
- Lọc chữ: `python3 scripts/screen_text.py source/raw/*.mp4 --out source/screen`. Chỉ dùng đoạn trong `clean_ranges` (không có caption, sticker, watermark, giá của đối thủ). Chữ có sẵn trong cảnh như biển tên resort thì giữ được.
- Clip TikTok dạng montage có điểm cắt khoảng mỗi giây. Chạy scene detect (`select='gt(scene,0.25)'`) để không cảnh nào vắt qua điểm cắt gốc.
- Chuyển clip vào `hyperframes/assets/` bằng `ffmpeg -vf "fps=30,format=yuv420p" -c:v libx264 -crf 16 -preset veryfast -an`. Đặt tên ngắn, trùng với tên trong `plan.json`.

### 4. Plan và build
- Đặt vào `hyperframes/assets/`: `narration.wav`, `music.wav` (nhạc nền người dùng gửi, hoặc nhạc miễn phí như Mixkit), `waves.wav` (tiếng sóng cho 2,6 giây đầu, không bắt buộc).
- Viết `plan.json` theo mẫu. Định dạng chi tiết ở [references/plan-format.md](references/plan-format.md).
- Build: `python3 scripts/build.py job`, sau đó vào `job/hyperframes` chạy `npx --yes hyperframes@0.9.18 lint`.
- Thông số chữ, màu, vị trí đã đo sẵn ở [references/style.md](references/style.md). Sửa CSS trong `job/hyperframes/template.tpl`, không sửa `index.html`.

### 5. Kiểm tra và render
- Xem nhanh bằng `npx --yes hyperframes@0.9.18 snapshot --at 7.5,28,49`. Mở ảnh xem từng mốc vừa sửa.
- Các vòng sửa chỉ xuất bản nháp. Bản xịn chỉ render một lần khi người dùng chốt:
```bash
bash scripts/render.sh job draft <tên>   # out/<tên>-nhap-720p.mp4
bash scripts/render.sh job final <tên>   # out/<tên>-1080p.mp4
```
- Bản 1080p quá nặng để gửi qua chat thì nén thêm bản nhẹ: `ffmpeg -i in.mp4 -c:v libx264 -crf 23 -preset medium -c:a copy -movflags +faststart out-nhe.mp4`.
- QC: tách 2 khung mỗi giây rồi chạy OCR (`scripts/ocr_frames.swift`, biên dịch bằng `swiftc -O`). Tìm chữ lạ như `@`, `tiktok`, `copyright`, số điện thoại khác. Đo âm lượng bằng `volumedetect`.

Các lỗi người dùng đã bắt sửa ở [references/lessons.md](references/lessons.md). Đọc trước khi chọn cảnh.

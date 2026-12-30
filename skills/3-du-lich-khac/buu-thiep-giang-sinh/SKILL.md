---
name: buu-thiep-giang-sinh
description: Dựng video chúc Giáng sinh và năm mới dọc 9:16 dài khoảng 22 giây theo mẫu "Bưu thiếp Giáng sinh" - clip quay cả đội nằm trong khung con tem, nền đỏ, xanh thông và kem, cành thông có quả châu đung đưa, đèn nhấp nháy, tuyết rơi, chữ viết tay Playball, dấu bưu điện đóng cộp ở cảnh kết, cắt cảnh theo nhịp nhạc. Dùng khi người dùng gửi clip đội nhóm, văn phòng, cửa hàng và muốn video chúc Noel, Giáng sinh, Merry Christmas, Season's Greetings, kể cả khi chỉ nói "làm video Giáng sinh cho công ty". Render bằng HyperFrames, không cần lồng tiếng.
---

# Bưu thiếp Giáng sinh

Video có đúng 6 cảnh. Kịch bản mẫu: `examples/mau/kich-ban.json`. `SK` là thư mục skill này.

| Cảnh | Nền | Khung | Chữ mẫu |
|---|---|---|---|
| 1 | Đỏ | Một con tem lớn | Merry Christmas |
| 2 | Tràn màn hình | Không khung | A little joy / from our office |
| 3 | Xanh thông | Một con tem lớn | From our family to yours |
| 4 | Đỏ | Một con tem lớn | Thank you, travellers |
| 5 | Xanh thông | Một con tem lớn | wherever you are |
| 6 | Kem | Ba con tem, dấu bưu điện, logo, liên hệ | Merry Christmas / and a Happy New Year |

## Làm việc
```bash
bash $SK/scripts/setup.sh                 # một lần; doctor.sh để kiểm tra
bash $SK/scripts/new_job.sh <job>         # rồi chép clip vào source/, nhạc vào music/bgm.mp3
python3 $SK/scripts/build.py <job>        # sau mỗi lần sửa kich-ban.json
bash $SK/scripts/render.sh <job> draft <tên>   # 720p để duyệt
bash $SK/scripts/render.sh <job> final <tên>   # 1080p, chỉ khi người dùng đã chốt
```

### 1. Xem hết clip trước khi chọn
Xuất ảnh 2 hình/giây cho từng clip và ghi lại: ai có mặt, đoạn nào rung, đoạn nào lia nhanh, đoạn nào có người che ống kính.
```bash
ffmpeg -i clip.mp4 -vf "fps=2,scale=240:-1,tile=8x3" -frames:v 1 sheet.jpg
```
- **Điểm danh đủ người.** Đếm số người trong phòng, bảo đảm ai cũng xuất hiện rõ mặt ít nhất một lần, kể cả người đứng ở góc. Thiếu thì kéo dài video thêm.
- Bỏ đoạn rung, đoạn lia nhanh và đoạn mọi người chưa sẵn sàng.
- Mỗi cảnh một góc quay, không lặp cảnh.
- Cảnh kết phải có mặt người đang cười và vẫy tay, chia ba con tem: nhóm giữa, góc trái, góc phải.

### 2. Viết `kich-ban.json`
| Khoá | Ý nghĩa |
|---|---|
| `moc` | 7 mốc giây: đầu mỗi cảnh và điểm kết thúc. Mốc mẫu khớp "We Wish You a Merry Christmas" 158 BPM, nhịp 3/4 |
| `o_nhip` | Độ dài một ô nhịp (giây). Dấu bưu điện đóng sau đầu cảnh 6 đúng một ô nhịp |
| `canh` | 5 cảnh đầu: `src`, `tu` (giây bắt đầu trong clip), `toc_do`, `phong` (phóng to), `sang` (gamma), `x`/`y` (vị trí khung cắt, 0 đến 1) |
| `tem_cuoi` | 3 clip cho cảnh 6: tem lớn, tem dưới trái, tem dưới phải |
| `chu`, `dau` | Chữ từng cảnh và chữ trên dấu bưu điện |
| `logo` | Tên file trong `hyperframes/assets/`, dùng logo màu vì nền kem |
| `web`, `lien_he` | Thay bằng thông tin thật do người dùng cung cấp |
| `tieng_canh_1` | `true` để giữ tiếng hô thật của cảnh 1; `false` nếu clip không có tiếng |

- Chạy chậm chỉ dùng đúng `0.5` với clip 60 fps. Clip 30 fps thì để `1`, nếu không hình sẽ khựng.
- Tiêu đề nằm trên một dòng, không quá khoảng 24 ký tự. Phông Playball có dấu tiếng Việt.
- Đổi nhạc thì đo lại nhịp, đặt `moc` đúng đầu ô nhịp và sửa `o_nhip` = 60 / BPM × số phách trong một ô.

### 3. Nhạc
Gói không kèm nhạc. Dùng bài người dùng gửi, hoặc nhạc Giáng sinh miễn phí ở Mixkit. Nhạc lấy từ TikTok có thể vướng bản quyền khi chạy quảng cáo: báo cho người dùng.

## Soát trước khi gửi
1. Xem khung hình giữa mỗi cảnh và ngay sau mỗi lần cắt.
2. Chữ, tuyết và đồ trang trí không che mặt ai.
3. Chỉ cân sáng, cân màu. Không sửa khuôn mặt, dáng người hay quần áo.
4. Vào cảnh chỉ trượt nhẹ, không nảy, không nháy trắng.
5. Năm trên dấu bưu điện và câu chúc năm mới đúng; website, số liên hệ đúng.
6. Âm lượng khoảng −14 LUFS.

Sửa màu và vị trí trong `hyperframes/template.tpl`, sửa chuyển động trong `hyperframes/chuyen-dong.js` của job. Không sửa `index.html` vì `build.py` ghi đè.

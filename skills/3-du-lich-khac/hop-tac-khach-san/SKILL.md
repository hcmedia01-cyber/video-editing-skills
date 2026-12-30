---
name: hop-tac-khach-san
description: Dựng video dọc 9:16 giới thiệu hợp tác giữa công ty du lịch và khách sạn, từ clip nhân sự nói trước ống kính cộng cảnh quay khách sạn. Kiểu phim di sản hàng không - chữ khối Montserrat vàng có sóng xanh quét trong lòng chữ, phụ đề song ngữ Việt đậm và Anh mảnh, nhãn địa điểm hai vạch vàng, cặp logo góc trái có vệt sáng vàng lướt qua, thẻ kết xanh ngọc đậm, nhạc tự nhỏ dưới giọng. Dùng khi người dùng gửi video nhân sự nói tại khách sạn, resort, nhà hàng, du thuyền và muốn chèn cảnh, logo hai bên, phụ đề, hoặc nói "video đối tác", "video hợp tác khách sạn". Khác resort-combo-video (quảng cáo giá có lồng tiếng, không có người nói). Render bằng HyperFrames.
---

# Video hợp tác khách sạn (kiểu di sản, song ngữ)

Kịch bản mẫu: `examples/mau/kich-ban.json` (khách sạn hư cấu). `SK` là thư mục skill này, `ASR=~/.tour-ad-video/asr/bin/python`.

```bash
bash $SK/scripts/setup.sh                                  # một lần, Mac chip Apple; doctor.sh để kiểm tra
bash $SK/scripts/new_job.sh <job>                          # rồi chép clip vào source/, nhạc vào music/bgm.mp3
bash $SK/scripts/lam_sach_giong.sh <job> nguoi-noi.mp4     # -> work/giong.wav
$ASR $SK/scripts/chep_loi.py <job>                         # -> work/loi.json, mốc từng từ
$ASR $SK/scripts/do_chu.py "ĐỊA DANH" "TÊN" "KHÁCH SẠN"    # -> khối "mo" vừa bề ngang
python3 $SK/scripts/build.py <job>                         # sau mỗi lần sửa kich-ban.json
bash $SK/scripts/render.sh <job> draft <tên>               # 720p để duyệt
bash $SK/scripts/render.sh <job> final <tên>               # 1080p, chỉ khi người dùng đã chốt
```

## 1. Nghe lời và chọn cảnh
- Đọc lại `loi.json` theo ngữ cảnh. Whisper hay nghe sai tên riêng và giá ("500 ca" là 500K), và đôi khi tự bịa câu "hãy subscribe" ở đoạn im lặng: xoá câu đó.
- Chỗ nghe không rõ (giá theo khách hay theo phòng, tên người) thì ghi trung tính và **báo người dùng**, không đoán.
- Xuất ảnh 1–2 hình/giây cho từng clip khách sạn. Chọn cảnh khớp lời: nói phòng thì hiện phòng, nói bữa sáng thì hiện đồ ăn, nói hồ bơi thì hiện hồ bơi.
- Cảnh mở đầu phải tĩnh, thoáng (mặt tiền, flycam, vịnh), vì tiêu đề lớn nằm trên đó. Nền rối thì chữ không đọc được.
- Xen kẽ người nói và cảnh khách sạn, mỗi cảnh 2–3,5 giây. Không dùng một đoạn hai lần.
- Bỏ cảnh có caption, logo hoặc số điện thoại của bên khác.

## 2. Viết `kich-ban.json`
| Khoá | Ý nghĩa |
|---|---|
| `canh` | Danh sách cảnh nối tiếp: `src`, `in` (giây bắt đầu trong clip), `d` (dài), `g` (màu), `speed`, `crop` (bộ lọc crop của FFmpeg), `zoom` [đầu, cuối] |
| `giong` | Đoạn giọng giữ lại: `in`, `out` trong `work/giong.wav`, `t` là lúc phát trong video |
| `phude` | `t`, `out`, `vi`, `en`. Mốc = mốc trong `loi.json` + (`giong.t` − `giong.in`) |
| `nhan` | Nhãn địa điểm: `t`, `d`, `vi`, `en` |
| `chuong` | Chữ khối lớn nhấn ý: `to` (dòng to, dưới 9 ký tự), `nho`, `x`, `y`, `s` (cỡ) |
| `mo` | Tiêu đề mở đầu, lấy từ `do_chu.py` |
| `logo`, `logo_tu` | File logo trong `hyperframes/assets/` và giây logo bắt đầu hiện |
| `nhac` | `file`, `in`, `db`. Nhạc tự nhỏ dưới giọng |
| `the`, `ket` | Câu chốt Việt/Anh, website; độ dài thẻ kết |

- **Khớp khẩu hình:** cảnh người nói để **trống `in`**, `build.py` tự tính theo `giong`. Người nói phải lấy từ cùng video với `giong.wav`.
- **Màu `g`:** `mat` cho người nói trong nhà, `sang` cho cảnh thường, `toi` cho phòng thiếu sáng, `xem` cho ngoại cảnh trời âm u (thêm sắc trời ấm).
- Phụ đề, nhãn và chữ khối không che mặt. Chữ khối chỉ đặt ở cảnh có khoảng trống phía trên.

## 3. Logo và nhạc
- Logo đặt góc **trên bên trái**, dùng bản trắng nền trong (PNG hoặc SVG). Thay `doi-tac.svg` bằng logo đối tác do người dùng cung cấp; đơn vị khác VNExpress Tour thì thay cả `vne-trang.png` và `v-mark.png`.
- Vệt sáng vàng lướt logo mình trước, logo đối tác sau 0,5 giây, lặp lại mỗi 4,6 giây.
- Thẻ kết giữ nền xanh ngọc đậm. Nền trắng làm vệt sáng xoá mất chữ trên logo.
- Gói không kèm nhạc. Dùng nhạc người dùng gửi, hoặc nhạc piano và dàn dây miễn phí ở Mixkit.

## 4. Soát trước khi gửi
1. Khẩu hình khớp tiếng ở đầu và cuối mỗi đoạn người nói.
2. Phụ đề đúng lời, không ngắt giữa tên riêng; tiếng Anh đúng nghĩa.
3. Giá, tên khách sạn, hạng phòng đúng lời nói hoặc đúng tài liệu người dùng gửi.
4. Giọng nghe rõ trên nhạc. Âm lượng khoảng −14 LUFS.
5. Không sửa khuôn mặt, dáng người hay quần áo của người trong video.

Sửa màu, vị trí trong `hyperframes/template.tpl` của job. Không sửa `index.html` vì `build.py` ghi đè.

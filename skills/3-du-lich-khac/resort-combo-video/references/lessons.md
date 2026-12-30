# Những lần người dùng đã bắt sửa

- **Không dùng cảnh ghép 4 khung** (collage, split screen). Mỗi lúc chỉ một cảnh toàn màn hình.
- **Video phòng dạng ngang**: không crop cho đầy màn dọc. Đặt thành thẻ khung vàng trên nền chính nó làm mờ (`shots[i][3]` = top), vừa dễ nhìn vừa đẹp.
- **Hook phải sang trọng**: tên resort to bằng Playfair, có gạch trang trí, viên giá. Không để thừa gạch kẻ trên đầu tiêu đề.
- Hook nhắm thẳng từ khoá "du lịch nghỉ dưỡng" + địa danh + giá.
- **Cảnh phải khớp lời**: lời nói villa thì hiện villa, nói phòng view biển thì hiện phòng có ban công nhìn biển, nói xe đưa đón thì hiện xe. Thiếu cảnh thì tìm thêm trên TikTok, đừng lấy cảnh gần giống.
- **Ưu tiên cảnh đẹp, đắt tiền nhất** từ source khách gửi; source khách gửi mới hơn thì thay vào chỗ của source cũ.
- Một số cảnh bị lặp 2–3 lần thì người dùng sẽ bắt thay. Kiểm tra trùng trước khi render.
- Clip TikTok có watermark góc dưới (tên tài khoản, "copyright") trong nhiều khung. Cắt OCR vùng đáy (`crop=1080:500:0:1300`) để kiểm tra trước khi chọn đoạn.
- Lọt cảnh selfie khi chọn điểm cắt từ bảng ảnh 1 khung/giây: dùng scene detect, xem lại ở 10 khung/giây quanh điểm cắt.
- Phụ thu cuối tuần, điều kiện "tùy tình trạng ghế trống": nói đúng như khách gửi, không bỏ bớt.
- Chưa chốt thì chỉ xuất bản nháp. Khi đã chốt mới render bản xịn + bản nhẹ, rồi xoá các bản cũ.

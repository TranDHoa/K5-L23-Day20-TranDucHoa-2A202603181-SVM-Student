# Các bước còn cần xác nhận (không bỏ qua)
1. Xác nhận coach chấp nhận biến thể 10 clip × 20 frame, hai overlap; lấy mã phiên/pool thật và tạo session.md. Repo hiện yêu cầu 50 frame/clip.
2. Xác nhận 3 CR và trạng thái gửi/duyệt. Nếu chưa duyệt, giữ guideline_v1.pdf giống quy tắc v0 theo SUBMISSION.md. Bản thử nghiệm đầy đủ lưu trong local_review.
3. Chốt Gold thực sự độc lập; bản hiện có giống Ann3. Rà 8 clip riêng: tệp trong v1 chỉ là bản v0 gần nhất, không có bằng chứng sửa theo v1.
4. Mở local_review/qc2_to_review.csv; kiểm từng nhãn trên CVAT, ghi mã/mức/Rule ID đúng, chép dòng đã xác nhận vào submission/qc2_sheet.csv. File chính thức hiện chỉ có header để không tính mẫu chưa kiểm là PASS. 80 mẫu được kiểm hình học/schema tự động, không phải 80 mẫu QC2 hoàn chỉnh. Chọn lại mẫu nếu XML cuối thay đổi.
5. Bổ sung nguồn c02/c06/c07/c08 và xác nhận quyền sử dụng tất cả clip; kiểm quyền riêng tư. Không đẩy raw, frames, ảnh inference, model, zip cũ hoặc local_review lên fork public nếu chưa có quyền.
6. Chạy script chính thức trong fork; không đổi tên clip/session giả. Chạy riêng c09 và c10 theo phạm vi coach xác nhận. Nếu script chỉ hỗ trợ tối đa 3 annotator thì báo coach, không tự cắt c09.
7. TEAM.md: xác nhận tên GitHub và vai vòng 1/2; exit_ticket_retro.md là gợi ý người làm xác nhận, không phải kết quả form.
8. Cập nhật present.pdf nếu số liệu hoặc quyết định thay đổi; không nộp như Release.

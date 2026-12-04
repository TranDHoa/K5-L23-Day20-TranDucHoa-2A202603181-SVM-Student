# Báo cáo pre-label — Task 2

Model khai báo trong prelabel_demo.py: YOLO26n (`yolo26n.pt`), conf=0,25, ByteTrack, lọc COCO id 9 (traffic light), 11 (stop sign; ánh xạ của nhóm sang traffic_sign nên không bao phủ mọi loại biển). Hai clip c04 và c10, mỗi clip 20 frame.

| Clip | Track model | Track bản gán tay | Track đèn/biển trong bản gán tay |
|---|---:|---:|---:|
| c04 (clip riêng) | 0 | 22 | 6 |
| c10 (overlap, thử thêm) | 0 | 6 | 3 |

Cả hai XML pre-label rỗng. Không có ID track để review; accept/edit/delete = 0 track, tỷ lệ N/A vì mẫu số 0. Không có bằng chứng log để xác định do detector, tracker hay script. Bản gán tay c04 được lưu làm đối chiếu, không giả là bản review trực tiếp từ model. Sáu track biển trong c04 không được model xuất ra (thiếu bao phủ so với bản gán tay, không khẳng định ground truth).

Quyết định: không dùng pre-label rỗng cho Round 1; ưu tiên gán tay và kiểm tra model/tracker. Không báo cáo tiết kiệm thời gian khi chưa đo.

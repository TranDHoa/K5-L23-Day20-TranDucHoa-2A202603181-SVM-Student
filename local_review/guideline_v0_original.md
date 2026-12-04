# GUIDELINE GÁN NHÃN ROAD/SVM — V0

- **Phiên bản:** v0
- **Ngày:** 04/12/2026
- **Nhóm:** …
- **Người viết:** Trần Đức Hòa
- **Tài liệu tham chiếu:** Guideline Road v2.0
- **Dữ liệu:** 10 clip giao thông Việt Nam, 200 frame, 5 FPS.
- **Công cụ:** CVAT.
- **Định dạng xuất:** CVAT for video 1.1.

## 1. Mục tiêu

Xây dựng bộ dữ liệu gán nhãn các phần tử đường phục vụ hệ thống ADAS/SVM, bảo đảm chính xác về hình học, thuộc tính và tính nhất quán của đối tượng giữa các frame liên tiếp.

## 2. Danh sách lớp nhãn

| Class | Kiểu nhãn | Định nghĩa và quy tắc |
|---|---|---|
| lane | Polyline | Vạch phân chia làn đường. Vẽ theo tâm vạch nhìn thấy, bám sát hình dạng thực tế. |
| drivable | Polygon | Vùng đường phương tiện có thể di chuyển theo quy định của Road v2.0. Polygon phải bám sát ranh giới vùng. |
| traffic_light | Bounding box | Đèn tín hiệu giao thông. Box bao sát cụm đèn tương ứng, xác định màu đèn. |
| traffic_sign | Bounding box | Biển báo giao thông. Box bao sát phần mặt biển, xác định nhóm biển. |
| crosswalk | Polygon* | Khu vực vạch dành cho người đi bộ qua đường. Vẽ theo phạm vi thực tế của cụm vạch. |

**Lý do lựa chọn:** Năm lớp phù hợp với các cảnh giao lộ, đường có vạch rõ, đường hẹp, khu vực nhiều biển báo và điều kiện thời tiết khó. Bộ lớp cho phép đánh giá đồng thời chất lượng hình học, thuộc tính và tính nhất quán theo thời gian.

## 3. Thuộc tính

| Class | Thuộc tính cần kiểm tra |
|---|---|
| lane | style, color |
| drivable | Theo Road v2.0 |
| traffic_light | color |
| traffic_sign | group |
| crosswalk | Theo Road v2.0 |

Sử dụng trạng thái occluded khi phần tử đường bị che khuất và outside khi đối tượng không còn xuất hiện. Giá trị thuộc tính phải thống nhất theo Road v2.0.

## 4. Năm quy tắc gán nhãn video

1. **Track ID:** Một đối tượng duy trì cùng một ID trong suốt clip. Không gộp nhiều đối tượng vào cùng một track.

2. **Occlusion:** Khi phần tử đường bị xe máy, ô tô hoặc vật cản che khuất, đánh dấu occluded. Giữ ID cũ nếu xác định chắc chắn đó là cùng đối tượng.

3. **Kết thúc track:** Sử dụng outside khi đối tượng rời khỏi khung hình. Không kéo dài nhãn sang các frame không còn đối tượng.

4. **Tạo track mới:** Chỉ tạo ID mới khi xuất hiện đối tượng mới hoặc không đủ bằng chứng xác định đối tượng xuất hiện lại thuộc track cũ. Ghi nhận trường hợp chưa rõ vào edge-case log.

5. **Temporal consistency:** Sử dụng keyframe và interpolation, kiểm tra tất cả frame trung gian. Chỉ thay đổi thuộc tính tại frame có thay đổi thực tế, tránh ID switch, flicker và hình học bị giật.

## 5. Đối tượng và vùng không gán

- Không gán ô tô, xe tải, xe buýt, xe máy, xe đạp và người đi bộ.
- Không gán chữ thời gian, tốc độ, tọa độ GPS do camera ghi trên hình.
- Không gán phần nắp capo, vết bẩn trên kính và vùng mất thông tin do các yếu tố này gây ra.
- Không tự suy đoán hình học hoặc thuộc tính khi không có đủ bằng chứng.

## 6. Các trường hợp chưa rõ cần thảo luận

| ID | Trường hợp | Vấn đề cần thống nhất |
|---|---|---|
| EC-01 | Vạch đường bị che khuất rồi xuất hiện lại | Điều kiện giữ ID cũ hoặc tạo ID mới. |
| EC-02 | Đèn giao thông bị mờ hoặc lóa sáng | Cách xác định thuộc tính color. |
| EC-03 | Biển báo nhỏ, khó nhận diện | Điều kiện gán nhãn và xác định group. |
| EC-04 | Đường hẹp không có vạch | Cách xác định ranh giới drivable. |
| EC-05 | Vạch qua đường bị phương tiện che khuất | Cách xác định phạm vi polygon. |

## 7. Kiểm soát chất lượng

- Không thiếu hoặc thừa đối tượng thuộc phạm vi gán nhãn.
- Hình học bám sát đối tượng thực tế.
- Không có ID switch hoặc flicker do lỗi gán nhãn.
- Không có nhãn sai lớp hoặc sai thuộc tính.
- Mọi thay đổi guideline phải được ghi nhận qua Change Request và được coach phê duyệt trước khi cập nhật v1.
# GUIDELINE GÁN NHÃN ROAD/SVM — V1

## Thông tin tài liệu

- **Phiên bản:** v1
- **Phiên bản trước:** v0
- **Ngày:** 04/12/2026
- **Nhóm:** …
- **Người viết:** Trần Đức Hòa
- **Tài liệu tham chiếu:** Guideline Road v2.0 — AI20K, VinUni.
- **Dữ liệu:** 10 clip giao thông Việt Nam, 200 frame, 5 FPS.
- **Overlap clip:** c09, c10.
- **Số annotator:** 4.
- **Công cụ:** CVAT.
- **Định dạng xuất:** CVAT for video 1.1.
- **Trạng thái:** Dự thảo v1, chờ coach phê duyệt các Change Request.

## 1. Mục tiêu

Xây dựng bộ dữ liệu gán nhãn các phần tử đường phục vụ hệ thống ADAS/SVM (Surround View Monitoring), bảo đảm:

- Chính xác về hình học và phân loại đối tượng.
- Thống nhất thuộc tính giữa các annotator.
- Duy trì Track ID ổn định giữa các frame.
- Hạn chế missing label, false positive, ID switch và flicker.
- Cải thiện mức đồng thuận giữa các thành viên từ Round 1 sang Round 2.

## 2. Tiêu chuẩn tham chiếu Road v2.0

Road v2.0 là bộ hướng dẫn gán nhãn các phần tử đường được sử dụng trong bài Lab Day 20, bao gồm 9 lớp:

| STT | Class | Ý nghĩa | Nhóm sử dụng |
|---:|---|---|---|
| 1 | lane | Vạch làn đường | Có |
| 2 | road_curb | Mép đường | Không |
| 3 | crosswalk | Vạch qua đường | Có |
| 4 | drivable | Vùng đường xe chạy được | Có |
| 5 | traffic_light | Đèn giao thông | Có |
| 6 | traffic_sign | Biển báo giao thông | Có |
| 7 | stop_line | Vạch dừng | Không |
| 8 | road_arrow | Mũi tên trên mặt đường | Không |
| 9 | road_text | Chữ trên mặt đường | Không |

Nhóm lựa chọn 5 lớp chính phù hợp với dữ liệu thực tế. Không gán các lớp nằm ngoài phạm vi đã thống nhất.

Bộ giá trị thuộc tính trong tài liệu này được chuẩn hóa từ cấu hình CVAT của nhóm ở Round 1. Các quy tắc chi tiết bổ sung là đề xuất vận hành của nhóm, cần đối chiếu với bản Road v2.0 đầy đủ và được coach phê duyệt.

## 3. Cấu hình lớp nhãn và thuộc tính

| Class | Kiểu hình học | Chế độ | Thuộc tính |
|---|---|---|---|
| lane | Polyline | Track | style, color |
| drivable | Polygon | Track | Không |
| traffic_light | Rectangle | Track | color |
| traffic_sign | Rectangle | Track | group |
| crosswalk | Polygon | Track | Không |

Tất cả thành viên phải sử dụng chung một file `labels_v1.json`. Không tự thêm, xóa hoặc đổi tên lớp và giá trị thuộc tính.

## 4. Quy tắc chi tiết từng lớp

### 4.1. Lane — Vạch làn đường

**Định nghĩa:** Vạch kẻ trên mặt đường có chức năng phân chia hoặc giới hạn làn đường.

**Kiểu nhãn:** Polyline Track.

**Thuộc tính style:**

| Giá trị | Ý nghĩa |
|---|---|
| unknown | Không đủ thông tin xác định kiểu vạch |
| solid | Vạch đơn liền |
| dashed | Vạch đơn đứt đoạn |
| double_solid | Vạch đôi liền |
| double_dashed | Vạch đôi đứt đoạn |
| mixed | Vạch đôi gồm một vạch liền và một vạch đứt |
| other | Kiểu vạch khác đã xác định được |

**Thuộc tính color:**

| Giá trị | Ý nghĩa |
|---|---|
| unknown | Không xác định được màu |
| white | Vạch màu trắng |
| yellow | Vạch màu vàng |
| other | Màu khác |

- Giá trị mặc định: `unknown`.
- Mutable: False đối với cả style và color.

**Quy tắc hình học:**

1. Vẽ polyline theo đường tâm của vạch, không vẽ theo hai mép của một vạch đơn.
2. Vẽ thống nhất theo hướng từ gần camera đến xa camera.
3. Đối với vạch cong, bổ sung đủ điểm để bám sát đường cong.
4. Không kéo dài polyline ra ngoài phạm vi có bằng chứng về vạch.
5. Không gán mép vỉa hè, khe nứt mặt đường, bóng đổ hoặc mũi tên thành lane.
6. Không gán vạch dừng hoặc vạch qua đường thành lane.

**Quy tắc mới đối với vạch đứt:**

- Các đoạn vạch đứt thuộc cùng một đường phân làn được nối thành một polyline liên tục.
- Gán thuộc tính `style=dashed`.
- Không tạo một track riêng cho từng đoạn sơn đứt.
- Nối các khoảng trống giữa những đoạn vạch khi có đủ bằng chứng chúng thuộc cùng một đường phân làn.
- Không nối hai vạch thuộc hai vị trí phân làn khác nhau.
- Giữ nguyên Track ID khi cùng đường vạch xuất hiện qua các frame.

Ví dụ: Một đường phân làn gồm 5 đoạn sơn trắng đứt đoạn được biểu diễn bằng 1 polyline Track, với `style=dashed`, `color=white`.

**Quy tắc vạch đôi:**

- Đề xuất biểu diễn hai đường vạch song song bằng hai polyline riêng, mỗi đường có Track ID riêng.
- Nếu cả hai là vạch liền, sử dụng `double_solid`.
- Nếu cả hai là vạch đứt, sử dụng `double_dashed`.
- Nếu một liền và một đứt thuộc cùng cụm vạch đôi, sử dụng `mixed`.
- Không vẽ một polyline zigzag qua cả hai vạch.
- Quy ước này cần được coach xác nhận để thống nhất với Road v2.0.

**Xử lý ca khó:**

| Tình huống | Cách xử lý |
|---|---|
| Vạch đứt gồm nhiều đoạn | Nối thành một polyline, style=dashed |
| Vạch bị xe máy che một phần | Giữ ID, đánh dấu occluded, chỉ nối phần bị che khi có đủ bằng chứng |
| Vạch bị che hoàn toàn | Không tạo hình học giả; giữ khả năng nối lại track cũ khi xuất hiện |
| Vạch mờ nhưng vẫn xác định được hình học | Gán phần có bằng chứng |
| Không xác định được kiểu vạch | style=unknown |
| Vạch không còn nhìn thấy | Đánh dấu outside khi không còn hình học hợp lệ |
| Đường không có vạch | Không tự tạo lane ảo |
| Hai vạch giao nhau | Giữ track độc lập, không đổi ID giữa hai đường |

### 4.2. Drivable — Vùng đường xe có thể chạy

**Định nghĩa:** Vùng mặt đường dành cho phương tiện di chuyển trong phạm vi quan sát được.

**Kiểu nhãn:** Polygon Track.

**Thuộc tính:** Không có thuộc tính tùy chỉnh trong cấu hình CVAT hiện tại của nhóm.

**Quy tắc hình học:**

1. Polygon bám sát biên của vùng mặt đường hợp lệ.
2. Biên ngoài được xác định dựa trên mép đường, vỉa hè, dải phân cách và các ranh giới thực tế.
3. Không giới hạn polygon chỉ trong làn của xe gắn camera nếu các làn liền kề cũng thuộc vùng đường hợp lệ.
4. Không mở rộng polygon sang vỉa hè, công trình, cây xanh, dải phân cách cứng hoặc vùng ngoài mặt đường.
5. Không suy diễn vùng mặt đường nằm ngoài khung hình.
6. Polygon không được tự cắt hoặc có hình học không hợp lệ.

**Quy ước đề xuất về vật cản:**

Drivable mô tả vùng mặt đường có chức năng lưu thông, không phải bản đồ khoảng trống tức thời để tránh va chạm.

- Xe máy, ô tô và người đi bộ là vật cản tạm thời.
- Không thay đổi biên polygon chỉ vì một phương tiện đang di chuyển bên trong vùng đường.
- Có thể giữ vùng mặt đường bị che bên trong polygon nếu ranh giới và tính liên tục của mặt đường được xác định chắc chắn.
- Không tự suy diễn phần đường bị che khi không đủ bằng chứng.
- Các vật cản cố định làm thay đổi ranh giới vùng đường phải được loại khỏi polygon.

**Xử lý ca khó:**

| Tình huống | Cách xử lý |
|---|---|
| Hẻm không có vạch | Xác định biên theo mặt đường, tường và mép đường thực tế |
| Nhiều xe máy che mặt đường | Duy trì biên vùng đường nếu có đủ bằng chứng |
| Có vỉa hè | Không gộp vỉa hè vào drivable |
| Có dải phân cách cứng | Không bao phủ dải phân cách |
| Có crosswalk | Crosswalk có thể nằm bên trong drivable |
| Hai vùng đường tách biệt | Sử dụng polygon riêng cho từng vùng |
| Nắp capo xuất hiện | Không đưa nắp capo vào polygon |
| Biên đường không rõ | Chỉ gán phạm vi xác định được và ghi edge case nếu cần |

### 4.3. Traffic_light — Đèn tín hiệu giao thông

**Định nghĩa:** Thiết bị đèn tín hiệu có chức năng điều tiết giao thông đường bộ.

**Kiểu nhãn:** Rectangle Track.

**Thuộc tính color:**

| Giá trị | Ý nghĩa |
|---|---|
| unknown | Không xác định được trạng thái đèn |
| red | Đèn đỏ đang sáng |
| yellow | Đèn vàng đang sáng |
| green | Đèn xanh đang sáng |
| off | Xác định được cụm đèn không sáng |
| other | Trạng thái khác có thể xác định được nhưng không thuộc các giá trị trên |

- Giá trị mặc định: `unknown`.
- Mutable: True.
- Cho phép thay đổi color theo thời gian.

**Quy tắc hình học:**

1. Bounding box bao sát toàn bộ thân của cụm đèn tín hiệu tương ứng.
2. Không chỉ vẽ box quanh bóng đèn đang sáng.
3. Không bao gồm cột đèn, giá treo hoặc dây điện.
4. Mỗi cụm đèn vật lý độc lập sử dụng một Track ID.
5. Không gộp nhiều cụm đèn vào một bounding box lớn.
6. Không gán đèn xe, đèn đường và biển quảng cáo phát sáng thành traffic_light.
7. Không tạo Track ID mới chỉ vì đèn đổi màu.

**Xử lý ca khó:**

| Tình huống | Cách xử lý |
|---|---|
| Đèn đỏ chuyển xanh | Giữ ID, cập nhật color tại frame thay đổi thực tế |
| Đèn có mũi tên xanh | color=green nếu xác định được màu |
| Đèn bị lóa hoặc quá nhỏ | color=unknown nếu vẫn nhận diện được cụm đèn |
| Đèn không sáng | color=off nếu xác định chắc chắn |
| Đèn bị che một phần | Giữ ID, đánh dấu occluded |
| Hai cụm đèn cạnh nhau | Tạo hai track riêng |
| Có đồng hồ đếm ngược riêng biệt | Không gộp đồng hồ vào box của cụm đèn |
| Đèn nhấp nháy thật | Ghi nhận trạng thái theo từng frame, không coi là flicker lỗi |

Ví dụ: Track ID 5 có đèn đỏ từ frame 0–9, chuyển sang xanh ở frame 10 và giữ xanh đến frame 19. Chỉ cập nhật color tại frame 10, không tạo track mới.

### 4.4. Traffic_sign — Biển báo giao thông

**Định nghĩa:** Biển báo đường bộ cung cấp thông tin cấm, cảnh báo, hiệu lệnh, chỉ dẫn hoặc bổ sung.

**Kiểu nhãn:** Rectangle Track.

**Thuộc tính group:**

| Giá trị | Ý nghĩa | Ví dụ |
|---|---|---|
| unknown | Không xác định được nhóm biển | Biển quá nhỏ hoặc mờ |
| prohibition | Biển cấm, hạn chế | Cấm rẽ, cấm đi ngược chiều |
| warning | Biển cảnh báo nguy hiểm | Đường cong, giao nhau |
| mandatory | Biển hiệu lệnh | Bắt buộc đi thẳng, rẽ phải |
| information | Biển chỉ dẫn | Hướng đi, địa điểm |
| supplementary | Biển phụ | Khoảng cách, thời gian áp dụng |
| other | Biển thuộc nhóm khác đã xác định | Biển không thuộc các nhóm trên |

- Giá trị mặc định: `unknown`.
- Mutable: False.

**Chuẩn hóa giá trị giữa các thành viên:**

| Giá trị cũ | Giá trị thống nhất v1 |
|---|---|
| prohibitory | prohibition |
| guide | information |
| auxiliary | supplementary |

Không sử dụng đồng thời hai giá trị có cùng ý nghĩa.

**Quy tắc hình học:**

1. Bounding box bao sát mặt biển báo.
2. Không bao gồm cột đỡ, dây treo hoặc nền phía sau biển.
3. Một mặt biển tương ứng một Track ID.
4. Nhiều biển trên cùng một cột phải được gán riêng.
5. Biển chính và biển phụ được gán thành các track riêng.
6. Không gán biển quảng cáo, logo cửa hàng hoặc bảng thông tin không thuộc hệ thống báo hiệu giao thông.

**Xử lý ca khó:**

| Tình huống | Cách xử lý |
|---|---|
| Biển nhỏ nhưng nhận diện được nhóm | Gán box và group tương ứng |
| Nhận diện được là biển báo nhưng không rõ nhóm | group=unknown |
| Không chắc chắn là biển giao thông | Không gán và ghi edge case |
| Biển bị che một phần | Gán phần hình học xác định được, đánh dấu occluded |
| Biển nhìn từ mặt sau | Không suy đoán group; không gán nếu không xác định được là đối tượng hợp lệ |
| Nhiều biển chung một cột | Mỗi mặt biển một box |
| Biển đi ra ngoài ảnh rồi xuất hiện lại | Giữ ID nếu xác định được cùng đối tượng |
| Biển nghiêng theo góc camera | Box bao sát mặt biển theo hình chiếu trên ảnh |

Không phân loại nhóm biển chỉ dựa vào màu sắc. Cần kết hợp hình dạng, ký hiệu và thông tin nhìn thấy.

### 4.5. Crosswalk — Vạch qua đường

**Định nghĩa:** Khu vực vạch kẻ đường dành cho người đi bộ qua đường.

**Kiểu nhãn:** Polygon Track.

**Thuộc tính:** Không có thuộc tính tùy chỉnh trong cấu hình CVAT hiện tại của nhóm.

**Quy tắc hình học:**

1. Một cụm vạch qua đường liên tục được biểu diễn bằng một polygon.
2. Polygon bao quanh phạm vi của toàn bộ cụm vạch.
3. Bao gồm khoảng trống giữa các vạch trắng thuộc cùng một crosswalk.
4. Không tạo polygon riêng cho từng sọc trắng.
5. Không mở rộng sang phần đường nằm ngoài phạm vi crosswalk.
6. Hai crosswalk tách biệt tại giao lộ phải sử dụng Track ID riêng.

**Xử lý ca khó:**

| Tình huống | Cách xử lý |
|---|---|
| Crosswalk có nhiều sọc trắng | Vẽ một polygon bao toàn bộ cụm |
| Crosswalk bị xe máy che một phần | Giữ ID, đánh dấu occluded, nối biên khi có đủ bằng chứng |
| Crosswalk bị mòn | Gán phần phạm vi xác định được |
| Crosswalk chỉ xuất hiện một phần trong ảnh | Cắt polygon theo biên ảnh |
| Vạch dừng nằm trước crosswalk | Không gộp vạch dừng vào polygon |
| Nhiều crosswalk tại giao lộ | Mỗi cụm một track |
| Không đủ bằng chứng xác định crosswalk | Không gán, ghi nhận edge case |

## 5. Quy tắc gán nhãn video

### 5.1. Quản lý Track ID

- Một đối tượng vật lý hoặc một đường vạch logic duy trì cùng Track ID trong suốt clip.
- Không tạo ID mới ở mỗi frame.
- Không gộp các đối tượng khác nhau vào cùng một track.
- Không yêu cầu số ID giữa các annotator giống nhau.
- Track ID chỉ cần nhất quán trong từng clip và từng bản gán.

### 5.2. Xử lý Occlusion và Outside

| Trạng thái | Điều kiện sử dụng |
|---|---|
| Bình thường | Đối tượng xuất hiện, hình học xác định được |
| Occluded | Đối tượng bị che một phần nhưng vẫn có đủ thông tin để gán |
| Outside | Không còn hình học hợp lệ để gán tại frame hiện tại |

Khi đối tượng bị che hoàn toàn, có thể sử dụng outside để tạm dừng hiển thị hình học. Nếu đối tượng xuất hiện lại và xác định chắc chắn là cùng đối tượng, tiếp tục track cũ.

Không tạo bounding box, polygon hoặc polyline giả trong vùng không có bằng chứng.

### 5.3. Keyframe và Interpolation

- Sử dụng Track kết hợp keyframe và interpolation.
- Kiểm tra đầy đủ 20 frame của từng clip.
- Bổ sung keyframe tại vị trí hình học bị lệch hoặc thay đổi thuộc tính.
- Không bỏ qua các frame nội suy.
- Với polyline và polygon, giữ hướng vẽ và thứ tự điểm nhất quán giữa các keyframe.
- Không để hình học bị xoắn, nhảy hoặc thay đổi bất thường do nội suy.

### 5.4. Tính nhất quán thuộc tính

| Thuộc tính | Mutable |
|---|---|
| lane.style | False |
| lane.color | False |
| traffic_light.color | True |
| traffic_sign.group | False |

Chỉ thay đổi thuộc tính màu đèn khi có thay đổi thực tế.

Nếu phát hiện thuộc tính cố định bị gán sai, sửa thống nhất trên toàn bộ track thay vì tạo track mới.

## 6. Vùng và đối tượng không gán

- Ô tô, xe tải, xe buýt, xe máy, xe đạp và người đi bộ.
- Mép đường, vạch dừng, mũi tên và chữ trên mặt đường do không thuộc 5 lớp đã chọn.
- Chữ thời gian, tốc độ, tọa độ GPS và watermark.
- Nắp capo, vết bẩn trên kính, bóng đổ và phản chiếu.
- Biển quảng cáo, đèn đường và đèn phương tiện.
- Các vùng không đủ bằng chứng để xác định hình học hoặc loại đối tượng.

Không gán nhãn dựa trên suy đoán không có căn cứ từ ảnh hoặc các frame liên tiếp.

## 7. Tiêu chuẩn kiểm soát chất lượng

| Hạng mục | Tiêu chuẩn |
|---|---|
| Đúng lớp | Sử dụng đúng 5 lớp đã thống nhất |
| Đúng hình học | Polyline, Polygon và Rectangle đúng loại |
| Đúng thuộc tính | Chỉ sử dụng các giá trị được định nghĩa trong labels_v1.json |
| Đầy đủ | Không bỏ sót đối tượng đủ điều kiện gán |
| Chính xác | Không gán nhầm đối tượng ngoài phạm vi |
| Lane deviation | Mục tiêu ≤ 5 px |
| Ghép nhãn IAA | IoU ≥ 0,5 theo phương pháp đánh giá đã thống nhất |
| Cohen's Kappa | Mục tiêu ≥ 0,8 khi chỉ số xác định được |
| ID switch | Không có lỗi đổi ID |
| Flicker | Không có thay đổi thuộc tính sai thực tế |
| Temporal geometry | Không có hình học giật bất thường do lỗi gán |
| Polygon validity | Không có polygon tự cắt |
| Privacy | Làm mờ mặt người, biển số và che thông tin GPS khi công bố minh chứng |

Các ngưỡng Lane deviation và Kappa dùng để đánh giá chất lượng đồng thuận. Không sử dụng F1 làm tiêu chí duy nhất để quyết định Release.

## 8. Các ca khó phát hiện từ Round 1

| ID | Clip | Vấn đề | Hướng xử lý v1 |
|---|---|---|---|
| EC01 | c09 | Số lượng track lane khác biệt lớn | Thống nhất nối các đoạn vạch đứt thành một polyline |
| EC02 | c09 | Ranh giới drivable không đồng nhất | Làm rõ phạm vi vùng mặt đường hợp lệ |
| EC03 | c09 | Một bản nhãn không có drivable | Kiểm tra ảnh và bổ sung nếu xác nhận thiếu nhãn |
| EC04 | c10 | File của Ann2 không có track | Xác minh lỗi export hoặc chưa hoàn thành gán |
| EC05 | c10 | Khác bộ giá trị group của biển báo | Chuẩn hóa thuộc tính trên cả nhóm |
| EC06 | c09 | Bất đồng solid và dashed | Xác định style theo kiểu vạch thực tế, không theo hình dạng polyline |

Các trường hợp trên được phát hiện qua phân tích XML Round 1, cần xác minh bằng ảnh gốc trước khi kết luận lỗi.

## 9. Nhật ký thay đổi v0 → v1

| Mã đề xuất | Nội dung v0 | Nội dung đề xuất v1 | Trạng thái |
|---|---|---|---|
| CR-001 | Chưa quy định rõ cách gán vạch đứt | Nối các đoạn thuộc cùng vạch thành một polyline, style=dashed | Chờ duyệt |
| CR-002 | Drivable chưa có quy tắc biên cụ thể | Xác định biên mặt đường, làm rõ cách xử lý vật cản và vùng bị che | Chờ duyệt |
| CR-003 | Thuộc tính giữa các annotator chưa thống nhất | Sử dụng chung bộ lớp, giá trị thuộc tính và cấu hình Mutable | Chờ duyệt |

## 10. Mục tiêu cải thiện Round 2

| Chỉ số | Baseline v0 | Mục tiêu v1 đề xuất |
|---|---:|---:|
| Micro F1 tổng | 27,20% | ≥ 85% |
| F1 lane | 2,37% | ≥ 80% |
| F1 drivable | 44,44% | ≥ 85% |
| F1 traffic_light | 51,85% | ≥ 85% |
| F1 traffic_sign | 64,37% | ≥ 85% |
| Lane deviation | 8,85 px | ≤ 5 px |
| Kappa kiểu vạch | 0,0000 | ≥ 0,8 nếu xác định được |
| Kappa nhóm biển | 0,1915 | ≥ 0,8 nếu xác định được |

Các mục tiêu v1 là mục tiêu nội bộ của nhóm, không phải kết quả thực nghiệm hoặc ngưỡng Release bắt buộc của đề bài.

## 11. Quy trình áp dụng v1

1. Gửi ít nhất 3 Change Request kèm minh chứng.
2. Cập nhật guideline theo quyết định của coach.
3. Thống nhất file labels_v1.json cho cả 4 thành viên.
4. Giữ nguyên toàn bộ XML Round 1.
5. Sửa nhãn trên hai overlap clip c09 và c10 theo guideline được duyệt.
6. Export kết quả Round 2 vào thư mục cvat_export/round2/.
7. Đo lại IAA bằng cùng phương pháp và cùng tập thành viên.
8. Reviewer đối chiếu ảnh gốc và tạo team-gold.
9. Kiểm tra các clip riêng chịu ảnh hưởng của guideline mới.
10. Thực hiện QC2 và đưa ra quyết định Release / Hold / Rework.
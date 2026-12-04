# Day 20 — So sánh IAA v0 và v1 (phạm vi điều chỉnh, sơ bộ)

## 1. Phạm vi và phương pháp
- Đầu vào: round1.zip và round2.zip. Kiểm tra XML gốc của hai vòng: c10 Ann2 không có track ở cả hai vòng.
- Theo yêu cầu nhóm: c09 giữ Ann1, Ann2, Ann3, Ann4 (6 cặp); c10 chỉ giữ Ann1, Ann3, Ann4 (3 cặp). Tổng 9 lượt so sánh mỗi vòng, 20 frame mỗi clip (0–19). Giữ nguyên XML gốc; không loại Ann2 khỏi c09.
- Tái tổng hợp kết quả ghép nhãn từng cặp từ phân tích trước, loại 3 cặp c10 có Ann2 trong cả hai vòng. Không chạy lại thuật toán ghép hình học hoặc script iaa_video chính thức. Phương pháp gốc: loại outside=1, giữ occluded; IoU diện tích box/polygon, polyline buffer 5 px mỗi phía, ngưỡng IoU 0,5; ghép một-một ưu tiên số cặp rồi tổng IoU. Micro F1 = 2 × số khớp / (n_a+n_b). Các lượt nhãn lặp qua nhiều cặp; hai phía đều rỗng không tính F1.
- Kappa trên giá trị thuộc tính gốc của các nhãn đã ghép, chưa chuẩn hóa từ vựng. Lane deviation là khoảng cách điểm–đường đối xứng trên 21 điểm cách đều.

## 2. Kết quả

| Phạm vi | Lượt nhãn v0 | Khớp v0 | F1 v0 | Lượt nhãn v1 | Khớp v1 | F1 v1 | Chênh lệch (điểm %) |
|---|---:|---:|---:|---:|---:|---:|---:|
| all | 1036 | 164 | 31.66% | 976 | 197 | 40.37% | +8.71 |
| c09 | 696 | 27 | 7.76% | 636 | 60 | 18.87% | +11.11 |
| c10 | 340 | 137 | 80.59% | 340 | 137 | 80.59% | +0.00 |
| lane | 566 | 7 | 2.47% | 506 | 40 | 15.81% | +13.34 |
| drivable | 300 | 80 | 53.33% | 300 | 80 | 53.33% | +0.00 |
| traffic_light | 54 | 21 | 77.78% | 54 | 21 | 77.78% | +0.00 |
| traffic_sign | 116 | 56 | 96.55% | 116 | 56 | 96.55% | +0.00 |
| crosswalk | 0 | 0 | N/A | 0 | 0 | N/A | N/A |

## 3. Thuộc tính và thời gian
| Chỉ số | v0 | v1 |
|---|---:|---:|
| Lane deviation | 8,85 px (7 lượt) | 4,15 px (40 lượt) |
| Kappa kiểu vạch | 0,0000 | 0,0000 |
| Kappa nhóm biển | 0,1915 | 0,1915 |
| Kappa màu vạch / đèn | N/A | N/A |
| ID switch nghi vấn | 0 | 0 |
| Thay đổi thuộc tính liên frame (phân tích trước) | 0 | 0 |

## 4. Nhận xét
- F1 tăng từ 31,66% lên 40,37%, tương ứng +8,71 điểm phần trăm. Đây là chỉ số đồng thuận, không phải độ chính xác so với gold.
- c10 giữ nguyên 80,59% vì các XML được tính không đổi. Lane cải thiện nhưng vẫn thấp; Kappa kiểu vạch vẫn bằng 0. Metadata còn khác biệt về schema/giá trị thuộc tính.
- ZIP hiện có ảnh gốc, đã xem mẫu đầu/giữa/cuối mỗi clip; chưa review đầy đủ từng nhãn hoặc flicker/track; ID switch nghi vấn bằng 0 không chứng minh tracking chính xác. Lane deviation chỉ tính trên nhãn ghép được.
- Cần reviewer xác minh ảnh, thống nhất schema theo quyết định coach, tạo team-gold và QC2 ≥60 nhãn trước khi ra quyết định. Chưa đủ cơ sở Release.


## 5. Phân tích bất đồng
- c09 f0–19: số track lane 0/4/18/2 ở v0, Ann3 sửa 18 → 2 ở v1; cảnh mưa dưới đường trên cao, vạch mờ và phản chiếu.
- c09 f0: bất đồng ranh giới drivable; mặt đường ướt và xe che biên.
- c10 f0–9: từ vựng nhóm biển không thống nhất; cảnh ban đêm, nhiều ánh sáng; có chữ overlay.

**Đối chiếu ảnh có overlay tại c09 frame 0 và 9:** Ann1 vẽ vùng drivable rộng và khoét theo xe; Ann3 chỉ vẽ khu vực làn hiện tại giữa hai đường vạch; Ann4 vẽ vùng rộng hình thang. Ann2 vẽ bốn đường, gồm hai đường phía ngoài và hai đường giữa nhưng không có drivable. Đây là bất đồng về phạm vi và cách hiểu direct/alternative, không thể mặc định Ann3 đúng. Cần coach chốt định nghĩa trước khi phân xử.

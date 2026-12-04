# So sánh với bản Gold được cung cấp (phân tích bổ sung)

Hai XML gold giống hệt từng byte bản Ann3 v1 tương ứng. Vì chưa có nhật ký phân xử độc lập, đây là tham chiếu do nhóm cung cấp, không phải gold độc lập đã xác nhận. F1 của Ann3 = 100% là tự so sánh, không phải độ chính xác khách quan. Loại Ann2 ở c10.

| Clip | Ann | N nhãn | N gold | Khớp | F1 | Trùng gold |
|---|---|---|---|---|---|---|
| c09 | ann2 | 80 | 60 | 29 | 41.43% | Không |
| c09 | ann3 | 60 | 60 | 60 | 100.00% | Có |
| c09 | ann4 | 52 | 60 | 4 | 7.14% | Không |
| c10 | ann1 | 52 | 59 | 45 | 81.08% | Không |
| c10 | ann3 | 59 | 59 | 59 | 100.00% | Có |
| c10 | ann4 | 59 | 59 | 45 | 76.27% | Không |

Phương pháp custom: IoU ≥ 0,5, polyline buffer 5 px mỗi phía, ghép 1-1 tối đa số cặp rồi IoU. Kappa thuộc tính trên cặp khớp: xem local_review/gold_compare_custom.csv (null = không xác định). Không quy đổi điểm /15 khi chưa chạy script lớp và chưa xác nhận Gold.

Kết luận bàn giao tạm thời: Hold; thiếu xác nhận nguồn, CR, QC2.

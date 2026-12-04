# Chạy tại thư mục gốc fork chính thức, sau khi chép submission và xác nhận phạm vi với coach.
$ErrorActionPreference = 'Stop'
py scripts/selftest.py
py -m svmlab.cvat_video scrub submission
$v0 = 'submission/cvat_export/v0'
$v1 = 'submission/cvat_export/v1'
py -m svmlab.iaa_video "$v0/teamA_c09_ann1.xml" "$v0/teamA_c09_ann2.xml" "$v0/teamA_c09_ann3.xml" "$v0/teamA_c09_ann4.xml" --v1 "$v1/teamA_c09_ann1.xml" "$v1/teamA_c09_ann2.xml" "$v1/teamA_c09_ann3.xml" "$v1/teamA_c09_ann4.xml" --out iaa_c09_official.md
py -m svmlab.iaa_video "$v0/teamA_c10_ann1.xml" "$v0/teamA_c10_ann3.xml" "$v0/teamA_c10_ann4.xml" --v1 "$v1/teamA_c10_ann1.xml" "$v1/teamA_c10_ann3.xml" "$v1/teamA_c10_ann4.xml" --out iaa_c10_official.md
# Không tự ghi đè báo cáo. Gold_compare cần session và QC2 thật.

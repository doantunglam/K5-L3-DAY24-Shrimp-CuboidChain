# Member report v1 · TE (hung096849)

Ghi sau vòng 2. Số liệu lấy từ snapshot, `checks.py` và audit đã nộp, không lấy từ gold.

## Chỉ số cá nhân: đo lại vòng 2

**Số cờ E2 của `checks.py` trên snapshot tác giả của tôi (`r<n>_L5_T.csv`), tính trên 10 cuboid trong 50 m.** Định nghĩa giữ nguyên như `member_report_v0_TE.md`: cùng phần việc L5, cùng 6 frame, cùng `checks.py` và luật R_DAY (ngưỡng 0,3 m).

| | Snapshot | Cuboid ≤ 50 m | Cờ E2 | E2 / 10 cuboid |
| --- | --- | ---: | ---: | ---: |
| Vòng 1 | `r1_L5_T.csv` | 87 | 16 | 1,84 |
| Vòng 2 | `r2_L5_T.csv` | 90 | 0 | **0,00** |
| Mục tiêu | | | | ≤ 0,60 |

Tỷ lệ đạt mục tiêu = (0,00 − 1,84) / (0,60 − 1,84) = 1,48, giới hạn ở **1,00 (đạt)**.

Cách đo lại:

```sh
python ket-qua/checks.py ket-qua/snapshots/r2_L5_T.csv --data-vf <Data-VF>
# {"cuboid": 90, "co": 2}: 1 E7 (R_LECH), 1 E3 (R_SIZE), 0 E2
```

## Khác biệt giữa hai vòng (để đọc đúng số đo)

| Khác biệt | Vòng 1 | Vòng 2 | Ảnh hưởng lên chỉ số |
| --- | --- | --- | --- |
| Bản đầu vào của T | `r0_L5.csv`: 133 hộp pre-label, 16 cờ E2 còn lại sau khi tôi sửa | `r1_L5_K2.csv`: 92 hộp đã qua K1 (TA) và K2 (TB), **0 cờ E2** ngay từ đầu | Phần lớn mức giảm 16 → 0 có từ K1 vòng 1. Phần của tôi ở vòng 2: không để phát sinh E2 mới khi chỉnh 5 hộp |
| Guideline | v0 | v1 (CR-L2-01/02/03) | R-DAY-1 không đổi, nên ngưỡng 0,3 m vẫn so được |
| Số hộp | 89 (87 trong 50 m) | 92 (90 trong 50 m) | TB thêm 3 vật ở K2 vòng 1 |
| Vai khác | K1 L4, K2 L3 | K1 L3, K2 L4 | Không tính vào chỉ số |

Đánh giá thẳng: chỉ số đạt mục tiêu, nhưng **không chứng minh được riêng kỹ năng hạ đáy của tôi đã tốt lên**, vì vòng 2 bắt đầu từ bản không còn E2. Điều chứng minh được là 5 hộp tôi chỉnh ở vòng 2 không phát sinh E2 nào. Phép đo công bằng hơn ở lần sau: đếm cờ E2 do chính tôi tạo ra hoặc bỏ qua trên các hộp tôi đã chạm vào.

## Việc đã làm ở vòng 2

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L5 | T | `r2_L5_T.csv` 92 cuboid, task 25. Tắt `occluded` 2 hộp theo CR-L2-03 (che < 1/3 thân xe); chỉnh cao 3 Car; 3 Truck giữ lớp theo CR-L2-01 |
| L5 | Cổng QC | Chạy `checks.py` trước khi chuyền: 2 cờ / 90 hộp, cả 2 giữ có lý do (`flags_L5_r2_T.csv`): E7 người đứng sát rào; E3 xe gầm thấp cao 1,15 m |
| L3 | K1 | `r2_L3_K1.csv` 100 cuboid từ 104, task 26. Xóa 4 hộp ma (E6), sửa 3 hộp (E2/E7); cờ `checks.py` 31 → 22; 29 dòng audit r2 |
| L4 | K2 | 78 cuboid, task 27. Sửa 3 hộp: xoay 180° 2 hộp ngược đầu từ pre-label (E1), kéo lại 2 hộp K1 dời lệch về phía xe (E7), hạ đáy hộp 4749 (E2, TD đã báo); 5 cờ còn lại xem camera thấy đúng, giữ nguyên; 10 dòng audit r2. Phát hiện R_DAY cờ nhầm vì điểm nhiễu z ≈ −13 m |

Vòng 1 bổ sung sau v0: K2 L3 (`r1_L3_K2.csv`, 104 cuboid, task 24): sửa 1 hộp Truck (rộng 4,48 → 2,55 m, hạ đáy 0,40 m), ghi 38 dòng audit lượt 3.

## Thay đổi đã thử và kết quả

| Thay đổi ghi ở v0 | Đã làm? | Kết quả đo được |
| --- | --- | --- |
| Chạy `checks.py` trước khi lưu, xử lý hết cờ E2 | Có | 0 cờ E2 trên `r2_L5_T` (vòng 1: 16) |
| Kiểm hộp ở view Side, không chỉ Top | Có, với 5 hộp đã chỉnh | 3 chiều cao Car được chỉnh; 1 hộp chỉnh xong bị cờ E3 (1,15 m) và đã giữ có lý do |

## Điểm yếu còn lại

- **E5 thiếu vật:** K2 vòng 1 (TB) ghi 3 dòng E5 nặng trên L5 ở s04f24 (xe máy 220 và 120 điểm, người 79 điểm), cả T và K1 đều sót. `checks.py` không có luật cho E5, nên chỉ số E2 không bắt được lỗi này.
- **Chỉnh kích thước tạo cờ mới:** 1/5 hộp tôi chỉnh ở vòng 2 bị cờ E3. Lần sau, đối chiếu Bảng 4.3 ngay khi đổi kích thước.
- **Vòng 2 vẫn sót E5:** K1 (TB) thêm 1 Pedestrian ở s01f45 (16,8 m, 65 điểm, đứng sát cụm xe đạp, E5 nặng). Hai cờ tôi giữ (E7 2030, E3 2061) được K1 xác nhận là cờ nhầm, không sửa. Audit K1 vòng 2 trên L5: 3 dòng, 1 lỗi thật.
- Hành động tiếp theo: quét từng camera ở 15–25 m trước khi lưu, nhất là người đứng sát xe đạp hoặc rào. Đo bằng số dòng E5 mà K1/K2 ghi trên lát của tôi (vòng 1: 3; vòng 2 sau K1: 1).

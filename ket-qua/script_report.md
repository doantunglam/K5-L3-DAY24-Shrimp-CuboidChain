# Báo cáo script · nhóm Shrimp (L3) · Day 24

- Người giữ script: TB
- Tệp: `ket-qua/checks.py` (8 luật: 3 luật mẫu + 5 luật mới)
- Đo bằng: `scripts/script_eval.py` trên snapshot `_T` (dòng audit lượt 2) và `_K1` (dòng audit lượt 3) của mọi phần việc trong lịch. Không đo trên `_K2`.
- Precision ở đây là **cận dưới**: cờ không có dòng audit có thể là lỗi người kiểm cũng bỏ sót. Cờ `khop_audit=0` đã mở bằng `bev_viz.py` trước khi kết luận cờ nhầm.
- `null` nghĩa là mẫu số bằng 0: recall `null` khi không có dòng audit đối chiếu được, precision `null` khi luật không gắn cờ nào.

## 1. Danh sách luật

| Luật | Mã | Ý tưởng | Ngưỡng | Giới hạn đã biết |
| --- | --- | --- | --- | --- |
| `R_DAY` (mẫu) | E2 | Đáy hộp so với mặt đường quanh hộp (bách phân vị 5 của điểm trong vành 4 m) | lệch > 0,3 m | Không có mặt đường rõ (dốc, ít điểm nền) thì bỏ qua |
| `R_SIZE` (mẫu) | E3 | Dài/rộng/cao ngoài khoảng của lớp | Bảng 4.3 ± 15% | Bus VF rộng ~2,90 m có thể sát biên |
| `R_PTS` (mẫu) | E6 | Ít điểm LiDAR trong hộp | < 5 điểm | Vật bị che hoặc ở xa cũng ít điểm, cần xem camera |
| `R_LOP` | E4 | Lớp không khớp kích thước theo [R-RL-1] | Car dài > 5,83 m hoặc cao > 2,31 m; Truck ≤ 5,3 × 2,1 × 2,0 m; Bus dài < 9 m; Pedestrian ngang > 1,2 m; Cyclist ngang < 1,0 m | Trùng một phần với `R_SIZE` (cùng hộp, khác mã) |
| `R_LECH` | E7 | Điểm của vật nằm sát ngoài mép hộp (vành 0,6 m, Pedestrian 0,3 m), bỏ điểm nền và điểm thuộc hộp khác | điểm ngoài ≥ 10 và > `E7_RATIO` (0,10) × điểm trong | Vật không có hộp đứng sát (cột, tường, người) gây cờ nhầm; hộp quá nhỏ (E3) hoặc sai yaw (E1) cũng bị gắn E7 |
| `R_TRUC` | E1 lệch hướng | Yaw so với trục chính (PCA) của cụm điểm | lệch > 30°, cần ≥ 30 điểm, cụm thuôn (λ1 ≥ 4λ2), độ dài cụm ≥ 0,6 × l | Không bắt được ngược đầu 180°; bỏ qua khi chỉ thấy mặt trước/sau |
| `R_NGUOC` | E1 ngược đầu | Ngược chiều với ≥ 2 xe cùng làn (song song ≤ 20°, lệch ngang ≤ 1,5 m, trong 15 m) đang cùng chiều nhau | lệch chiều > 150° | Recall thấp: xe đứng một mình hoặc làn chỉ có 2 xe không xét được |
| `R_TRUNG` | E6 hộp trùng | Hai hộp chồng nhau | BEV-IoU > 0,3; chỉ gắn cờ hộp ít điểm hơn | Hai vật thật sát nhau (người đứng cạnh xe đạp) có thể chồng hộp |

## 2. Vòng 1 · số đo tổng

Lệnh:

```powershell
$env:PYTHONUTF8=1; python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

| Chỉ số | Tử số | Mẫu số | Giá trị |
| --- | ---: | ---: | ---: |
| Recall (lỗi audit bị gắn cờ / lỗi audit đối chiếu được) | … | … | … |
| Precision tối thiểu (cờ khớp audit / tổng cờ) | … | … | … |
| Dòng audit ngoài mẫu (E5 không có hộp hoặc ID không có trong snapshot) | — | — | … |

Snapshot đã chạy: … tệp (`r1_L1_T` … `r1_L5_K1`).

## 3. Vòng 1 · theo mã lỗi

Mỗi lỗi đếm một lần dù nhiều luật cùng gắn cờ.

| Mã | Lỗi audit | Cờ | Khớp | Recall (khớp/audit) | Precision tối thiểu (khớp/cờ) | Ghi chú |
| --- | ---: | ---: | ---: | --- | --- | --- |
| E1 | … | … | … | …/… | …/… | |
| E2 | … | … | … | …/… | …/… | |
| E3 | … | … | … | …/… | …/… | |
| E4 | … | … | … | …/… | …/… | |
| E6 | … | … | … | …/… | …/… | |
| E7 | … | … | … | …/… | …/… | |
| E5, E8 | … | — | — | không có luật | — | E5 không có hộp để gắn cờ; E8 là cờ `occluded`, chưa có luật |

## 4. Vòng 1 · theo luật

| Luật | Cờ | Khớp audit | Precision tối thiểu (khớp/cờ) | Cờ nhầm đã xác nhận bằng `bev_viz.py` |
| --- | ---: | ---: | --- | ---: |
| `R_DAY` | … | … | …/… | … |
| `R_SIZE` | … | … | …/… | … |
| `R_PTS` | … | … | …/… | … |
| `R_LOP` | … | … | …/… | … |
| `R_LECH` | … | … | …/… | … |
| `R_TRUC` | … | … | …/… | … |
| `R_NGUOC` | … | … | …/… | … |
| `R_TRUNG` | … | … | …/… | … |

## 5. Ví dụ trong dữ liệu thật

Lấy từ `ket-qua/flags_eval_r1.csv`. Mở bằng `bev_viz.py` trên đúng snapshot ghi ở cột `snapshot`.

**Cờ đúng (tối đa 3)**

| # | Snapshot | Frame | ID | Mã | Luật | Bằng chứng |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | … | … | … | … | … | … |
| 2 | … | … | … | … | … | … |
| 3 | … | … | … | … | … | … |

**Cờ nhầm (tối đa 2)**

| # | Snapshot | Frame | ID | Mã | Luật | Vì sao nhầm | Hành động với luật |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | … | … | … | … | … | … | … |
| 2 | … | … | … | … | … | … | … |

Nếu dữ liệu thật thiếu ca, ghi số ca có thật ở đây: …

## 6. Ca tự tạo minh họa luật mới (không tính vào số đo)

Cảnh tự tạo: mặt đường phẳng z = −1,7 m, 80 000 điểm nền, 9 cụm điểm xe đặc (800 điểm mỗi xe), 10 hộp. Không dùng dữ liệu VF.

| Ca | Hộp | Lỗi cố ý | Cờ script |
| --- | --- | --- | --- |
| Hộp đúng | 1 | không | không có cờ |
| Dời tâm | 2 | tâm dời 0,8 m theo chiều dài | `R_LECH` E7 |
| Sai yaw | 3 | yaw lệch 46° so với cụm điểm | `R_TRUC` E1, `R_LECH` E7 |
| Ngược đầu trong làn | 4, 5, 6 | hộp 5 quay 180°, hộp 4 và 6 cùng chiều | `R_NGUOC` E1 chỉ ở hộp 5 |
| Hộp trùng | 7, 8 | hộp 8 chồng lên hộp 7 | `R_TRUNG` E6 chỉ ở hộp 8 |
| Sai lớp | 9 | xe 7,0 × 2,3 × 2,8 m gán Car | `R_LOP` E4, `R_SIZE` E3 |
| Ngược chiều làn bên | 10 | không (xe đứng riêng) | không có cờ |

Kết quả: 6/6 lỗi cố ý bị gắn cờ, 0 cờ trên 4 hộp đúng. Khi thử, ngưỡng E7 ban đầu là 0,25 và bỏ lọt hộp 2 (tỷ lệ ~0,17), nên đã hạ xuống 0,10.

## 7. Thay đổi luật sau vòng 1

| Luật | Thay đổi | Lý do (số đo) |
| --- | --- | --- |
| … | … | … |

## 8. Vòng 2 · cổng QC

Trước khi chuyền mỗi phần việc, người vừa sửa chạy:

```powershell
$env:PYTHONUTF8=1; python ket-qua/checks.py ket-qua/snapshots/r2_L<n>_<luot>.csv --data-vf "DUONG_DAN_DATA_VF" --out local/gate_r2_L<n>_<luot>.csv
```

Phần việc còn cờ phải sửa hết hoặc ghi lý do giữ lại. Chưa qua cổng thì không chuyền.

| Phần việc | Lượt | Snapshot | Cờ | Đã sửa | Giữ lại | Lý do giữ lại |
| --- | --- | --- | ---: | ---: | ---: | --- |
| L1 | T | `r2_L1_T.csv` | … | … | … | … |
| L1 | K1 | `r2_L1_K1.csv` | … | … | … | … |
| L2 | T | `r2_L2_T.csv` | … | … | … | … |
| L2 | K1 | `r2_L2_K1.csv` | … | … | … | … |
| L3 | T | `r2_L3_T.csv` | … | … | … | … |
| L3 | K1 | `r2_L3_K1.csv` | … | … | … | … |
| L4 | T | `r2_L4_T.csv` | … | … | … | … |
| L4 | K1 | `r2_L4_K1.csv` | … | … | … | … |
| L5 | T | `r2_L5_T.csv` | … | … | … | … |
| L5 | K1 | `r2_L5_K1.csv` | … | … | … | … |

## 9. Vòng 2 · số đo và so với vòng 1

Lệnh:

```powershell
$env:PYTHONUTF8=1; python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

| Chỉ số | Vòng 1 (tử/mẫu) | Vòng 2 (tử/mẫu) | Ghi chú |
| --- | --- | --- | --- |
| Recall | …/… | …/… | |
| Precision tối thiểu | …/… | …/… | |
| Số cờ trên bộ v1 `r2_L*_K2.csv` (T7) | — | … | cờ còn lại sau cổng QC |

Khác biệt cần lưu ý khi so hai vòng: K1/K2 đổi chỗ, guideline v1 thay v0, luật đã chỉnh ở mục 7.

## 10. Kết luận

- …(mỗi kết luận có số, ví dụ "`R_LECH` bắt 4/6 lỗi E7 của vòng 1, 2 cờ nhầm do cột điện sát xe")

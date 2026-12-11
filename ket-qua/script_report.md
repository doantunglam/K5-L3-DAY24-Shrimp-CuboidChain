# Báo cáo script · nhóm Shrimp (L3) · Day 24

- Người giữ script: TB
- Tệp: `ket-qua/checks.py` (9 luật: 3 luật mẫu + 6 luật mới; `R_BUS` thêm sau khi chốt guideline v1)
- Đo bằng: `scripts/script_eval.py` trên snapshot `_T` (dòng audit lượt 2) và `_K1` (dòng audit lượt 3) của mọi phần việc trong lịch. Không đo trên `_K2`.
- Precision ở đây là **cận dưới**: cờ không có dòng audit có thể là lỗi người kiểm cũng bỏ sót. Cờ nhầm nêu ở mục 5 đã đối chiếu số đo cụm điểm và ảnh camera trên máy local (không đưa ảnh vào repo).
- **Phạm vi:** cả 5 phần việc, 10 snapshot (`_T`, `_K1` của L1–L5). Hai lượt **không có dòng audit** theo ghi chú chốt vòng 1 của Lead (`session.md`): K1 của L2 (cờ trên `r1_L2_T` vẫn có audit lượt 2 của TC; còn `r1_L2_K1` không có lượt 3) và K1 của L3 (nên `r1_L3_T` không có audit lượt 2). Cờ trên `r1_L2_K1` và `r1_L3_T` không có gì để đối chiếu, nên bảng dưới ghi thêm precision **chỉ trên 8 snapshot có audit**. Bản trước (chỉ L1, L4, L5) giữ ở cuối mục 2 để so.
- **Chỉ đếm dòng audit `da_sua = co`.** `script_eval.py` đếm mọi dòng có `ma_loi`, kể cả dòng người kiểm ghi để xác nhận cờ nhầm (`da_sua = khong`: 7 dòng ở L1, 7 ở L2, 36 ở L3). Đếm cả các dòng đó thì cờ nhầm thành cờ đúng, nên bản này lọc trước khi chạy.
- `null` nghĩa là mẫu số bằng 0: recall `null` khi không có dòng audit đối chiếu được, precision `null` khi luật không gắn cờ nào.

## 1. Danh sách luật

| Luật | Mã | Ý tưởng | Ngưỡng | Giới hạn đã biết |
| --- | --- | --- | --- | --- |
| `R_DAY` (mẫu) | E2 | Đáy hộp so với mặt đường quanh hộp (bách phân vị 5 của điểm trong vành 4 m) | lệch > 0,3 m | Không có mặt đường rõ (dốc, ít điểm nền) thì bỏ qua |
| `R_SIZE` (mẫu) | E3 | Dài/rộng/cao ngoài khoảng của lớp | Bảng 4.3 ± 15% | Bus VF rộng ~2,90 m có thể sát biên |
| `R_PTS` (mẫu) | E6 | Ít điểm LiDAR trong hộp | < 5 điểm | Vật bị che hoặc ở xa cũng ít điểm, cần xem camera |
| `R_LOP` | E4 | Lớp không khớp kích thước theo [R-RL-1] | Car dài > 5,83 m hoặc cao > 2,31 m; Bus dài < 9 m; Pedestrian ngang > 1,2 m; Cyclist ngang < 1,0 m. Vòng 1 có thêm nhánh Truck ≤ 5,3 × 2,1 × 2,0 m, đã bỏ sau CR-L2-01 (mục 7) | Trùng một phần với `R_SIZE` (cùng hộp, khác mã); không phân biệt được xe tải nhỏ với Car (cần camera) |
| `R_LECH` | E7, E6 | Điểm của vật nằm sát ngoài mép hộp (vành 0,6 m, Pedestrian 0,3 m), bỏ điểm nền và điểm thuộc hộp khác | điểm ngoài ≥ 10 và > `E7_RATIO` (0,10) × điểm trong. Từ vòng 2: tỷ lệ > `E6_SPILL` (0,40) thì gắn E6 thay E7 (mục 7) | Vật không có hộp đứng sát (cột, tường, người) gây cờ nhầm; hộp quá nhỏ (E3) hoặc sai yaw (E1) cũng bị gắn cờ |
| `R_BUS` (từ vòng 2) | E3 | Bus theo CR-L2-02 ([R-KT-1], guideline v1) | rộng hộp ngoài 2,4–2,9 m, hoặc lệch rộng cụm điểm (p2–p98 theo trục ngang, vành 0,6 m, ≥ 30 điểm) > 0,2 m | Cụm lẫn cây, cột sát thân xe thì đo rộng hơn thật; xe chỉ thấy một mặt bên thì đo hẹp hơn thật |
| `R_TRUC` | E1 lệch hướng | Yaw so với trục chính (PCA) của cụm điểm | lệch > 30°, cần ≥ 30 điểm, cụm thuôn (λ1 ≥ 4λ2), độ dài cụm ≥ 0,6 × l | Không bắt được ngược đầu 180°; bỏ qua khi chỉ thấy mặt trước/sau |
| `R_NGUOC` | E1 ngược đầu | Ngược chiều với ≥ 2 xe cùng làn (song song ≤ 20°, lệch ngang ≤ 1,5 m, trong 15 m) đang cùng chiều nhau | lệch chiều > 150° | Recall thấp: xe đứng một mình hoặc làn chỉ có 2 xe không xét được |
| `R_TRUNG` | E6 hộp trùng | Hai hộp chồng nhau | BEV-IoU > 0,3; chỉ gắn cờ hộp ít điểm hơn | Hai vật thật sát nhau (người đứng cạnh xe đạp) có thể chồng hộp |

## 2. Vòng 1 · số đo tổng

Lệnh:

```powershell
$env:PYTHONUTF8=1; python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

Số dưới đây dùng `checks.py` **trước khi chỉnh** (commit `3b26458`, 8 luật). Số sau khi chỉnh ở mục 7.

| Chỉ số | Tử số | Mẫu số | Giá trị |
| --- | ---: | ---: | ---: |
| Recall (lỗi audit bị gắn cờ / lỗi audit đối chiếu được) | 50 | 98 | 0,510 |
| Precision tối thiểu, 10 snapshot (cờ khớp audit / tổng cờ) | 50 | 233 | 0,215 |
| Precision tối thiểu, 8 snapshot có audit | 50 | 191 | 0,262 |
| Dòng audit ngoài mẫu (không có hộp hoặc ID không có trong snapshot) | — | — | 8 (6 E5, 1 E2, 1 E3) |

Đầu vào: 106 dòng audit `da_sua = co` của cả 5 phần việc (98 dòng đối chiếu được). 2 dòng ngoài mẫu E2, E3 là cùng một Truck ở L3 s05f26 (5463) cách 55,8 m: `checks.py` chỉ nạp hộp trong 50 m nên `script_eval.py` xếp vào ngoài mẫu. Nếu chạy `script_eval.py` trên cả 156 dòng (gồm 50 dòng xác nhận cờ nhầm) với `checks.py` hiện tại, số ra là recall 116/146 = 0,795 và precision 116/256 = 0,453, cao hơn thực tế.

Bản trước chỉ có L1, L4, L5 (6 snapshot, 92 dòng audit): recall 39/86 = 0,453, precision 39/140 = 0,279. Thêm L2, L3 làm recall tăng (L2: 11/12 lỗi của TC bị gắn cờ) nhưng precision giảm, vì TE xác nhận cờ nhầm toàn bộ cờ trên `r1_L3_K1` (28 hộp với luật vòng 1, mục 4).

## 3. Vòng 1 · theo mã lỗi

Mỗi lỗi đếm một lần dù nhiều luật cùng gắn cờ. Luật trước khi chỉnh. Cột "có audit" bỏ cờ trên `r1_L2_K1` và `r1_L3_T`.

| Mã | Lỗi audit | Cờ | Khớp | Recall (khớp/audit) | Precision tối thiểu (khớp/cờ) | Precision, có audit | Ghi chú |
| --- | ---: | ---: | ---: | --- | --- | --- | --- |
| E1 | 0 | 5 | 0 | `null` (0/0) | 0/5 | 0/4 | Không ai ghi lỗi E1. TE xác nhận cờ nhầm `R_NGUOC` ở L3 (mũi xe cùng chiều xe cùng làn) |
| E2 | 29 | 58 | 27 | 27/29 | 27/58 | 27/44 | 2 lỗi không bắt đều ở L4 s01f48 (30874 ở `_T`, 1784 ở `_K1`), chưa mở lại để xem vì sao `R_DAY` bỏ qua |
| E3 | 8 | 20 | 4 | 4/8 | 4/20 | 4/15 | 4 lỗi E3 không bị gắn cờ: kích thước sai nhưng vẫn trong khoảng ±15% của Bảng 4.3 |
| E4 | 4 | 12 | 4 | 4/4 | 4/12 | 4/9 | Cờ nhầm: xe tải nhỏ có thùng (L1 s03f15), Cyclist và Bus ở L3 TE giữ lớp |
| E6 | 42 | 2 | 1 | 1/42 | 1/2 | 1/2 | Hộp ma trên cây, rào vẫn có nhiều điểm nên `R_PTS` không bắt; 32/42 hộp này bị `R_LECH` gắn E7 (sai mã) |
| E7 | 14 | 136 | 14 | 14/14 | 14/136 | 14/117 | Bắt đủ nhưng nhiều cờ; xem mục 7 |
| E5, E8 | 7 | — | — | không có luật | — | — | 6 dòng E5 không có hộp để gắn cờ; 1 dòng E8 là cờ `occluded`, chưa có luật |

## 4. Vòng 1 · theo luật

Luật trước khi chỉnh. Một hộp có thể bị nhiều luật gắn cờ. "Cờ nhầm đã xác nhận" là cờ có dòng audit `da_sua = khong` (người kiểm đã mở và ghi là cờ nhầm).

| Luật | Cờ (10 snapshot) | Cờ (có audit) | Khớp audit | Precision tối thiểu, có audit | Cờ nhầm đã xác nhận |
| --- | ---: | ---: | ---: | --- | ---: |
| `R_DAY` | 58 | 44 | 27 | 27/44 | 14 (12 ở L3 K1, 2 ở L2 T). Cờ L1 s03f15 4501 ở `_T` không có dòng audit vì K1 bỏ qua, nhưng K2 xác nhận lỗi thật (hạ 0,30 m) |
| `R_SIZE` | 20 | 15 | 4 | 4/15 | 5 (L3 K1) |
| `R_PTS` | 2 | 2 | 1 | 1/2 | 0 |
| `R_LOP` | 12 | 9 | 4 | 4/9 | 4 (xe tải nhỏ L1; 3 ở L3 K1) |
| `R_LECH` | 136 | 117 | 14 | 14/117 | 20 (6 ở L1 K1, 4 ở L2 T, 10 ở L3 K1) |
| `R_TRUC` | 3 | 3 | 0 | 0/3 | 0 (chưa mở) |
| `R_NGUOC` | 2 | 1 | 0 | 0/1 | 1 (L3 K1) |
| `R_TRUNG` | 0 | 0 | 0 | `null` (0/0) | 0 |

Ghi chú:
- 32 cờ `R_LECH` không khớp E7 lại nằm trên hộp mà audit ghi E6 (hộp ma trên cây, rào, chủ yếu ở L4). Luật thấy đúng hộp lỗi nhưng gán sai mã. Đây là căn cứ cho thay đổi `E6_SPILL` ở mục 7.
- Ở `r1_L3_K1`, TE (K2) ghi cờ nhầm cho mọi hộp bị gắn cờ (31 hộp với `checks.py` hiện tại, gồm `R_BUS`), cùng một lý do mẫu "hộp khớp cụm điểm". Số này làm precision giảm mạnh nhưng chưa có số đo kèm từng hộp. Riêng 4 cờ `R_BUS` (5456, 5459, 5460, 5473) bị ghi cờ nhầm theo guideline v0, nhưng theo CR-L2-02 của v1 thì Bus 5459, 5460 rộng 3,09 m và 5473 rộng 2,29 m nằm ngoài 2,4–2,9 m, nên vẫn là lỗi ở vòng 2.

## 5. Ví dụ trong dữ liệu thật

Lấy từ `ket-qua/flags_eval_r1.csv`. Mở bằng `bev_viz.py` trên đúng snapshot ghi ở cột `snapshot`.

**Cờ đúng (tối đa 3)**

| # | Snapshot | Frame | ID | Mã | Luật | Bằng chứng |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `r1_L1_T.csv` | s05f09 | 4507 | E2 | `R_DAY` | Đáy Car cao hơn mặt đường ~0,95 m; camera cam01 thấy hộp nổi trên nóc xe. K1 hạ đáy về −1,95 (audit lượt 2) |
| 2 | `r1_L5_T.csv` | s05f15 | 1746 | E4 | `R_LOP` | Hộp Bus dài 4,6 m (< 9 m); camera cam03 thấy ô tô con. K1 đổi thành Car (audit lượt 2) |
| 3 | `r1_L1_K1.csv` | s01f39 | 5645 | E7 | `R_LECH` | Cụm điểm lệch −1,38 m theo chiều dài dù tỷ lệ điểm ngoài chỉ ~0,1; K2 dời hộp (audit lượt 3). Ca này cho thấy không được nâng `E7_RATIO` |

**Cờ nhầm (tối đa 2)**

| # | Snapshot | Frame | ID | Mã | Luật | Vì sao nhầm | Hành động với luật |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `r1_L1_T.csv` | s03f15 | 4420 | E4 | `R_LOP` | Xe tải nhỏ có thùng 5,19 × 1,88 × 1,99 m, camera thấy thùng sau cabin. Theo CR-L2-01 vẫn là Truck | Bỏ nhánh "Truck quá nhỏ" (mục 7) |
| 2 | `r1_L1_K1.csv` | s01f39 | 5650 | E7 | `R_LECH` | Hộp Cyclist đúng; điểm ngoài hộp là của 2 người đứng sát bên chưa có hộp (K1 đã thêm 2 Pedestrian, E5) | Giữ luật: cờ này dẫn người kiểm tới lỗi E5 bên cạnh |

Nếu dữ liệu thật thiếu ca, ghi số ca có thật ở đây: đủ ca.

## 6. Ca tự tạo minh họa luật mới (không tính vào số đo)

Cảnh tự tạo: mặt đường phẳng z = −1,7 m, 80 000 điểm nền, 9 cụm điểm xe đặc (800 điểm mỗi xe), 10 hộp. Không dùng dữ liệu VF.

| Ca | Hộp | Lỗi cố ý | Cờ script |
| --- | --- | --- | --- |
| Hộp đúng | 1 | không | không có cờ |
| Dời tâm | 2 | tâm dời 0,8 m theo chiều dài | `R_LECH` E7 |
| Sai yaw | 3 | yaw lệch 46° so với cụm điểm | `R_TRUC` E1, `R_LECH` E7 (từ vòng 2 là E6, vì tỷ lệ điểm ngoài > 0,40) |
| Ngược đầu trong làn | 4, 5, 6 | hộp 5 quay 180°, hộp 4 và 6 cùng chiều | `R_NGUOC` E1 chỉ ở hộp 5 |
| Hộp trùng | 7, 8 | hộp 8 chồng lên hộp 7 | `R_TRUNG` E6 chỉ ở hộp 8 |
| Sai lớp | 9 | xe 7,0 × 2,3 × 2,8 m gán Car | `R_LOP` E4, `R_SIZE` E3 |
| Ngược chiều làn bên | 10 | không (xe đứng riêng) | không có cờ |

Kết quả: 6/6 lỗi cố ý bị gắn cờ, 0 cờ trên 4 hộp đúng. Khi thử, ngưỡng E7 ban đầu là 0,25 và bỏ lọt hộp 2 (tỷ lệ ~0,17), nên đã hạ xuống 0,10.

## 7. Thay đổi luật sau vòng 1

Đo lại trên cùng 10 snapshot và 98 dòng audit của mục 2 sau khi đổi luật (commit `4352cc6`, chưa có `R_BUS`): recall 50/98 = 0,510 → **70/98 = 0,714**; precision 50/233 = 0,215 → **70/231 = 0,303** (chỉ snapshot có audit: 50/191 = 0,262 → **70/189 = 0,370**). Ngưỡng mới được chọn trên dữ liệu L1, L4, L5 trước khi có L2, L3; trên L2, L3 thay đổi chỉ thêm 1 cờ khớp (L2 s03f01 5606, hộp ma được gắn E6). Vòng 2 mới là phép đo độc lập.

Bản trước chỉ có L1, L4, L5: recall 39/86 → 58/86, precision 39/140 → 58/138.

| Luật | Thay đổi | Lý do (số đo) |
| --- | --- | --- |
| `R_LECH` | Tỷ lệ điểm ngoài/điểm trong > `E6_SPILL` = 0,40 thì gắn **E6** thay E7 | Cả 11 lỗi E7 thật có tỷ lệ ≤ 0,38; 19/31 hộp ma bị luật gắn cờ có tỷ lệ > 0,40. Trên 5 phần việc, sau khi đổi: E6 recall 1/42 → 21/42, precision 1/2 → 21/37; E7 precision 14/136 → 14/101, recall giữ 14/14 |
| `R_LECH` | Giữ `E7_RATIO` = 0,10 (không nâng lên 0,25 như dự định) | Nâng lên 0,15 thì chỉ còn 7/17 cờ khớp audit, lên 0,25 còn 3/17: lỗi E7 thật hay có tỷ lệ thấp (11–19%) dù xe lệch tới 1,5 m |
| `R_LOP` | Bỏ nhánh "Truck ≤ 5,3 × 2,1 × 2,0 m" | CR-L2-01 (guideline v1): xe tải nhỏ có thùng vẫn là Truck. Nhánh này chỉ gắn 2 cờ vòng 1, cả 2 nhầm; ở L2 có xe tải nhỏ dài 3,1 m (s03f01) nên không đặt được ngưỡng dài thay thế. Trên 5 phần việc: E4 precision 4/12 → 4/10, recall giữ 4/4 |
| `R_DAY` | Chưa đổi | Trên 5 phần việc: recall 27/29, precision 27/44 (snapshot có audit). Precision giảm so với L1, L4, L5 (19/22) vì TE ghi cờ nhầm 12 cờ ở L3 K1. Đề xuất của TC "mặt đường không ổn định thì ghi chưa kết luận" chưa có CR `da_duyet` nên không nằm trong `guideline_v1.md`; chỉ thêm điều kiện độ lệch chuẩn nếu CR đó được duyệt. |
| `R_BUS` (mới) | Thêm luật theo CR-L2-02 | Guideline v1 chốt luật Bus mới. Chạy trên 10 snapshot ở mục 2 ra 29 cờ (23 trên snapshot có audit), chỉ 2 khớp audit (L1 4497 rộng 3,87 m; L5 1746 rộng 2,54 m nhưng cụm ~1,85 m), vì vòng 1 kiểm theo v0 nên chưa ai coi rộng Bus là lỗi. Trên bộ v0 cuối (`r1_L1_K2`, `r1_L4_K2`) luật còn gắn cờ 7/8 Bus: 6 hộp rộng hơn cụm điểm 0,23–0,89 m (hộp 2,67–3,31 m, cụm 2,29–2,58 m); 1 hộp (L1 s02f07 5565) hẹp hơn cụm 0,22 m vì cụm lẫn cây và cột phía sau xe. Tính cả `R_BUS`: recall giữ 70/98, precision 70/256 = 0,273 (có audit 70/209 = 0,335). Không tính `R_BUS` vào số trước/sau ở trên |

## 8. Vòng 2 · cổng QC

Trước khi chuyền mỗi phần việc, người vừa sửa chạy:

```powershell
$env:PYTHONUTF8=1; python ket-qua/checks.py ket-qua/snapshots/r2_L<n>_<luot>.csv --data-vf "DUONG_DAN_DATA_VF" --out local/gate_r2_L<n>_<luot>.csv
```

Phần việc còn cờ phải sửa hết hoặc ghi lý do giữ lại. Chưa qua cổng thì không chuyền.

Số "Cờ" là số cờ `checks.py` hiện tại (có `R_BUS`) còn trên snapshot đã nộp. "Đã sửa", "Giữ lại" lấy từ tệp cổng `ket-qua/flags_L<n>_r2_<luot>.csv` của người làm lượt đó. Đo lại ngày 12/12 sau khi đủ `_T`, `_K1` của 5 phần việc.

| Phần việc | Lượt | Snapshot | Cờ | Đã sửa | Giữ lại | Lý do giữ lại |
| --- | --- | --- | ---: | ---: | ---: | --- |
| L1 | T | `r2_L1_T.csv` | 18 | — | — | Không có tệp cổng |
| L1 | K1 | `r2_L1_K1.csv` | 17 | — | — | Tệp cổng chỉ có danh sách cờ; K1 chỉ sửa 1 hộp (hạ đáy 4907) và không ghi audit lượt 2. K2 (TB) đo đủ 17 cờ: 6 cờ là lỗi thật (E3), 2 cờ trỏ đúng hộp lệch tâm nhưng gắn E6 |
| L2 | T | `r2_L2_T.csv` | 7 | 6 | 7 | Có số đo từng cờ: 4 xe LiDAR chỉ thấy một mặt (mặt hộp trùng mặt điểm, camera xác nhận), 1 người đang bước dài (tâm lệch < 0,1 m), 2 xe đạp có điểm thấp nhất ngang đáy hộp. Đã sửa (6 dòng): xóa 1 hộp ma, thu rộng 2 Bus theo `R_BUS` (hết luôn 1 cờ `R_LECH`), nâng cao 2 người phát hiện bằng soát tay |
| L2 | K1 | `r2_L2_K1.csv` | 6 | — | — | Không có tệp cổng. 6 cờ còn lại trùng cờ đã giữ ở lượt T (hộp đã bị K1 sửa thì hết cờ) |
| L3 | T | `r2_L3_T.csv` | 30 | — | — | Tệp cổng chỉ có danh sách cờ, không có cột `xu_ly`/`ly_do`. Đã sửa 3 Bus theo CR-L2-02 sau khi chạy cổng |
| L3 | K1 | `r2_L3_K1.csv` | 22 | — | — | Tệp cổng chỉ có danh sách cờ. Lý do giữ nằm ở 21 dòng audit `da_sua = khong` (một câu mẫu cho nhiều cờ) |
| L4 | T | `r2_L4_T.csv` | 13 | 3 | 12 | 10 cờ `R_LECH`: hộp ôm đủ thân xe, LiDAR chỉ thấy một mặt. Còn 1 cờ (`s02f35` 4749 E2) TD ghi là bỏ sót sau khi nộp |
| L4 | K1 | `r2_L4_K1.csv` | 7 | — | — | Không có tệp cổng. K1 (TA) dời 8 hộp xe mà lượt T đã giữ cờ `R_LECH` với lý do "LiDAR chỉ thấy một mặt" (lệch 0,34–0,90 m), xóa 1 hộp ma |
| L5 | T | `r2_L5_T.csv` | 2 | 0 | 2 | Người đứng sát rào; xe gầm thấp (camera) |
| L5 | K1 | `r2_L5_K1.csv` | 3 | 1 (thêm hộp E5) | 3 | Có xe đạp cạnh người; người đứng sát rào; xe gầm thấp |

**Bộ v1 (`_K2`, T7):** `r2_L1_K2` 9 cờ (TB: sửa 8, giữ 9 có số đo trong `flags_L1_r2_K2.csv`), `r2_L2_K2` 6, `r2_L3_K2` 18, `r2_L4_K2` 7, `r2_L5_K2` 3; tổng **43 cờ** trên đủ 5 phần việc. Chỉ L1 có tệp cổng K2 ghi lý do từng cờ; L4 ghi lý do trong 5 dòng audit cờ nhầm, L2, L4, L5 chỉ có danh sách cờ, L3 không có tệp cổng K2.

**Hai lỗi chuyền phát hiện nhờ so snapshot:**
- K2 L2 bản đầu (PR #49) nạp `r2_L2_T` thay vì `r2_L2_K1`, làm mất 8 hộp K1 đã xoay và 2 hộp ma K1 đã xóa. TC làm lại từ `r2_L2_K1` (PR #56, #57); bản cuối khớp K1 52/52 hộp.
- K1 L3 (`r2_L3_K1`) dựng từ bản `r2_L3_T` lúc 17:30, trước khi TC sửa 3 Bus lúc 17:42. Vì vậy 3 Bus quay lại độ rộng vòng 1 (3,09/3,09/2,29 m) và `R_BUS` gắn lại 4 cờ. K2 L3 cần sửa lại 3 Bus này.

## 9. Vòng 2 · số đo và so với vòng 1

Lệnh:

```powershell
$env:PYTHONUTF8=1; python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

Chạy trên đủ 5 phần việc (10 snapshot `_T`, `_K1`), lịch `schedule_r2.csv`, luật hiện tại (có `R_BUS`). Giống vòng 1, chỉ đếm dòng audit `da_sua = co` (49/79 dòng; L1 không có dòng lượt 2).

**Sửa ID audit L3:** 25 `box_id` trong audit lượt 2 của L3 là ID của bản `r2_L3_T` lúc 17:30 (không còn trên `main`). Bản 17:42 tạo lại toàn bộ hộp nên ID đổi, vị trí giữ nguyên. Mình ghép lại theo frame, lớp, vị trí: 8 dòng `da_sua = co` đều khớp đúng 0,00 m. Không sửa `audit_log_r2.csv`, chỉ dùng bản đã ghép khi đo.

| Chỉ số | Vòng 1 (tử/mẫu) | Vòng 2 (tử/mẫu) | Ghi chú |
| --- | --- | --- | --- |
| Recall | 70/98 = 0,714 | **17/46 = 0,370** | Vòng 2: 46 dòng đối chiếu được (3 dòng E5 không có hộp nằm ngoài mẫu) |
| Precision tối thiểu | 70/256 = 0,273 | **17/123 = 0,138** | Cả hai cột đều tính `R_BUS` |
| Hộp lỗi có bị gắn cờ (bất kỳ mã) | — | 29/44 hộp | L1 8/10, L2 1/11, L3 11/13, L4 9/10 |
| Số cờ trên bộ v1 `r2_L*_K2.csv` (T7) | — | 43 (L1 9, L2 6, L3 18, L4 7, L5 3) | đủ 5 phần việc |

Theo snapshot (cờ khớp/cờ): `r2_L1_K1` 6/17, `r2_L3_K1` 4/22, `r2_L4_T` 8/13; 7 snapshot còn lại 0 cờ khớp.

Theo mã lỗi (audit, cờ, khớp): E1 10, 4, 0; E2 1, 20, 0; E3 11, 30, **9** (recall 0,818); E4 1, 10, 0; E6 8, 12, 1; E7 15, 47, **7** (recall 0,467). Theo luật (cờ, khớp): `R_SIZE` 24, 7; `R_LECH` 59, 8; `R_BUS` 8, 3; `R_DAY` 20, 0; `R_LOP` 10, 0; `R_TRUC` 2, 0; `R_NGUOC` 2, 0.

**Đọc số vòng 2:**
- **17 cờ khớp đều là cờ đã qua cổng mà không được xử lý đúng.** `r2_L4_T`: lượt T giữ 10 cờ `R_LECH` với lý do "LiDAR chỉ thấy một mặt", K1 đo lại thì 8 hộp lệch thật 0,34–0,90 m. `r2_L3_K1`: K1 ghi cờ nhầm cho 4 cờ `R_BUS` theo v0, K2 sửa 3 Bus theo CR-L2-02. `r2_L1_K1`: K1 không xử lý 17 cờ, K2 sửa 6 hộp E3 trong số đó. Snapshot nào cổng QC được làm kỹ (`r2_L2_T`, `r2_L5_*`) thì 0 cờ khớp.
- **Cổng QC chỉ có tác dụng khi lý do giữ có số đo.** Cùng lý do "chỉ thấy một mặt" đúng ở L2 (4 xe, mặt hộp trùng mặt điểm, camera xác nhận; K1 và K2 đều giữ) nhưng sai ở L4 (8/10 hộp lệch thật).
- **Lỗ hổng lớn nhất vẫn là E1 (0/10) và E6 (1/8).** Cả 10 lỗi ngược đầu (8 ở L2, 1 ở L1, 1 ở L3) không khớp cờ nào vì hộp xoay 180° vẫn song song cụm điểm. Luật nên thêm: hướng hộp lệch khoảng 180° so với trung vị hướng các xe cùng làn thì gắn E1. Ở L1, Car đặt trên 2 người đi bộ (E4) cũng không bị gắn cờ vì kích thước hộp hợp lệ.
- **Luật trỏ đúng hộp nhưng sai mã:** chấm theo hộp đạt 29/44, cao hơn nhiều so với chấm theo mã 17/46. Ví dụ ở L3, 4 hộp ma bị gắn E7/E3/E4/E2.

Khác biệt cần lưu ý khi so hai vòng: K1/K2 đổi chỗ, guideline v1 thay v0, luật đã chỉnh ở mục 7, và vòng 2 có cổng QC trước khi chuyền.

## 10. Kết luận

- Vòng 1 (cả 5 phần việc, luật trước khi chỉnh): recall 50/98 = 0,510, precision tối thiểu 50/233 = 0,215 (50/191 = 0,262 nếu bỏ 2 snapshot không có audit). Lỗi bỏ sót lớn nhất là hộp ma E6: 41/42 lỗi không bị `R_PTS` bắt, vì hộp đặt trên cây và rào vẫn có nhiều điểm.
- `R_DAY` là luật đáng tin nhất: bắt 27/29 lỗi E2, 27/44 cờ đúng trên snapshot có audit.
- `R_LECH` bắt đủ 14/14 lỗi E7 nhưng chỉ 14/136 cờ đúng mã. 32 cờ khác rơi đúng vào hộp ma (E6). Sau khi tách theo tỷ lệ 0,40, tổng recall lên 70/98 = 0,714 và precision lên 70/231 = 0,303 (70/189 = 0,370 trên snapshot có audit).
- Không nâng ngưỡng E7: lỗi E7 thật có tỷ lệ điểm ngoài thấp (11–19%) dù xe lệch tới 1,5 m. Ở K1 L1 đã bỏ qua 17 cờ E7 tỷ lệ thấp, và K2 tìm lại 11 lỗi thật trong số đó.
- Theo CR-L2-02, phần lớn hộp Bus vòng 1 rộng quá: `R_BUS` gắn cờ 7/8 Bus trên bộ v0 cuối của L1, L4, trong đó 6 hộp rộng hơn cụm điểm 0,23–0,89 m. Tác giả vòng 2 cần thu rộng các hộp này về theo cụm điểm.
- L3 K1 có 36 dòng cờ nhầm dùng chung một lý do mẫu, trong đó 4 cờ `R_BUS` vẫn là lỗi theo v1. Vòng 2 nên ghi số đo cho từng cờ giữ lại (như các tệp `flags_L*_r2_*.csv`).
- Vòng 2 (đủ 5 phần việc, luật hiện tại): recall 17/46 = 0,370, precision tối thiểu 17/123 = 0,138; chấm theo hộp 29/44. Cả 17 cờ khớp nằm trên 3 snapshot mà cổng QC không được làm kỹ (`r2_L4_T` giữ cờ sai lý do, `r2_L3_K1` ghi cờ nhầm theo v0, `r2_L1_K1` không xử lý cờ). Snapshot làm cổng kỹ có 0 cờ khớp.
- Bộ v1 (đủ 5 phần việc) còn 43 cờ; chỉ L1 có tệp cổng K2 ghi lý do từng cờ.
- Lỗ hổng lớn nhất vòng 2 là hộp ngược đầu 180° (E1 0/10) và hộp ma (E6 1/8). Cần luật so hướng với xe cùng làn.
- So snapshot giữa các lượt bắt được 2 lỗi chuyền (K2 L2 nạp nhầm bản T; K1 L3 dựng từ bản T cũ nên mất 3 Bus đã sửa). Nên thêm vào quy trình: trước khi nộp, so số hộp và vị trí với snapshot của lượt trước.

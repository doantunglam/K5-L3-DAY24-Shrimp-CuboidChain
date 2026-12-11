# Quyết định QC 5 · Nhóm Shrimp (L3) · Day 24

## Lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Mã lô và nhóm | Shrimp-L3, phần việc L1–L5, 30 frame, 425 cuboid |
| Bộ snapshot v1 | `ket-qua/snapshots/r2_L1..L5_K2.csv` |
| SHA256 gộp bộ khóa | `a587c93d4bbc9256840921603b802e380d65aaedf6c1a56922a6ad3b6ccae44d` |
| Mốc commit | `dacfc82` |
| Lịch | `ket-qua/schedule_r2.csv` |
| Guideline | `guideline_v1.md` |
| Seed lấy mẫu | 24 |
| Frame khó | `s03f18` (L1), `s02f01` (L2), `s05f43` (L3), `s01f48` (L4), `s01f45` (L5) |
| Người kiểm và ký | TD (`thinhnguyen83205`), CVAT local, task 19 |

**Frame khó do nhóm chọn, không phải coach chỉ định.** Coach không cấp danh sách (xem `session.md`). Nhóm lấy ở mỗi phần việc một frame có nhiều lỗi nặng nhất trong `audit_log_r2.csv`. Luật chọn này cố định trước khi lấy mẫu.

## Mẫu cuboid (`qc5.csv`)

- Hạn ngạch: ≥ 60 hộp duy nhất trong 50 m, ≥ 10 mỗi phần việc, ≥ 6 ở frame khó, ≥ 1 Truck hoặc Bus, có dải 30–50 m. Mẫu đạt đủ mọi hạn ngạch.
- Phân bổ:
  - mỗi phần việc 12 hộp (L1 đến L5);
  - 20 hộp ở dải 30–50 m;
  - 5 hộp Truck hoặc Bus;
  - 19 hộp ở frame khó.
- TD xem từng hộp trên CVAT, dùng view Top, view Side và camera. Script gắn cờ 10 hộp trong mẫu: 7 hộp có lỗi thật, 3 hộp được xác nhận đạt (13, 23 và 57; xem chi tiết ở `qc5.csv`).
- Kết quả: 0 lỗi nặng, **7 lỗi chính**, 0 lỗi nhẹ, 0 hộp chờ phân xử.
- Tỷ lệ lỗi chính: 7/60 = **11,7%**, khoảng Wilson 95% là 5,8–22,2%.

| qc_id | Phần việc | Frame | box_id | Lớp | Cách xe | Lỗi |
| --- | --- | --- | --- | --- | ---: | --- |
| QC-031 | L3 | s05f26 | 2125 | Car | 47,5 m | E6 hộp ma |
| QC-035 | L3 | s05f43 | 2159 | Car | 33,0 m | E7 lệch tâm |
| QC-037 | L4 | s01f23 | 2180 | Car | 35,7 m | E7 lệch tâm |
| QC-038 | L4 | s01f23 | 2182 | Cyclist | 42,1 m | E6 hộp ma |
| QC-044 | L4 | s01f48 | 2206 | Cyclist | 29,1 m | E3 quá ngắn (dài 1,25 m) |
| QC-052 | L5 | s01f45 | 5902 | Pedestrian | 16,7 m | E7 lệch tâm |
| QC-057 | L5 | s04f24 | 5942 | Pedestrian | 24,2 m | E7 lệch tâm |

5/7 lỗi nằm ở dải trên 29 m. 4/7 lỗi là E7, và cả 7 hộp lỗi đều bị script gắn cờ (R_LECH hoặc R_SIZE). Nếu K2 mở lại mọi hộp có cờ R_LECH thì đã bắt được các lỗi này.

## Quét frame (`qc5-frames.csv`)

- Danh sách chốt trước khi quét, mỗi phần việc 1 frame:
  - `s05f40` (L1)
  - `s03f24` (L2)
  - `s04f47` (L3)
  - `s02f03` (L4)
  - `s05f46` (L5)
- Đã quét 5/5 frame. Chưa có E5 nào được xác minh.
- Người kiểm nghi có vật thiếu hộp, nhưng chưa chỉ ra được frame và vị trí. Vì vậy cả 5 frame được ghi `cho_phan_xu`. Con số 5 ca chờ phân xử là số frame cần quét lại, không phải số vật bị thiếu.

## Quyết định: **Rework**

Căn cứ theo thứ tự luật ở mục 8.5:
1. Lỗi nặng trong mẫu hoặc E5 nặng: không.
2. Số liệu và phạm vi đã đối chiếu với `audit_log_r2.csv`: có.
3. Đủ hạn ngạch: có.
4. Lỗi chính 7/60 = 11,7%, so với ngưỡng ≤ 5%: **vượt**. Cận dưới của khoảng Wilson (5,8%) cũng nằm trên 5%.
5. Quét đủ danh sách, không còn ca chờ: chưa, còn 5 frame chờ phân xử E5. Riêng điểm này đã đủ để giữ lô ở trạng thái Hold, nhưng luật 4 đã đưa lô về Rework.

## Việc tiếp theo

- Sửa 7 hộp trong bảng trên:
  - L3: TE, người làm K1;
  - L4: TA, người làm K1;
  - L5: TB, người làm K1.
- Mỗi hộp ghi một dòng audit.
- Ở mọi phần việc, mở lại các hộp có cờ R_LECH trong dải trên 30 m, vì đây là nhóm có tỷ lệ lỗi cao nhất trong mẫu.
- Quét lại 5 frame trong `qc5-frames.csv`. Mỗi vật thiếu ghi frame, lớp, vị trí và khoảng cách. Không có vật thiếu thì đổi trạng thái thành `khong_phat_hien`.
- Sau khi sửa, khóa bộ snapshot mới và lấy mẫu lại với seed khác.

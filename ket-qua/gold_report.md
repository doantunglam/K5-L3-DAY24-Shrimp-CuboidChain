# Gold report · nhóm Shrimp (L3) · Day 24

> **Coach không cung cấp bộ Gold cho buổi này.** Mục 1–2 (F1 theo lớp, sai số hình học so với Gold) vì vậy không có số; nhóm không tự dựng Gold thay thế và không ước lượng F1. Chất lượng bộ v1 được đánh giá bằng QC5 (`decision.md`) và audit hai vòng, tóm tắt ở mục 3–4.

- Bộ nhãn v1: `ket-qua/snapshots/r2_L1..L5_K2.csv`, 425 cuboid, 30 frame. Mốc khóa: commit `dacfc82`, SHA256 gộp `a587c93d4bbc9256840921603b802e380d65aaedf6c1a56922a6ad3b6ccae44d` (theo `decision.md`).
- Thời điểm Coach công bố Gold: không có.

## 1. F1 theo lớp (BEV-IoU ≥ 0,50, đúng lớp)

Không có số: Coach không cung cấp Gold.

Thành phần lớp của bộ v1 (để đối chiếu nếu sau này có Gold):

| Lớp | Car | Cyclist | Truck | Pedestrian | Bus | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Số hộp | 322 | 51 | 20 | 18 | 14 | 425 |

| Phần việc | L1 | L2 | L3 | L4 | L5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hộp (≤ 50 m) | 103 (102) | 52 (52) | 99 (94) | 78 (78) | 93 (91) |
| Hộp ở 30–50 m | 40 | 15 | 41 | 20 | 35 |

## 2. Hình học

Không có số so Gold. Thay bằng số đo nội bộ trên bộ v1 (cùng `checks.py`, 9 luật):

| Chỉ số nội bộ | Vòng 1 (`r1_*_K2`) | Vòng 2 (`r2_*_K2`, bộ v1) |
| --- | ---: | ---: |
| Cờ `checks.py` / 10 cuboid ≤ 50 m | 80/423 = 1,89 | 43/417 = 1,03 |
| Cờ R_DAY (đáy, E2) | 16 | 8 |
| Cờ R_SIZE/R_BUS (kích thước, E3) | 19 | 8 |
| Cờ R_TRUC/R_NGUOC (hướng, E1) | 2 | 1 |
| Lỗi E1 ngược đầu tìm được trong audit (đã sửa) | 0 | 12 |

## 3. Đối chiếu với QC5 và audit

| Câu hỏi | Số liệu | Nhận xét |
| --- | --- | --- |
| Quyết định QC5 | **Rework**: 7/60 lỗi chính = 11,7% (Wilson 95%: 5,8–22,2%), ngưỡng ≤ 5%; 0 lỗi nặng; 5 frame quét còn chờ phân xử E5 | Không có Gold để đối chiếu quyết định |
| Lỗi phổ biến nhất trong QC5 | E7 lệch tâm 4/7, E6 hộp ma 2/7, E3 1/7; theo phần việc L4 3, L3 2, L5 2, L1 0, L2 0 | 5/7 ở xa hơn 29 m |
| Lỗi đó đã có trong audit chưa? | Audit r2 có 30 dòng E7 (17 đã sửa) và 11 dòng E6 (8 đã sửa). 7/7 hộp lỗi QC5 đều bị script gắn cờ nhưng người kiểm giữ lại | Lỗi đã được cảnh báo, nhưng quyết định giữ cờ ở dải xa chưa dựa trên số đo |
| Lỗi thật trong audit (đã sửa) | Vòng 1: 106 (22,6/100 cuboid T) · Vòng 2: 54 (12,6/100 cuboid T) | E2 30 → 2, E6 42 → 8; E1 0 → 12 |

## 4. Bài học và hành động (mỗi dòng có số)

1. **Cờ R_LECH ở dải xa phải đo trước khi giữ.** 7/7 lỗi QC5 nằm trên hộp đã có cờ, 5/7 ở > 29 m. Riêng L4, 3 hộp K2 (TE) ghi "cờ nhầm" sau khi chỉ xem camera và view Top/Side (QC-037, 038, 044) đều là lỗi thật. Hành động: mỗi cờ giữ lại ghi tỷ lệ điểm ngoài/trong và độ lệch tâm; mở lại mọi cờ R_LECH > 30 m (theo `decision.md`).
2. **Không dời hộp về tâm cụm điểm khi LiDAR chỉ thấy một mặt.** Ở L4 vòng 2, K1 dời 8 hộp 0,34–0,90 m về phía xe; K2 phải kéo lại 2 hộp (5 dòng audit nguồn K1). Hành động: dời tâm chỉ khi camera xác nhận thân xe; đo lại số dòng nguồn K1 ở lần lấy mẫu sau (mục tiêu 0).
3. **Kiểm hướng mọi xe ≤ 30 m bằng camera.** E1 ngược đầu từ pre-label tăng 0 → 12 dòng khi vòng 2 bắt đầu xét hướng; R_NGUOC chỉ bắt được khi có ≥ 2 xe cùng làn. Hành động: đề xuất CR kiểm hướng bắt buộc, đếm E1 ở lần QC sau.
4. **R_DAY cần lọc điểm nhiễu dưới nền.** Ở L4 s02f35, 33 điểm ở z ≈ −13 m kéo nền ước lượng xuống −13,18 m, gắn E2 sai cho hộp đã đúng đáy. Hành động: bỏ điểm thấp hơn trung vị vành ngoài > 1 m trước khi lấy phân vị 5 (TB).

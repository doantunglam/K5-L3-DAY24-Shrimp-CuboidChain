# Khung present.pdf · 5 slide (TE)

> Nguồn để dựng `present.pdf`. Chỉ bảng, biểu đồ, sơ đồ; không ảnh CVAT/camera/BEV. Mỗi kết luận phải có số (thiếu số: −5/câu).
> Không xếp hạng người kiểm: số liệu chỉ gộp theo lát, mã lỗi, lượt.

| # | Slide | Nội dung | Nguồn số | Người cấp |
| --- | --- | --- | --- | --- |
| 1 | Dây chuyền và lô | 30 frame, 5 phần việc, sơ đồ T→K1→K2 hai vòng; số cuboid r0 → r2 | `schedule*.csv`, snapshots | TA |
| 2 | Lỗi tìm thấy | Biểu đồ cột số lỗi E1–E8 vòng 1 vs vòng 2; điểm yếu chính + hành động đo được | `audit_log_r1/r2.csv` | TC |
| 3 | Script và cổng QC | ≥ 6 luật, recall = a/b, precision = c/d mỗi luật; số cờ còn lại ở vòng 2 | `script_report.md`, `checks.py` | TB |
| 4 | QC5 và quyết định | ≥ 60 cuboid ≤ 50 m, số lỗi mẫu, số frame quét, quyết định Release/Hold/Rework + căn cứ | `qc5.csv`, `qc5-frames.csv`, `decision.md` | TD |
| 5 | Gold và cải thiện | F1 theo lớp, ca ngược đầu, sai đáy/kích thước; bảng chỉ số cá nhân v0 → v1 so mục tiêu | `gold_report.md`, `member_report_v*.md` | TE |

Trạng thái số liệu: `main` tại commit `2f459e6` (đủ bộ v1 5 phần việc, QC5, `decision.md`). Cờ đo bằng `checks.py` hiện hành (9 luật, có `R_BUS`). `—` = chưa có file.

## Slide 1 · Dây chuyền và lô

Sơ đồ: Pre-label (PointPillars, Day 14) → T → K1 → K2, chạy 2 vòng; mỗi người giữ 1 vai T, 1 vai K1, 1 vai K2 mỗi vòng. Vòng 2: giữ tác giả và frame, đổi K1 ↔ K2; T vòng 2 bắt đầu từ `r1_L<n>_K2`.

| Lát | Frame | Vòng 1 T / K1 / K2 | Vòng 2 T / K1 / K2 |
| --- | --- | --- | --- |
| L1 | s02f07 s03f15 s05f40 s01f39 s03f18 s05f09 | TA / TB / TC | TA / TC / TB |
| L2 | s02f01 s02f21 s02f42 s03f01 s03f24 s03f58 | TB / TC / TD | TB / TD / TC |
| L3 | s04f14 s04f29 s04f47 s05f02 s05f26 s05f43 | TC / TD / TE | TC / TE / TD |
| L4 | s01f23 s01f48 s02f03 s02f35 s03f13 s03f55 | TD / TE / TA | TD / TA / TE |
| L5 | s04f24 s04f57 s05f15 s05f46 s01f45 s02f34 | TE / TA / TB | TE / TB / TA |

Số cuboid theo bước (biểu đồ đường hoặc cột nhóm, 5 lát × 7 bước):

| Lát | r0 (pre-label) | r1 T | r1 K1 | r1 K2 | r2 T | r2 K1 | r2 K2 | r2 K2 / r0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | 127 | 100 | 102 | 102 | 100 | 100 | 103 | 81% |
| L2 | 63 | 56 | 55 | 55 | 54 | 52 | 52 | 83% |
| L3 | 156 | 104 | 104 | 104 | 104 | 100 | 99 | 63% |
| L4 | 182 | 119 | 88 | 79 | 79 | 78 | 78 | 43% |
| L5 | 133 | 89 | 89 | 92 | 92 | 93 | 93 | 70% |
| **Tổng** | **661** | **468** | **438** | **432** | **429** | **423** | **425** | **64%** |

Thông điệp:
- Pre-label dư khoảng 36% hộp (661 → 425). Phần lớn bị cắt ngay ở T vòng 1 (661 → 468, −193); cả vòng 2 chỉ còn thay đổi −7 hộp (432 → 425).
- L4 giảm mạnh nhất (182 → 78, còn 43%): K1 vòng 1 xóa 31 hộp ma, K2 xóa thêm 9.
- Hộp được thêm lại ở K (L1 +3, L5 +3 vòng 1, L5 +1 vòng 2): đều là E5 thiếu vật.
Cần thêm: chi phí chỉnh sửa (`prelabel.py cost`) mỗi lát nếu còn thời gian.

## Slide 2 · Lỗi tìm thấy (vòng 1 vs vòng 2)

Nguồn: `audit_log_r1.csv` (156 dòng) và `audit_log_r2.csv` (89 dòng). "Lỗi thật" = dòng `da_sua = co`; còn lại là cờ nhầm đã xác nhận (vòng 1: 50, vòng 2: 35).

Biểu đồ cột nhóm: lỗi thật theo mã, vòng 1 vs vòng 2.

| Mã | Ý nghĩa | Vòng 1: K1 / K2 (mọi dòng) | **Vòng 1 lỗi thật** | Vòng 2: K1 / K2 (mọi dòng) | **Vòng 2 lỗi thật** |
| --- | --- | ---: | ---: | ---: | ---: |
| E1 | hướng | 0 / 1 | 0 | 9 / 5 | 12 |
| E2 | đáy | 28 / 16 | 30 | 7 / 1 | 2 |
| E3 | kích thước | 6 / 11 | 9 | 9 / 11 | 11 |
| E4 | lớp | 4 / 4 | 4 | 1 / 2 | 1 |
| E5 | thiếu vật | 3 / 3 | 6 | 1 / 2 | 3 |
| E6 | hộp ma | 33 / 11 | 42 | 8 / 3 | 8 |
| E7 | lệch tâm | 8 / 27 | 14 | 19 / 11 | 17 |
| E8 | che khuất | 1 / 0 | 1 | 0 / 0 | 0 |
| **Tổng** | | **83 / 73** | **106** | **54 / 35** | **54** |

Phân rã lỗi thật:

| | Vòng 1 (106) | Vòng 2 (54) |
| --- | --- | --- |
| Mức nặng / chính / nhẹ | 8 / 91 / 7 | 15 / 34 / 5 |
| Nguồn T / PL / K1 | 69 / 36 / 1 | 33 / 16 / 5 |
| Tìm ở K1 / K2 | 76 / 30 | 31 / 23 |
| Lỗi thật / 100 cuboid T | 106 / 468 = 22,6 | 54 / 429 = 12,6 |

Thông điệp:
- Lỗi thật giảm một nửa: 106 → 54 (22,6 → 12,6 lỗi/100 cuboid tác giả).
- E2 đáy và E6 hộp ma gần như hết: E2 30 → 2, E6 42 → 8. Đây là hai mã được đưa vào cổng QC tác giả.
- Còn lại chủ yếu E7 lệch tâm (17) và **E1 ngược đầu tăng 0 → 12** (12 dòng mức nặng). Hầu hết E1 có từ pre-label (yaw giữ nguyên từ r0) và vòng 1 không ai xét hướng; vòng 2 mới bắt đầu xoay 180°.
- 5 lỗi có nguồn K1 ở vòng 2: K1 dời hộp về phía xe "theo cụm điểm" khi chỉ thấy mặt gần (L4), K2 kéo lại.
Hành động đo được: E1 ngược đầu cần luật/quy tắc kiểm hướng bằng camera ở mọi hộp ≤ 30 m (đề xuất CR mới).

## Slide 3 · Script và cổng QC

- 9 luật trong `checks.py`: R_DAY (E2), R_SIZE (E3), R_PTS (E6), R_LOP (E4), R_LECH (E7, tách E6 khi tỷ lệ điểm ngoài > 0,40), R_TRUC (E1 lệch), R_NGUOC (E1 ngược đầu), R_TRUNG (E6 trùng), R_BUS (E3, CR-L2-02). E5 và E8 không có luật.
- Vòng 1 (10 snapshot, 98 dòng audit đối chiếu được, theo `script_report.md`): recall 50/98 = 0,51 → **70/98 = 0,71** sau chỉnh luật; precision tối thiểu 50/233 = 0,21 → 70/231 = 0,30.
- Vòng 2 (đủ 5 phần việc, `script_report.md` mục 9): recall **17/46 = 0,37**, precision tối thiểu **17/123 = 0,14**; chấm theo hộp (gắn cờ bất kỳ mã) 29/44. Cổng QC xử lý cờ trước khi chuyền, nên lỗi K tìm được phần lớn là lỗi luật bỏ sót; 17 cờ khớp đều nằm ở 3 snapshot làm cổng chưa kỹ.
- Bộ v1 `r2_L*_K2` còn **43 cờ** (L1 9, L2 6, L3 18, L4 7, L5 3).

Số cờ `checks.py` theo bước (biểu đồ cột, cờ/10 cuboid ≤ 50 m):

| Bước | L1 | L2 | L3 | L4 | L5 | Tổng cờ / cuboid | Cờ/10 cuboid |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| r0 pre-label | 80 | 38 | 105 | 157 | 95 | 475 / 661 | 7,19 |
| r1 T | 26 | 20 | 37 | 50 | 33 | 166 / 459 | 3,62 |
| r1 K2 | 15 | 11 | 37 | 16 | 1 | 80 / 423 | 1,89 |
| r2 T (sau cổng QC) | 18 | 7 | 30 | 13 | 2 | 70 / 421 | 1,66 |
| r2 K2 | 9 | 6 | 18 | 7 | 3 | 43 / 417 | 1,03 |

Cờ còn lại trên K2 theo mã: vòng 1 E7 34, E3 19, E2 16, E6 6, E4 3, E1 2; vòng 2 E7 19, E2 8, E3 8, E6 5, E4 2, E1 1.

Thông điệp:
- Cờ trên bản cuối giảm 80 → 43 (1,89 → 1,03 cờ/10 cuboid); mọi cờ còn lại ở vòng 2 đều có dòng giữ kèm lý do trong `flags_L<n>_r2_*.csv` hoặc audit.
- Cờ nhầm còn biết: R_DAY bắn sai khi có điểm nhiễu dưới nền (L4 s02f35, 33 điểm ở z ≈ −13 m làm nền ước lượng −13,18 m). Đề xuất lọc điểm thấp bất thường.
- Lỗi luật không bắt: E1 ngược đầu (R_NGUOC chỉ xét khi có ≥ 2 xe cùng làn), E5.

## Slide 4 · QC5 và quyết định

Nguồn: `qc5.csv`, `qc5-frames.csv`, `decision.md` (TD, seed 24, mốc `dacfc82`).

| Mục | Số |
| --- | --- |
| Mẫu | 60 hộp ≤ 50 m: 12/phần việc, 20 ở 30–50 m, 5 Truck/Bus, 19 ở 5 frame khó |
| Lỗi nặng / chính / nhẹ | 0 / **7** / 0 |
| Tỷ lệ lỗi chính | 7/60 = **11,7%** (Wilson 95%: 5,8–22,2%), ngưỡng ≤ 5% |
| Lỗi theo phần việc | L1 0, L2 0, L3 2, L4 3, L5 2 |
| Lỗi theo mã | E7 4, E6 2, E3 1 |
| Quét frame | 5/5 frame, 0 E5 xác minh, 5 frame chờ phân xử |
| **Quyết định** | **Rework** (luật 4: 11,7% > 5%, cận dưới Wilson cũng > 5%) |

Biểu đồ: cột lỗi QC5 theo phần việc, tô theo mã.

Thông điệp:
- 7/7 hộp lỗi đều đã bị script gắn cờ (R_LECH hoặc R_SIZE) nhưng người kiểm giữ lại; 5/7 ở xa hơn 29 m.
- 3 lỗi L4 (QC-037, 038, 044) là 3 hộp K2 L4 ghi "cờ nhầm": quyết định giữ cờ ở dải xa cần số đo, không chỉ nhìn camera.
- Việc tiếp: sửa 7 hộp, mở lại mọi cờ R_LECH > 30 m, quét lại 5 frame, khóa bộ mới, lấy mẫu seed khác.

## Slide 5 · Gold và cải thiện

Gold: Coach không cung cấp bộ Gold cho buổi này, nên slide không có F1 hay sai số so Gold (xem `gold_report.md`). Đánh giá chất lượng bộ v1 dựa trên QC5 (slide 4).

Chỉ số cá nhân (v0 cam kết → v1 đo lại, nguồn `member_report_v0/v1_*.md`):

| Người | Chỉ số | Vòng 1 | Mục tiêu | Vòng 2 | Điểm cải thiện |
| --- | --- | ---: | ---: | ---: | ---: |
| TA | cờ R_LECH/10 cuboid trên `r<n>_L1_T` | 1,73 | ≤ 0,85 | 0,71 | 1,00 |
| TB | cờ `checks.py`/10 cuboid trên `r<n>_L2_T` | 3,2 | ≤ 1,5 | 1,3 | 1,00 |
| TC | số cờ E7 còn lại sau lượt K mình kiểm | 19 | ≤ 12 | 10 | 1,00 |
| TD | dòng E6 của K1/10 cuboid trên `r<n>_L4_T` | 2,61 | ≤ 0,80 | 0,13 (1/79) | 1,00 |
| TE | cờ E2/10 cuboid ≤ 50 m trên `r<n>_L5_T` | 1,84 | ≤ 0,60 | 0,00 (0/90) | 1,00 |

Điểm cải thiện = (vòng 1 − vòng 2) / (vòng 1 − mục tiêu), chặn trong 0..1.
Chỉ số phụ TA (E5 mà K2 tìm thêm sau K1 L4): vòng 1 = 3 → vòng 2 = 0 (K2 L4 không thêm hộp), mục tiêu ≤ 1.

Lưu ý khi trình bày: cả 5 chỉ số đạt, nhưng một phần do bản T vòng 2 bắt đầu từ bản K2 vòng 1 (đã sạch hơn), không chỉ do thay đổi cách làm; mỗi báo cáo v1 đã ghi rõ điều này.

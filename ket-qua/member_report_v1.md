# Member report v1 · nhóm Shrimp (L3)

Gộp 5 báo cáo cá nhân viết sau vòng 2, theo thứ tự TA, TB, TC, TD, TE. Bản gốc từng người ở `ket-qua/member_reports/`.

# Member report v1 · TA (doantunglam)

Viết sau vòng 2. Số liệu lấy từ snapshot và audit đã nộp trên `main`, đo bằng `checks.py` hiện hành, không lấy từ gold. Chỉ số phụ đã đo sau khi có `r2_L4_K2.csv` và audit lượt 3 của L4 (TE).

## Chỉ số cá nhân (cam kết ở v0)

**Số cờ `R_LECH` của `checks.py` trên snapshot tác giả của tôi, tính trên 10 cuboid trong 50 m.**

| | Cờ R_LECH | Cuboid trong 50 m | Trên 10 cuboid |
| --- | ---: | ---: | ---: |
| Vòng 1 (`r1_L1_T.csv`) | 17 | 98 | 1,73 |
| Vòng 2 (`r2_L1_T.csv`) | 7 | 99 | **0,71** |
| Mục tiêu | | | ≤ 0,85 |

**Đạt mục tiêu.** Cách đo: `python ket-qua/checks.py ket-qua/snapshots/r2_L1_T.csv --data-vf <Data-VF>`, đếm `luat = R_LECH`, chia cho `cuboid`, nhân 10. Cùng phần việc L1, cùng 6 frame. Hai điều cần nói rõ: (1) luật `R_LECH` ở vòng 2 đã được TB đổi (tỷ lệ điểm ngoài trên 0,40 gắn E6 thay E7, tên luật vẫn là `R_LECH`), nên số vòng 1 và vòng 2 không đo cùng một ngưỡng gắn mã nhưng cùng một điều kiện bắn cờ; (2) tổng số cờ trên snapshot không giảm đều: vòng 1 có 23 cờ (R_LECH 17, 6 cờ khác), vòng 2 có 18 cờ (R_LECH 7, R_SIZE 6, R_LOP 3, R_BUS 1, R_DAY 1). Cờ R_BUS là luật mới ở vòng 2, và 8 hộp còn cờ lớp hoặc kích thước (R_SIZE, R_LOP) được giữ nguyên chờ K1 kiểm, nên chỉ số R_LECH đạt không có nghĩa snapshot sạch.

## Việc đã làm (vòng 2)

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L1 | T | `r2_L1_T.csv` 100 cuboid (task 39) từ pre-label 127 hộp: giữ 65, sửa 16, xóa 46, thêm 19 (chi phí sửa 40,8, tiết kiệm 59,2%). Với mỗi cờ `R_LECH`, `R_DAY`, `R_BUS` tôi đo cụm điểm LiDAR quanh hộp trước khi sửa: 37 hộp sửa đợt đầu (29 hạ đáy, 8 dời tâm), 14 hộp đợt hai (9 dời tâm, 4 Bus chỉnh rộng về 2,4–2,9 m theo CR-L2-02, 1 hạ đáy). |
| L4 | K1 | `r2_L4_K1.csv` 78 cuboid (task 40), nguồn `r2_L4_T.csv` của TD, 79 hộp (tiết kiệm 94,7%). 10 dòng audit lượt 2: 9 dòng E7 (lệch 0,34–0,90 m) và 1 dòng E6 (hộp ma trên bụi cây, 288 điểm trong hộp, camera cam01 không thấy xe). Hai lỗi script không bắt: E7 ở 4727, E6 ở 4730. |
| L5 | K2 | Không làm. TC làm `r2_L5_K2.csv` (93 cuboid, task 74) sau K1 của TB; Lead chấp nhận bản này. |
| Lead | — | gộp các PR vòng 2, chốt `guideline_v1.md` (CR-L2-01, 02, 03), sửa `script_report.md` cho khớp v1, thêm `TEAM.md` và `member_report_v0.md` vào `ket-qua/`. |

## Chỉ số phụ (vai K1, L4)

Số vật thiếu (E5) mà K2 tìm thêm sau lượt K1 của tôi ở L4: vòng 1 = 3, vòng 2 = **0** (mục tiêu ≤ 1, **đạt**). Cách đo: đếm dòng `ma_loi = E5` ở `audit_log_r2.csv`, `lat = L4`, `luot = 3` (TE kiểm K2 sau K1 của tôi); không có dòng nào. Hạn chế: chỉ số đo thiếu vật, không đo lỗi khác. Cùng lượt K2 đó TE ghi 2 lỗi **E7 mức chính nguồn K1** (hộp 5032 và 5043, tôi dời tâm 0,90 m theo cụm điểm chỉ thấy mặt gần nên hộp lệch). Đây là lỗi do lượt của tôi, nằm ngoài chỉ số phụ nhưng cần ghi nhận.

## Ba kết luận

1. **Đo cụm điểm trước khi bỏ qua một cờ `R_LECH` là thay đổi đã đạt hiệu quả:** 17 cờ xuống 7 trên cùng một phần việc (1,73 xuống 0,71 cờ trên 10 cuboid). Một phần giảm do tôi dời hộp theo cụm điểm, nhưng tôi chưa tách được phần nào do pre-label vòng 2 khác vòng 1, nên không gán toàn bộ cho thay đổi này.
2. **Cờ chỉ bắt lỗi hình học, không bắt hộp ma:** ở L4 tôi tìm ra thêm 1 hộp ma (E6) và 1 lệch tâm (E7) mà `checks.py` không báo. Hộp ma có 288 điểm trong lòng vì nằm trên bụi cây; số điểm không thay được ảnh camera. Quy tắc kiểm cần giữ camera bắt buộc với E5, E6.
3. **Tám hộp lớp hoặc kích thước chưa xử lý** (Car quá cao hoặc dài, một Truck 12 m với cụm điểm 2,5 m, một Pedestrian cao 2,3 m): tôi chỉ có số đo cụm điểm và đề xuất, chưa có kết luận từ camera, nên để K1 (TC) kiểm. Đây là phần còn mở của L1.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc

Ba đề xuất đã duyệt (CR-L2-01, CR-L2-02, CR-L2-03) tác động E4, E3 và E8. E6 (hộp ma) và E7 (lệch tâm) vẫn chưa có đề xuất; đã nêu ở v0 và chưa soạn kịp trước vòng 2.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Một số nhận định (ví dụ phần giảm cờ do nguyên nhân nào) là suy luận của tôi, không phải số đo.

# Member report v1 · TB (plastma65)

Ghi sau vòng 2. Số liệu lấy từ snapshot, audit và tệp cổng QC đã nộp trên `main`, không lấy từ gold. Bản v0: `member_report_v0_TB.md`.

Vai vòng 2 (`schedule_r2.csv`): tác giả L2 (task 53), K1 L5 (task 54), K2 L1 (task 55). Vai chung: Sprint script (`checks.py`, `script_report.md`).

## Chỉ số cá nhân: kết quả vòng 2

Chỉ số chốt ở v0: số cờ `checks.py` còn lại trên snapshot tác giả L2, tính trên 10 cuboid. Đo bằng cùng bản `checks.py` của vòng 1 (commit `3b26458`, 8 luật, chưa có `R_BUS`), cùng 6 frame L2.

| | Vòng 1 `r1_L2_T` | Vòng 2 `r2_L2_T` | Mục tiêu |
| --- | --- | --- | --- |
| Cờ / cuboid | 18/56 (E2 10, E7 8) | 7/54 (E2 2, E7 5) | ≤ 8/56 |
| Trên 10 cuboid | 3,2 | **1,3** | ≤ 1,5 |

Tỷ lệ đạt mục tiêu = (1,3 − 3,2) / (1,5 − 3,2) = 1,12, giới hạn còn **1,0**. Cả 7 cờ còn lại đều có lý do giữ kèm số đo trong `flags_L2_r2_T.csv`. Đo bằng luật hiện tại (có `R_BUS`) cũng ra 7 cờ.

## Điểm yếu v0 và kết quả vòng 2

| Điểm yếu (v0) | Hành động đo được | Kết quả vòng 2 |
| --- | --- | --- |
| E2 chiếm 8/12 lỗi thật của bản T L2: giữ đáy pre-label vì cờ `R_DAY` sát ngưỡng | Mở view Side cho mọi cờ E2, không bỏ cờ chỉ vì sát ngưỡng | K1 (TD) ghi **0 lỗi E2** trên `r2_L2_T`; 2 cờ E2 còn lại có số đo (điểm thấp nhất ngang đáy hộp). Đạt |
| E7: 3 xe lệch 0,67–1,32 m bị gắn cờ nhưng không xử lý | Đo tâm cụm điểm theo hệ hộp, kiểm camera | K1 ghi **0 lỗi E7**. 4 cờ E7 giữ lại là xe LiDAR chỉ thấy một mặt; bản K2 cuối giữ đúng vị trí của tôi. Đạt |
| K1 L1 vòng 1 bỏ qua 17 cờ E7 tỷ lệ thấp, K2 tìm lại 11 lỗi | Không bỏ cờ nào khi chưa đo; khi kiểm, tìm thêm cụm điểm chưa có hộp trong 30 m (E5) | K1 L5: gom cụm điểm ngoài hộp rồi chiếu camera, tìm được **1 E5 nặng** mà bản T bỏ sót; K2 (TC) không tìm thêm lỗi nào trên `r2_L5_K1` (93/93 hộp giữ nguyên). K2 L1: đo và chiếu camera đủ 17 cờ trên `r2_L1_K1`, sửa 8, giữ 9 có số đo; tìm thêm **2 E5** (1 nặng ở 20,6 m). Đạt |
| Thao tác CVAT: 2 hộp Track, 5 hộp nghiêng, xuất lại 3 lần | Chỉ vẽ Shape, chỉ xoay ở view Top | `fix_tilt` báo 0 hộp nghiêng ở cả task 53 và 54; mọi hộp là Shape. Đạt |

## Lỗi thật trên bản T của tôi (audit lượt 2)

| | Vòng 1 (TC kiểm, `r1_L2_T`) | Vòng 2 (TD kiểm, `r2_L2_T`) |
| --- | --- | --- |
| Lỗi thật / cuboid | 12/56 | 12/54 |
| Theo mã | E2 8, E7 3, E6 1 | **E1 8**, E3 2, E6 2 |
| Mức | 12 chính | **8 nặng**, 4 chính |
| Nguồn | PL 6, T 6 | PL 6, T 6 |

Số lỗi thật không giảm. Lỗi đáy và lệch tâm đã hết, nhưng xuất hiện **8 hộp ngược đầu 180°** (E1 nặng). Cả 8 hộp có hướng do pre-label hoặc tôi giữ nguyên, ngược chiều các xe cùng làn. `checks.py` không bắt được loại lỗi này vì hộp xoay 180° vẫn song song cụm điểm, và tôi chỉ kiểm hướng khi có cờ.

## Việc đã làm ở vòng 2

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L2 | T | `r2_L2_T.csv` 54 cuboid (task 53). Cổng QC: 13 dòng, sửa 6 (xóa 1 hộp ma, thu rộng 2 Bus theo CR-L2-02, nâng cao 2 người), giữ 7 có số đo. Chỉ số 3,2 → 1,3 |
| L5 | K1 | `r2_L5_K1.csv` 93 cuboid (task 54). Thêm 1 Pedestrian bị sót (E5 nặng), ghi 2 cờ nhầm có lý do. 3 dòng audit lượt 2 |
| L1 | K2 | `r2_L1_K2.csv` 103 cuboid (task 55). 12 lỗi thật trên `r2_L1_K1`: **1 E1 nặng** (xe ngược đầu, s03f18 6197), **1 E4 nặng** (Car đặt trên 2 người đi bộ, thay bằng 2 Pedestrian), **2 E5** (1 nặng), 2 E7, 6 E3. Cổng QC: 17 → 9 cờ, cả 9 giữ có số đo (`flags_L1_r2_K2.csv`). 19 dòng audit lượt 3 (12 lỗi, 7 cờ nhầm) |
| Sprint script | — | Thêm `R_BUS` (CR-L2-02, luật thứ 9). `script_report.md`: đo vòng 1 trên đủ 5 phần việc (recall 50/98 → 70/98 sau chỉnh luật), mục 8–9 vòng 2 trên L2, L3, L5 |
| Kiểm chuyền | — | So snapshot giữa các lượt, phát hiện K2 L2 bản đầu nạp nhầm `r2_L2_T` (mất 8 hộp K1 đã xoay, 2 hộp ma) và 3 xe bị dời vào tâm cụm điểm; TC làm lại, bản cuối khớp K1 52/52. Phát hiện `r2_L3_K1` dựng từ bản T cũ nên mất 3 Bus đã sửa |

## Kết luận

1. Chỉ số cá nhân đạt mục tiêu: cờ trên 10 cuboid giảm 3,2 → 1,3 (mục tiêu ≤ 1,5), tỷ lệ đạt 1,0. Lỗi E2 và E7 thật trên bản T giảm từ 11 xuống 0.
2. Lỗi thật trên bản T giữ nguyên 12 (12/56 → 12/54) và nặng hơn: 8/12 là ngược đầu 180°. Chỉ số dựa trên cờ script không phản ánh được lỗi script không có luật.
3. Áp dụng ngay bài học E1 khi làm K2 L1: so hướng mọi xe với các xe cùng làn và chiếu camera, bắt được 1 xe ngược đầu và 1 hộp Car đặt nhầm trên người đi bộ mà không luật nào gắn cờ. Hành động tiếp theo: làm bước này cho mọi hộp xe trước khi lưu (mục tiêu 0 lỗi E1); đề xuất thêm luật vào `checks.py`: hướng hộp lệch khoảng 180° so với trung vị hướng các xe cùng làn thì gắn E1.

# Member report v1 · TC (duchanhdev)

Viết sau vòng 2. Số liệu đo bằng `checks.py` hiện hành trên các snapshot đã nộp, không lấy từ gold. Lệnh: `python ket-qua/checks.py ket-qua/snapshots/<snapshot>.csv --data-vf Data-VF/Data-VF`.

## Chỉ số cá nhân (cam kết ở v0)

**Số cờ E7 còn sót trên snapshot của lượt kiểm tôi phụ trách: mục tiêu giảm từ 19 xuống ≤ 12 ở vòng 2.**

| Lượt kiểm | Snapshot | Hộp | Cờ E7 | Cờ tổng | Theo mã lỗi |
| --- | --- | ---: | ---: | ---: | --- |
| v1 L1 K2 | `r1_L1_K2.csv` | 100 | 9 | 15 | E7 9, E3 4, E2 1, E6 1 |
| v1 L2 K1 | `r1_L2_K1.csv` | 55 | 6 | 11 | E7 6, E2 2, E3 2, E6 1 |
| v2 L1 K1 | `r2_L1_K1.csv` | 99 | 4 | 17 | E3 7, E4 3, E6 3, E7 4 |
| v2 L2 K2 | `r2_L2_K2.csv` | 52 | 4 | 6 | E7 4, E2 2 |
| v2 L5 K2 | `r2_L5_K2.csv` | 91 | 2 | 3 | E7 2, E3 1 |

Tổng E7 trên 3 lượt K vòng 2: **10 cờ** (L1 4, L2 4, L5 2). Mục tiêu ≤ 12 cho cùng nhóm lượt kiểm ở vòng 1 (L1 K2 + L2 K1 = 15 E7) → **đạt**. Cách đo giống v0: đếm cờ có `ma_loi = E7` sau khi tôi kiểm, trên cùng bộ 6 frame mỗi phần.

## Việc đã làm (vòng 2)

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L3 | T | `r2_L3_T.csv` 104 cuboid (task 73, từ `r1_L3_K2`): sửa 15 hộp (10 dời theo cụm, 5 đáy), sau đó chỉnh rộng 3 Bus theo CR-L2-02 (2,90/2,90/2,40 m). Cờ 37 → 30. |
| L2 | K2 | `r2_L2_K2.csv` 52 cuboid (task 76, từ `r2_L2_K1`): giữ 8 hướng và 2 hộp ma đã xoá của K1; sửa 3 hộp theo cụm rồi trả lại vị trí K1 vì xe chỉ thấy một mặt. Cờ 6. |
| L5 | K2 | `r2_L5_K2.csv` 93 cuboid (task 74, từ `r2_L5_K1`): 3 cờ đã xem, 2 là cờ nhầm, 1 E3 thật (Car cao 1,15 m). |
| L1 | K1 | `r2_L1_K1.csv` 100 cuboid (task 77, từ `r2_L1_T`): đo mép cụm cho cả 18 cờ, chỉ hạ đáy hộp 4907 (0,30 m), giữ 17 cờ còn lại. |
| Guideline | — | v0; đề xuất v1 (CR-L2-01/02/03) đã được Lead chốt thành `guideline_v1.md`. |

## Ba kết luận

1. **So mép cụm (p2–p98) thay vì tâm trung bình là thay đổi đã đạt hiệu quả:** ở L1 K1, tâm cụm khiến tôi định dời 9 hộp, nhưng so mép cho thấy chỉ 1 hộp cần hạ đáy; tôi đã hoàn 8 hộp kia. Cùng với L2 K2 (trả 3 hộp về K1), đây là bằng chứng rằng với vật chỉ thấy một mặt, tâm cụm không phải tiêu chí đúng.
2. **Mã cờ bắt đúng điều kiện nhưng không đồng nghĩa với hộp sai:** E7 còn 4 ở L1 K1 và 4 ở L2 K2, trong đó phần lớn là Cyclist có cụm rộng hơn hộp hoặc hộp có thể gộp hai vật. Cần camera mới kết luận được, nên tôi giữ nguyên và ghi lý do.
3. **Cờ E3/E4 ở lớp lớn (Bus, Truck) là phần mở lớn nhất:** L1 K1 còn 7 E3 và 3 E4, L3 T còn 7 E3, chủ yếu là rộng cụm lớn hơn hộp hoặc chiều dài không khớp. Đây là những hộp cần xem ảnh, không sửa bằng số.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc

- Đã duyệt: CR-L2-01/02/03 (kích thước theo lớp, rộng Bus 2,4–2,9 m, ngưỡng che khuất).
- Đề xuất mới cho `script_report` mục 8–9: (a) thêm luật E1 so hướng hộp với trung vị hướng xe cùng làn, vì 8/12 lỗi L2 là hộp ngược đầu 180° mà `R_NGUOC`/`R_TRUC` không bắt; (b) với E6, đối chiếu camera thay vì số điểm trong hộp, vì hộp ma trên bụi cây vẫn có nhiều điểm.

## Lưu ý

Báo cáo là phản hồi nghề nghiệp, không dùng để xếp hạng. Các nhận định về nguyên nhân giảm cờ là suy luận của tôi, không phải số đo. Trong phiên này tôi đã tự sửa nhiều lỗi (dựng K2 sai bản gốc, dời hộp khi chỉ thấy một mặt); các con số trên là bản cuối đã đối chiếu với nguồn.

# Member report v1 · TD (thinhnguyen83205)

Ghi sau vòng 2. Số liệu lấy từ snapshot và audit đã nộp, không lấy từ gold.

## Chỉ số cá nhân: số dòng E6 trên 10 cuboid

| | Vòng 1 | Vòng 2 | Mục tiêu |
| --- | ---: | ---: | ---: |
| Số dòng E6 do K1 ghi trên `r<n>_L4_T.csv` | 31 | 1 | |
| Số cuboid của `r<n>_L4_T.csv` | 119 | 79 | |
| **E6 / 10 cuboid** | **2,61** | **0,13** | **≤ 0,80 → đạt** |
| Hộp tôi thêm mới | 37 | 0 | |
| Trong đó bị ghi E6 | 27 | 0 (hộp ma duy nhất là 4730 ở s01f48, có từ trước) | |
| Cờ R_LECH | 40/119 | 10/79 | |

Cách đo giữ nguyên như v0: đếm các dòng `audit_log_r<n>.csv` có `lat = L4`, `luot = 2`, `ma_loi = E6`, chia cho số cuboid, nhân 10.

Đọc kết quả cho đúng:
- Vòng 2 bắt đầu từ `r1_L4_K2.csv` của TA, bản này đã sạch phần lớn hộp ma.
- Ở vòng 2, tôi không thêm và không xóa hộp nào. Tôi chỉ sửa 3 hộp Bus theo CR-L2-02.
- Vì vậy, nếu số vòng 2 thấp, phần lớn là nhờ dữ liệu đầu vào đã sạch, chưa chứng minh được thói quen của tôi đã thay đổi. Bằng chứng trực tiếp hơn là cờ R_LECH giảm từ 40 xuống 10. Với cả 10 cờ, tôi đã mở view Top, Side và camera, rồi ghi lý do giữ hộp trong `flags_L4_r2_T.csv`.

## Lỗi tôi tự để sót: hộp 4749 ở s02f35

Ở cổng QC của lượt T vòng 2, R_DAY báo đáy hộp 4749 lệch 11,8 m. Tôi đã kiểm tra lại:
- con số 11,8 m là do điểm nhiễu ở z ≈ −12,6 m kéo ước lượng mặt đường xuống;
- sau khi lọc các điểm z < −4 m, đáy hộp thật sự lơ 0,43 m, tức là lỗi E2.

Tôi không sửa hộp này mà ghi `sot` trong log cổng QC (PR #44) để đo xem K1 có bắt được không. Kết quả: TA có bắt hộp 4749, nhưng ghi là E7 (tâm lệch 0,90 m), không ghi E2. Vậy đáy lơ 0,43 m vẫn chưa được ai ghi nhận. Đây là ví dụ cho việc một hộp có hai lỗi mà người kiểm chỉ ghi một. Ngoài ra, K1 ghi 9/10 dòng là E7: cùng loại cờ R_LECH mà tôi đã giữ lại ở cổng QC kèm lý do "LiDAR chỉ thấy một mặt xe". Tôi và TA đánh giá khác nhau ở loại ca này, cần thống nhất trong guideline. Tôi đã báo TB thêm bước lọc z < −4 m vào R_DAY.

## Lượt kiểm của tôi ở vòng 2

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L2 | K1 | `r2_L2_K1.csv`, 52 cuboid, 12 dòng audit: 8 E1 nặng, 2 E3, 2 E6. Nguồn lỗi: 6 PL, 6 T. Script chỉ gắn cờ 1/12. |
| L3 | K2 | `r2_L3_K2.csv`, 99 cuboid, 6 dòng audit: E1 nặng (2160, thấy đèn hậu ở đầu hộp cũ), E7 (2156, lệch 0,94 m), E6 (2077, hộp ma), E3 ×3 (Bus 2139/2170/2168: K1 dựng từ bản T trước khi chỉnh rộng theo CR-L2-02). Cờ script giảm từ 22 xuống 18. |

## Bài học: lượt K1 tự gây thêm lỗi

Lần đầu nộp K1 của L2 (PR #52), tôi ghi 15 dòng. TB phản hồi, tôi kiểm tra lại và thấy 3 dòng sai, cả ba do chính tôi gây ra:
- **6261 (s03f58):** tôi xoay 180° nhầm. Camera thấy đèn hậu ở đúng đầu hộp cũ, và xe đi cùng chiều với làn (270°).
  - Nguyên nhân: tôi xác nhận nhiều ca xoay bằng một câu chung, không xem camera riêng cho từng hộp.
- **6248 và 6266:** công cụ hạ đáy lấy mặt đường từ vành 4 m quanh hộp. Vành này bắt phải mặt đường thấp hơn chỗ xe đạp đứng, nên đáy bị hạ xuống dưới điểm thấp nhất trong hộp 0,3–0,4 m.

Cách khắc phục (PR #55):
- trả cả ba hộp về như cũ và bỏ 3 dòng audit;
- thêm chặn vào `fix_box`: không hạ đáy xuống thấp hơn điểm p1 trong hộp trừ 0,1 m;
- tự đặt quy tắc: **mỗi lần xoay 180° phải có bằng chứng camera của chính hộp đó.** Hướng của xe bên cạnh không đủ làm bằng chứng.

Tôi áp quy tắc này ở K2 của L3. Hộp 2157 bị xoay chỉ vì hướng xe bên cạnh, không có bằng chứng camera. Tôi trả hộp về hướng của K1 và không ghi lỗi.

## Điều tôi làm khác nếu có vòng 3

- Với mỗi hộp xoay 180°, ghi rõ trong `ghi_chu` camera thấy gì (đèn hậu, kính lái, biển số).
- Lọc điểm nhiễu z < −4 m trước khi tin R_DAY.
- Giữ cổng QC trước khi nộp lượt T, và ghi lý do cho từng cờ được giữ.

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

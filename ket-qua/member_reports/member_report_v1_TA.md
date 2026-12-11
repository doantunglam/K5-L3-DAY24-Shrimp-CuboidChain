# Member report v1 · TA (doantunglam)

Viết sau vòng 2. Số liệu lấy từ snapshot và audit đã nộp trên `main`, đo bằng `checks.py` hiện hành, không lấy từ gold. Mục "Chỉ số phụ" đã cập nhật bằng `r2_L4_K2.csv` và audit lượt 3 của L4 (TE).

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

Số vật thiếu (E5) mà K2 tìm thêm sau lượt K1 của tôi: vòng 1 = 3, mục tiêu vòng 2 ≤ 1. **Vòng 2 = 0, đạt mục tiêu.** Cách đo: trong `audit_log_r2.csv`, các dòng L4 có `luot = 3`, `nguoi_kiem = TE` có 10 dòng (E7 4, E1 3, E2 1, E6 1, E3 1), không dòng nào mã E5. `r2_L4_K2.csv` có 78 cuboid, bằng `r2_L4_K1.csv`, và số hộp từng frame đều khớp (19, 17, 9, 9, 12, 12), nên K2 không thêm hộp nào. Giới hạn: một lượt K2 không tìm thêm vật thiếu chưa chứng minh L4 không còn vật thiếu, và 5 trong 10 dòng của TE là xác nhận cờ nhầm của script (`da_sua = khong`), không phải lỗi mới.

## Ba kết luận

1. **Đo cụm điểm trước khi bỏ qua một cờ `R_LECH` là thay đổi đã đạt hiệu quả:** 17 cờ xuống 7 trên cùng một phần việc (1,73 xuống 0,71 cờ trên 10 cuboid). Một phần giảm do tôi dời hộp theo cụm điểm, nhưng tôi chưa tách được phần nào do pre-label vòng 2 khác vòng 1, nên không gán toàn bộ cho thay đổi này.
2. **Cờ chỉ bắt lỗi hình học, không bắt hộp ma:** ở L4 tôi tìm ra thêm 1 hộp ma (E6) và 1 lệch tâm (E7) mà `checks.py` không báo. Hộp ma có 288 điểm trong lòng vì nằm trên bụi cây; số điểm không thay được ảnh camera. Quy tắc kiểm cần giữ camera bắt buộc với E5, E6.
3. **Tám hộp lớp hoặc kích thước chưa xử lý** (Car quá cao hoặc dài, một Truck 12 m với cụm điểm 2,5 m, một Pedestrian cao 2,3 m): tôi chỉ có số đo cụm điểm và đề xuất, chưa có kết luận từ camera, nên để K1 (TC) kiểm. Đây là phần còn mở của L1.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc

Ba đề xuất đã duyệt (CR-L2-01, CR-L2-02, CR-L2-03) tác động E4, E3 và E8. E6 (hộp ma) và E7 (lệch tâm) vẫn chưa có đề xuất; đã nêu ở v0 và chưa soạn kịp trước vòng 2.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Một số nhận định (ví dụ phần giảm cờ do nguyên nhân nào) là suy luận của tôi, không phải số đo.

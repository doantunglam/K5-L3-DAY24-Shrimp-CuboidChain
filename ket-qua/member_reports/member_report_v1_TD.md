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

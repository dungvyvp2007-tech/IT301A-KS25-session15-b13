# Phân tích giá tham chiếu thấp thứ k

## 1. Đầu vào và đầu ra

Cả ba hàm nhận `prices` là list[int] theo đơn vị nghìn đồng và `k` là int tính từ 1. Mỗi món chiếm một hạng dù trùng giá. Danh sách gốc luôn giữ nguyên.

| Hàm | Đầu vào | Khi hợp lệ | Khi rỗng hoặc k ngoài khoảng |
|---|---|---|---|
| kth_cheapest_v1 | list[int], int | int, giá tại vị trí k sau khi xếp tăng | Quy ước trả None |
| kth_cheapest_v2 | list[int], int | int, giá thứ k sau k lượt chọn | Quy ước trả None |
| reference_line | list[int], int | str, ví dụ `Giá thấp thứ 3: 99 nghìn` | Ưu tiên `Không có sản phẩm` nếu rỗng. Nếu có n món và k < 1 hoặc k > n, trả `k phải từ 1 đến n` với n thay bằng số món. |

## 2. Giải pháp 1 – Sắp xếp nổi bọt

Mỗi lượt đưa giá lớn nhất của đoạn chưa xếp về cuối đoạn bằng cách đổi chỗ các cặp liền kề sai thứ tự. Với danh mục mẫu, hai lượt đầu lần lượt cố định 459 và 389 ở cuối bảng.

1. **B1.** Kiểm tra k và sao chép danh sách.
2. **B2.** Đặt biên phải ở cuối bản sao. Duyệt từ trái đến biên, đổi chỗ nếu giá bên trái lớn hơn bên phải.
3. **B3.** Giảm biên phải một vị trí rồi lặp lại đến khi chỉ còn một phần tử chưa xét.
4. **B4.** Lấy phần tử có chỉ số k − 1. Với k = 3, kết quả là 99.

## 3. Giải pháp 2 – Sắp xếp chọn đến hạng k

Mỗi lượt tìm món rẻ nhất trong phần chưa chọn rồi đổi chỗ với món đầu đoạn đó. Ba lượt đầu trên dữ liệu mẫu chọn 75, 99 và 99, vì mỗi lượt chỉ loại một vị trí khỏi vùng tìm kiếm.

1. **B1.** Kiểm tra k và sao chép danh sách.
2. **B2.** Với i từ 0 đến k − 1, đặt chỉ số giá thấp nhất tạm thời bằng i.
3. **B3.** Duyệt các vị trí sau i. Khi gặp giá nhỏ hơn, ghi lại chỉ số mới.
4. **B4.** Đổi giá tại chỉ số đã ghi với giá ở i. Khi đó i + 1 món đầu là các món rẻ nhất theo thứ tự tăng dần.
5. **B5.** Sau k lượt, trả phần tử ở chỉ số k − 1.

## 4. Số phép so sánh và thời gian

Chỉ đếm so sánh giữa hai giá. Với n món và k hợp lệ, số lần so sánh không phụ thuộc thứ tự ban đầu.

- V1 thực hiện (n − 1) + … + 1 = n(n − 1)/2 phép so sánh.
- V2 thực hiện (n − 1) + … + (n − k) = k(2n − k − 1)/2 phép so sánh. Với k = 3, công thức rút gọn thành 3n − 6.

Máy đo chạy Python 3.14.5 trên Windows 10 build 19045, CPU Intel64 Family 6 Model 142 Stepping 9. Với mỗi n, khởi tạo lại `random.Random(13)` và sinh n giá bằng `randint(10, 9000)`. Khi đếm, dùng lớp con của int tăng biến đếm mỗi lần gọi `__gt__` hoặc `__lt__`. Khi đo thời gian, dùng số nguyên thông thường và lấy trung bình 3 lần gọi bằng `timeit`, không tính tạo dữ liệu.

| n | V1 đếm | V2 đếm | V1 (ms) | V2 (ms) |
|---|---:|---:|---:|---:|
| 1.000 | 499.500 | 2.994 | 83,456 | 0,315 |
| 2.000 | 1.999.000 | 5.994 | 455,429 | 0,257 |
| 4.000 | 7.998.000 | 11.994 | 1.390,632 | 0,480 |

Số đếm khớp công thức ở cả ba kích thước. Thời gian dưới một mili giây có thể dao động theo tải máy.

## 5. So sánh

| Tiêu chí | V1 | V2 |
|---|---|---|
| Thời gian | O(n²) | O(nk), tuyến tính khi k cố định |
| Bộ nhớ phụ | O(n) cho bản sao | O(n) cho bản sao |
| Kết quả đo ở n = 4.000 | 1.390,632 ms | 0,480 ms |
| Dễ đọc, dễ bảo trì | Chỉ so sánh từng cặp cạnh nhau | Cần theo dõi chỉ số giá thấp nhất và giới hạn k lượt |
| Phù hợp với trang đăng bán | Xếp cả những giá không cần hiển thị | Chỉ chọn đủ k món, phù hợp khi k nhỏ và gọi nhiều lần |

## 6. Lựa chọn

Chọn V2 cho `reference_line`. Với 5.000 món và k = 3, mỗi lần gọi chỉ so sánh 14.994 cặp giá. Đo bằng `timeit` cho 100 lần gọi mất khoảng 0,103 giây, dưới giới hạn 2 giây.

Khi k gần n, V2 cũng mất O(n²). Nếu cần nhiều hạng trên cùng danh mục ít thay đổi, có thể xếp một bản sao một lần, lưu lại rồi tra từng chỉ số trong O(1). Cần làm mới bản sao khi giá hoặc danh sách món thay đổi.

## 7. Chạy tay với k = 3

Danh sách ban đầu là `[259, 99, 149, 389, 129, 99, 459, 75, 199]`.

| Cách | Lượt | Bản sao sau lượt | So sánh trong lượt | Lũy kế |
|---|---:|---|---:|---:|
| V1 | 1 | [99, 149, 259, 129, 99, 389, 75, 199, 459] | 8 | 8 |
| V1 | 2 | [99, 149, 129, 99, 259, 75, 199, 389, 459] | 7 | 15 |
| V1 | 3 | [99, 129, 99, 149, 75, 199, 259, 389, 459] | 6 | 21 |
| V1 | 4 | [99, 99, 129, 75, 149, 199, 259, 389, 459] | 5 | 26 |
| V1 | 5 | [99, 99, 75, 129, 149, 199, 259, 389, 459] | 4 | 30 |
| V1 | 6 | [99, 75, 99, 129, 149, 199, 259, 389, 459] | 3 | 33 |
| V1 | 7 | [75, 99, 99, 129, 149, 199, 259, 389, 459] | 2 | 35 |
| V1 | 8 | [75, 99, 99, 129, 149, 199, 259, 389, 459] | 1 | 36 |
| V2 | 1 | [75, 99, 149, 389, 129, 99, 459, 259, 199] | 8 | 8 |
| V2 | 2 | [75, 99, 149, 389, 129, 99, 459, 259, 199] | 7 | 15 |
| V2 | 3 | [75, 99, 99, 389, 129, 149, 459, 259, 199] | 6 | 21 |

Cả hai trả về 99 nghìn. V2 tiết kiệm 15 phép so sánh trên ví dụ này.

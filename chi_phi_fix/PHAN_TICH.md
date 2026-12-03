# Phân tích và sửa lỗi `chi_phi.py`

## 1. Phân tích lỗi

### a. Số tham chiếu dịch trong bốn thao tác

Với list `["A", "B", "C", "D", "E", "F"]` có `n = 6`:

- `pop(0)`: bỏ A; B, C, D, E, F dồn sang trái một vị trí. Có **5** tham chiếu dịch. Công thức đúng: `n - i - 1 = 6 - 0 - 1 = 5`.
- `pop(5)`: bỏ F ở cuối; không còn phần tử nào phía sau cần dồn. Có **0** tham chiếu dịch. Công thức đúng: `6 - 5 - 1 = 0`.
- `insert(0, x)`: chèn x trước A; A, B, C, D, E, F dịch sang phải. Có **6** tham chiếu dịch. Công thức đúng: `n - i = 6 - 0 = 6`.
- `insert(6, x)`: chèn x sau F; không phần tử nào phải dịch. Có **0** tham chiếu dịch. Công thức đúng: `6 - 6 = 0`.

Mã cũ dùng `n - i` cho `pop`, thừa 1; và dùng `n - i - 1` cho `insert`, thiếu 1. Hai công thức đã bị áp ngược phần hiệu chỉnh một đơn vị.

### b. Chỉ số âm của `pop`

Mã cũ đưa trực tiếp `i = -1` vào công thức `n - i`, nên tính `6 - (-1) = 7`. Đây không phải vị trí thực tế trong list.

Với `pop`, phải đổi chỉ số âm sang chỉ số không âm trước khi tính: `i += n`. Vì vậy `-1` trên list 6 phần tử thành `5`; chi phí đúng là `6 - 5 - 1 = 0`.

### c. Chỉ số của `insert`

Mã cũ chỉ kẹp trường hợp `i > n`, nhưng lại không kẹp chỉ số âm và còn dùng sai công thức. Với `insert(99, x)` trên list 6 phần tử, mã cũ kẹp `i` thành `6`, rồi tính `6 - 6 - 1 = -1`.

Theo hành vi của `list.insert`, chỉ số vượt quá cuối được kẹp thành `n`; sau đó số phần tử phải dịch là `n - i = 6 - 6 = 0`.

Chỉ số âm của `insert` cũng cần chuẩn hóa theo quy tắc list: `i` âm được hiểu là `n + i`, nhưng không nhỏ hơn 0. Ví dụ `-2` thành `4`, nên cần dịch `6 - 4 = 2` tham chiếu. Chỉ số âm rất nhỏ được kẹp về 0.

### d. Vì sao `queue_cost` bị gần gấp đôi

Mã cũ tính `k * shift_cost("pop", n, 0)`, tức giả định mỗi lần lấy người đầu đều phải dịch `n` tham chiếu. Nhưng sau mỗi lần `pop(0)`, hàng ngắn đi một người; chi phí giảm dần.

Lần thứ `t` (bắt đầu từ 0) dịch `n - t - 1` tham chiếu. Đặt `m = min(k, n)` là số người thực tế phục vụ được:

`queue_cost(n, k) = (n-1) + (n-2) + ... + (n-m)`

Công thức đóng:

`queue_cost(n, k) = m*n - m*(m+1)/2`

Khi `k = n`, ta có:

`(n-1) + (n-2) + ... + 1 + 0 = n*(n-1)/2`

Với `n = 200000`, kết quả là `200000 * 199999 / 2 = 19,999,900,000`.

### e. So sánh hai cách phục vụ 200.000 người

| Cách làm | Số tham chiếu dịch / chi phí | Big-O |
|---|---:|---:|
| Lấy đầu bằng `pop(0)` lặp 200.000 lần | `n(n-1)/2 = 19.999.900.000` | `O(n²)` |
| Đảo hàng một lần, sau đó lấy bằng `pop()` | Đảo tại chỗ một lần, khoảng `n/2` lần hoán đổi cặp (O(n)); mỗi `pop()` cuối dịch 0 | `O(n)` tổng |

Đảo hàng một lần có chi phí tuyến tính, sau đó `pop()` ở cuối list là O(1) mỗi lần. Vì vậy tổng thể là O(n), tốt hơn đáng kể so với O(n²) của việc liên tục `pop(0)`. Nếu thứ tự xử lý cần giữ nguyên, cần cân nhắc cấu trúc hàng đợi phù hợp thay vì đảo thứ tự một cách mù quáng.

## 2. Bốn bộ dữ liệu thử

| Trường hợp | Lời gọi | Kết quả mong đợi |
|---|---|---|
| List rỗng | `shift_cost("pop", 0, 0)` | `ValueError("chỉ số không hợp lệ")` |
| Chỉ số `-n` | `shift_cost("pop", 6, -6)` | `5` (tương đương `pop(0)`) |
| Insert với chỉ số rất âm | `shift_cost("insert", 6, -99)` | `6` (kẹp về vị trí 0) |
| `k` lớn hơn `n` | `queue_cost(5, 8)` | `10` (chỉ phục vụ 5 người) |

## 3. Kết quả chạy kịch bản

Chạy `python chi_phi.py` sẽ in:

```text
pop(0) trên 6 phần tử: 5
pop(-1) trên 6 phần tử: 0
insert(2, x) trên 6 phần tử: 4
insert(-2, x) trên 6 phần tử: 2
insert(99, x) trên 6 phần tử: 0
Phục vụ 3 người đầu hàng 5 người: 9
Phục vụ hết hàng 200.000 người: 19999900000
```

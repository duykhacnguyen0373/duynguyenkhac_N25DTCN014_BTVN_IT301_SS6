# Phân tích và sửa lỗi `FareTable`

## 1. Phân tích lỗi

### a. Lỗi trong `last()`

Với bảng có 4 mức giá, `size()` trả về `4`. Mã cũ gọi:

```python
return self.get(self.size())
```

Do đó `last()` gọi `get(4)`. Theo đặc tả, chỉ số hợp lệ chỉ từ `0` đến `size() - 1`, tức `0..3`; chỉ số `4` không hợp lệ.

Sửa thành:

```python
return self.get(self.size() - 1)
```

Với bảng 4 mức, chỉ số cuối là `3`. Nếu bảng rỗng, biểu thức cho ra `-1` và `_check` sẽ chủ động báo `IndexError` với đúng thông báo của ADT.

### b. Lỗi trong `_check`

Điều kiện cũ:

```python
if i < 0 or i > self.size():
```

Điều kiện này cho qua các chỉ số từ `0` đến `size()` (bao gồm cả `size()`), trong khi đặc tả chỉ cho phép từ `0` đến `size() - 1`. Chỉ số sai bị cho qua là `i == size()`.

Khi `get(size())` được gọi, `_check` cũ không chặn lại. Python tiếp tục thực hiện `self._data[i]`; truy cập list tại chỉ số bằng độ dài gây lỗi mặc định `IndexError: list index out of range`. Lỗi phát sinh từ list nên không mang thông báo tùy chỉnh của ADT.

Sửa điều kiện thành:

```python
if i < 0 or i >= self.size():
    raise IndexError("Chỉ số ngoài phạm vi bảng giá")
```

### c. Lỗi trong `set`

Với dữ liệu ban đầu `[12000, 10000, 9000, 8000]`, lời gọi `set(1, 11000)` của mã cũ dùng `list.insert(1, 11000)`, nên kết quả là:

- `_data`: `[12000, 11000, 10000, 9000, 8000]`
- `size()`: `5`

`insert` chèn phần tử mới thay vì ghi đè phần tử cũ. Các phần tử từ vị trí chèn đến cuối bị dịch sang phải. Ở đây có `4 - 1 = 3` tham chiếu được dịch. Chi phí dịch chuyển là `O(n - i)`, và trong trường hợp tổng quát thao tác chèn có độ phức tạp `O(n)`.

Phải dùng phép gán `self._data[i] = value` để thay phần tử tại chỗ, không đổi độ dài danh sách. Truy cập và gán theo chỉ số của list đều là `O(1)`.

### d. Big-O sau khi sửa

Gọi `n` là số mức giá:

| Phương thức | Cách thực hiện | Độ phức tạp |
|---|---|---:|
| `get(i)` | Kiểm tra chỉ số rồi truy cập list theo chỉ số | `O(1)` |
| `set(i, value)` | Kiểm tra chỉ số rồi gán tại vị trí | `O(1)` |
| `size()` | Lấy `len(self._data)` | `O(1)` |
| `last()` | Tính chỉ số cuối rồi gọi `get` | `O(1)` |

### e. Vì sao không đọc trực tiếp `_data`

Các màn hình không nên dùng `table._data[-1]` vì `_data` là chi tiết triển khai nội bộ. Đọc trực tiếp sẽ khiến mã bên ngoài phụ thuộc vào cấu trúc dữ liệu, phá vỡ tính đóng gói. Nếu nhóm thay list bằng cấu trúc khác hoặc thay đổi cách lưu trữ, các màn hình đó có thể hỏng. Ngoài ra, cách đọc trực tiếp bỏ qua hợp đồng ADT và quy tắc xử lý trường hợp bảng rỗng. Mã bên ngoài nên gọi `table.last()`.

## 2. Bốn bộ dữ liệu kiểm thử

| Trường hợp | Dữ liệu / thao tác | Kết quả mong đợi |
|---|---|---|
| Bảng 1 mức | `FareTable([5000]).last()` | Trả về `5000` |
| Chỉ số bằng `size()` | `FareTable([5000, 4000]).get(2)` | `IndexError("Chỉ số ngoài phạm vi bảng giá")` |
| Chỉ số âm | `FareTable([5000, 4000]).get(-1)` | `IndexError("Chỉ số ngoài phạm vi bảng giá")` |
| Sửa giá mức cuối | `t = FareTable([5000, 4000]); t.set(1, 3500)` | `_data == [5000, 3500]`, `size() == 2`, `last() == 3500` |

## 3. Kết quả chạy kịch bản

Chạy `python bang_gia.py` sẽ in:

```text
Giá km đầu: 12000
Số mức giá: 4
Giá mức cuối: 8000
Sau khi sửa giá km thứ hai: [12000, 11000, 9000, 8000] | số mức: 4
Đọc mức thứ năm: Chỉ số ngoài phạm vi bảng giá
```

Các kiểm thử tự động trong `test_bang_gia.py` bao phủ đủ bốn trường hợp ở trên.

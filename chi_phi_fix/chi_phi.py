"""Ước lượng chi phí thao tác trên hàng đơn GrabFood trước khi chạy."""


def shift_cost(op, n, i=None):
    # Số tham chiếu phải dịch khi chạy thao tác op trên list n phần tử.
    # op: "append", "pop_end" (pop()), "pop" (pop(i)), "insert(i, x)".
    # i âm tính từ cuối. pop ngoài -n..n-1 báo ValueError như đặc tả.
    # insert ngoài khoảng được kẹp như list.insert.
    if n < 0:
        raise ValueError("kích thước không hợp lệ")

    if op in ("append", "pop_end"):
        return 0

    if op == "pop":
        if not -n <= i < n:
            raise ValueError("chỉ số không hợp lệ")
        if i < 0:
            i += n
        return n - i - 1

    if op == "insert":
        # list.insert kẹp chỉ số âm rất nhỏ về 0 và chỉ số lớn về n.
        if i < 0:
            i = max(0, n + i)
        elif i > n:
            i = n
        return n - i

    raise ValueError("thao tác không hỗ trợ")


def queue_cost(n, k):
    # Phục vụ tối đa n người; mỗi lần pop(0), hàng ngắn đi một phần tử.
    if n < 0 or k < 0:
        raise ValueError("n và k phải không âm")
    m = min(k, n)
    return m * n - m * (m + 1) // 2


if __name__ == "__main__":
    print("pop(0) trên 6 phần tử:", shift_cost("pop", 6, 0))
    print("pop(-1) trên 6 phần tử:", shift_cost("pop", 6, -1))
    print("insert(2, x) trên 6 phần tử:", shift_cost("insert", 6, 2))
    print("insert(-2, x) trên 6 phần tử:", shift_cost("insert", 6, -2))
    print("insert(99, x) trên 6 phần tử:", shift_cost("insert", 6, 99))
    print("Phục vụ 3 người đầu hàng 5 người:", queue_cost(5, 3))
    print("Phục vụ hết hàng 200.000 người:", queue_cost(200000, 200000))

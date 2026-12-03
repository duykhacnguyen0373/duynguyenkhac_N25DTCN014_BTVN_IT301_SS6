"""Bảng giá cước GrabBike theo từng km."""


class FareTable:
    # get(i) là giá của km thứ i + 1 (chỉ số bắt đầu từ 0).
    # get, set ngoài phạm vi 0..size()-1 báo IndexError với thông báo quy định.
    # set chỉ thay giá tại chỗ, không làm thay đổi số mức giá.

    def __init__(self, fares):
        self._data = list(fares)

    def _check(self, i):
        if i < 0 or i >= self.size():
            raise IndexError("Chỉ số ngoài phạm vi bảng giá")

    def get(self, i):
        self._check(i)
        return self._data[i]

    def set(self, i, value):
        self._check(i)
        self._data[i] = value

    def size(self):
        return len(self._data)

    def last(self):
        return self.get(self.size() - 1)


if __name__ == "__main__":
    table = FareTable([12000, 10000, 9000, 8000])
    print("Giá km đầu:", table.get(0))
    print("Số mức giá:", table.size())
    print("Giá mức cuối:", table.last())
    table.set(1, 11000)
    print(
        "Sau khi sửa giá km thứ hai:",
        [table.get(i) for i in range(table.size())],
        "| số mức:",
        table.size(),
    )
    try:
        table.get(4)
    except IndexError as error:
        print("Đọc mức thứ năm:", error)

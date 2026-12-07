
class Route:
    def __init__(self, capacity=4):
        self._capacity = capacity
        self._data = [None] * capacity
        self._size = 0
        self.moves = 0

    def _resize(self, new_capacity):
        """Tăng dung lượng mảng động."""
        new_data = [None] * new_capacity

        for i in range(self._size):
            new_data[i] = self._data[i]

        self._data = new_data
        self._capacity = new_capacity

    def insert(self, index, value):
        """
        Chèn value vào vị trí index.

        Quy tắc chuẩn hóa index tương tự list.insert():
        - index âm: max(0, size + index)
        - index lớn hơn size: chuyển thành size
        """
        # Chuẩn hóa chỉ số âm
        if index < 0:
            index = max(0, self._size + index)

        # Chuẩn hóa chỉ số vượt quá kích thước
        if index > self._size:
            index = self._size

        # Nếu mảng đã đầy, tăng gấp đôi dung lượng
        if self._size == self._capacity:
            self._resize(2 * self._capacity)

        # Dịch các phần tử sang phải để tạo chỗ trống
        # Phải dịch từ phải sang trái để không ghi đè dữ liệu
        for j in range(self._size, index, -1):
            self._data[j] = self._data[j - 1]
            self.moves += 1

        # Chèn phần tử vào vị trí cần thiết
        self._data[index] = value

        # Cập nhật số lượng phần tử
        self._size += 1

    def __str__(self):
        """Trả về danh sách các điểm đón khách hiện tại."""
        return str(self._data[:self._size])

    def __len__(self):
        return self._size


def main():
    route = Route(capacity=4)

    # Thêm các điểm đón khách ban đầu
    route.insert(0, "Đón khách")
    route.insert(1, "Bến Thành")
    route.insert(2, "Sân bay")

    print("Lộ trình ban đầu:", route)
    print("Số lần dịch chuyển:", route.moves)

    # Chèn điểm mới vào giữa lộ trình
    route.insert(1, "Chợ Lớn")

    print("\nSau khi chèn Chợ Lớn:")
    print("Lộ trình:", route)
    print("Số lần dịch chuyển:", route.moves)

    # Chèn phần tử bằng chỉ số âm
    route.insert(-1, "Nhà thờ Đức Bà")

    print("\nSau khi chèn Nhà thờ Đức Bà tại index -1:")
    print("Lộ trình:", route)
    print("Số lần dịch chuyển:", route.moves)


if __name__ == "__main__":
    main()

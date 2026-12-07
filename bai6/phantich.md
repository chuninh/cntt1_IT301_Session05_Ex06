
1. Mô tả bài toán

Bài toán yêu cầu sửa phương thức insert(index, value) của lớp Route,
được sử dụng để quản lý danh sách các điểm đón khách của GrabCar.

Lớp Route sử dụng mảng động (Dynamic Array) để lưu trữ các điểm đón khách.

Các thuộc tính chính:

- _data: Mảng lưu trữ dữ liệu.
- _size: Số lượng phần tử hiện tại.
- _capacity: Dung lượng tối đa của mảng.
- moves: Số lần dịch chuyển phần tử trong quá trình chèn.

Phương thức insert(index, value) có nhiệm vụ chèn một phần tử vào
vị trí được chỉ định, đồng thời bảo toàn thứ tự các phần tử còn lại.

2. Phân tích lỗi trong code ban đầu

2.1. Lỗi dịch chuyển phần tử sai chiều

Trong code ban đầu, vòng lặp dịch chuyển phần tử được viết sai chiều.

Khi chèn một phần tử vào giữa mảng, các phần tử phía sau vị trí chèn
phải được dịch sang phải một vị trí.

Nếu dịch từ trái sang phải, dữ liệu có thể bị ghi đè trước khi được
sao chép sang vị trí mới.

Ví dụ:

Mảng ban đầu:

```text
["Đón khách", "Bến Thành", "Sân bay", None]
```

Kích thước hiện tại là 3, dung lượng là 4.

Khi chèn "Chợ Lớn" vào vị trí index = 1, nếu dịch từ trái sang phải:

- Gán _data[2] = _data[1], làm mất dữ liệu "Sân bay".
- Tiếp tục gán _data[3] = _data[2], khiến dữ liệu bị lặp.

Kết quả là mảng bị sai và mất phần tử ban đầu.

Cách sửa:

Dịch chuyển từ phải sang trái:

```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
```

Cách này đảm bảo dữ liệu cũ được bảo toàn trước khi ghi đè.

2.2. Lỗi không chuẩn hóa chỉ số index

Code ban đầu chưa xử lý đúng các trường hợp index âm
hoặc index lớn hơn kích thước mảng.

Theo hành vi của list.insert() trong Python:

- Nếu index âm, vị trí chèn được tính từ cuối danh sách.
- Nếu index âm quá lớn, vị trí chèn được đưa về đầu danh sách.
- Nếu index lớn hơn kích thước, phần tử được chèn vào cuối danh sách.
Cách sửa:

```python
if index < 0:
    index = max(0, self._size + index)

if index > self._size:
    index = self._size
```

Ví dụ với `_size = 3`:

| Index đầu vào | Index sau chuẩn hóa |
|---------------|---:|
| -1            | 2 |
| -2            | 1 |
| -3            | 0 |
| -99           | 0 |
| 0             | 0 |
| 2             | 2 |
| 3             | 3 |
| 99            | 3 |

2.3. Lỗi chưa xử lý khi mảng đầy

Mảng động có dung lượng giới hạn bởi _capacity.

Nếu _size == _capacity, mảng đã đầy và không còn vị trí trống
để dịch chuyển phần tử.

Nếu tiếp tục chèn mà không tăng dung lượng, chương trình có thể
gặp lỗi IndexError.

Cách sửa:

```python
if self._size == self._capacity:
    self._resize(2 * self._capacity)
```

Khi mảng đầy, dung lượng được tăng gấp đôi để đủ chỗ lưu trữ
phần tử mới.

3. Thuật toán insert sau khi sửa

Quy trình thực hiện:

1. Kiểm tra và chuẩn hóa index.
2. Kiểm tra dung lượng mảng.
3. Nếu mảng đầy, gọi _resize() để tăng dung lượng.
4. Dịch các phần tử từ phải sang trái, bắt đầu từ cuối mảng
   đến vị trí index.
5. Gán value vào vị trí index.
6. Tăng _size lên 1.

Code hoàn chỉnh:

```python
def insert(self, index, value):
    if index < 0:
        index = max(0, self._size + index)

    if index > self._size:
        index = self._size

    if self._size == self._capacity:
        self._resize(2 * self._capacity)

    for j in range(self._size, index, -1):
        self._data[j] = self._data[j - 1]
        self.moves += 1

    self._data[index] = value
    self._size += 1
```

4. Ví dụ minh họa

Giả sử ban đầu có:

```text
["Đón khách", "Bến Thành", "Sân bay"]
```

Thực hiện:

```python
route.insert(1, "Chợ Lớn")
```

Quá trình dịch chuyển:

| Bước    | Thao tác                 | Kết quả                                  |
|---------|--------------------------|------------------------------------------|
| Ban đầu | Mảng ban đầu             | Đón khách, Bến Thành, Sân bay            |
| 1       | Dịch Sân bay sang phải   | Đón khách, Bến Thành, Sân bay, Sân bay   |
| 2       | Dịch Bến Thành sang phải | Đón khách, Bến Thành, Bến Thành, Sân bay |
| 3       | Chèn Chợ Lớn tại index 1 | Đón khách, Chợ Lớn, Bến Thành, Sân bay   |

Kết quả cuối cùng:

```text
["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]
```

Có 2 lần dịch chuyển phần tử, do đó moves = 2
nếu trước khi chèn giá trị này bằng 0.

5. Phân tích độ phức tạp thuật toán

Gọi n là số lượng phần tử hiện tại trong mảng.

Trường hợp tốt nhất: O(1)

Khi chèn vào cuối danh sách, không cần dịch chuyển phần tử nào.

Ví dụ:

```python
route.insert(len(route), "Điểm cuối")
```

Nếu mảng còn dung lượng, thao tác chèn có độ phức tạp O(1).

Trường hợp xấu nhất: O(n)

Khi chèn vào đầu danh sách, toàn bộ n phần tử phải dịch chuyển
sang phải một vị trí.

Do đó, độ phức tạp thời gian là O(n).

Độ phức tạp không gian

Nếu không cần tăng dung lượng, thao tác chèn sử dụng O(1)
bộ nhớ phụ.

Khi phải tăng dung lượng, _resize() tạo mảng mới và sao chép
các phần tử, cần O(n) bộ nhớ bổ sung tại thời điểm đó.

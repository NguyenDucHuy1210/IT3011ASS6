# PHÂN TÍCH BÀI 06

## 1. Chạy tay lỗi chèn "Chợ Lớn"

Ban đầu:
- `_data = ["Đón khách", "Bến Thành", "Sân bay"]`
- `_size = 3`, `_capacity = 4` (sau các lần append, mảng đã tăng từ 1 lên 2 rồi 4).

Vòng lặp cũ chạy `j` từ `index` đến `_size - 1`, tức `j = 1`, rồi `j = 2`.

| Lượt | j | Phép gán | _data sau phép gán |
|---|---:|---|---|
| 1 | 1 | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", None]` |
| 2 | 2 | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"]` |

Vòng thứ hai ghi đè vị trí đang giữ "Sân bay" (vốn ở ô 2 đã bị ghi đè ngay ở vòng đầu). Do duyệt từ đầu về cuối, dữ liệu chưa kịp dịch bị ghi đè.

## 2. Vòng dịch đúng

Duyệt từ cuối về đầu:
`for j in range(self._size, index, -1):`
`self._data[j] = self._data[j - 1]`

Với `index = 1`:
- `j = 3`: chuyển "Sân bay" từ ô 2 sang ô 3.
- `j = 2`: chuyển "Bến Thành" từ ô 1 sang ô 2.
- Ghi "Chợ Lớn" vào ô 1.

Kết quả: `["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]`.
Số lần dịch: 2.

## 3. Vì sao lần chèn thứ hai lỗi?

Sau lần chèn đầu, `_size = 4`, `_capacity = 4`. Mảng đã đầy.
Lần chèn thứ hai cần ghi vào ô `_data[4]`, nhưng mảng hiện chỉ có chỉ số 0 đến 3. Mã cũ không gọi `_resize` trước khi dịch nên phát sinh `IndexError`.

## 4. Xử lý chỉ số âm

Mã cũ không chuẩn hóa chỉ số âm. Với `index = -1`, vòng lặp `range(-1, _size)` vẫn chạy với `j = -1, 0, 1, 2, 3` (khi `_size = 4`). Các lần gán đầu tiên truy cập chỉ số âm hợp lệ và ghi đè dữ liệu từ đầu; đến `j = 3`, chương trình cố ghi `_data[4]` nên phát sinh `IndexError`. Nó không thực hiện đúng thao tác chèn.

Theo đặc tả giống `list.insert`, chỉ số âm được cộng với độ dài rồi giới hạn tối thiểu ở 0:
- `-1` thành `_size - 1` (vị trí trước điểm cuối).
- `-99` thành 0 (chèn đầu).

Công thức dùng: `index = max(0, self._size + index)` khi `index < 0`.
Chỉ số lớn hơn `_size` được đưa về `_size` (chèn cuối).

## 5. Số tham chiếu phải dịch với lộ trình 6 điểm

| Chỉ số chèn | Số tham chiếu phải dịch | Giải thích |
|---:|---:|---|
| 0 | 6 | Dịch cả 6 điểm sang phải |
| 2 | 4 | Dịch các điểm ở chỉ số 2 đến 5 |
| 6 (`len`) | 0 | Chèn cuối, không cần dịch |

- Trường hợp xấu nhất: chèn đầu, phải dịch n phần tử, độ phức tạp O(n).
- Trường hợp tốt nhất: chèn cuối, không phải dịch phần tử, O(1) (không tính chi phí mở rộng mảng; nếu phải resize thì riêng lần đó tốn O(n)).

## 6. Bốn bộ dữ liệu thử

| Trường hợp | Lộ trình ban đầu | Lệnh | Kết quả mong đợi |
|---|---|---|---|
| Lộ trình rỗng | `[]` | `insert(0, "A")` | `["A"]` |
| Chèn khi đầy | `["A", "B", "C", "D"]` | `insert(2, "X")` | `["A", "B", "X", "C", "D"]` |
| Chỉ số âm | `["A", "B", "C"]` | `insert(-1, "X")` | `["A", "B", "X", "C"]` |
| Chỉ số vượt | `["A", "B"]` | `insert(99, "X")` | `["A", "B", "X"]` |

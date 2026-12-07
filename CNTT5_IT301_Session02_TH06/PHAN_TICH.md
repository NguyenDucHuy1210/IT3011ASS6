# PHAN_TICH.md

## 1. Input và Output

- `KitchenQueue(capacity)`: nhận sức chứa là số nguyên dương. Nếu capacity không phải số nguyên dương thì phát sinh `ValueError("Sức chứa phải là số nguyên dương")`.
- `enqueue(code)`: thêm mã đơn vào cuối hàng. Trả về `True` nếu thêm được, `False` nếu hàng đã đầy.
- `dequeue()`: lấy và xóa đơn ở đầu hàng. Trả về mã đơn; nếu hàng rỗng trả về `None`.
- `peek()`: xem mã đơn đầu hàng nhưng không xóa. Hàng rỗng trả về `None`.
- `size()`: trả về số đơn hiện có.
- `is_full()`: trả về `True` khi hàng đầy, ngược lại `False`.
- `to_list()`: trả về danh sách các đơn theo đúng thứ tự từ đầu đến cuối hàng; không làm thay đổi hàng.

## 2. Cách tổ chức Circular Queue

Mảng `_data` có đúng `capacity` ô và được tạo bằng `[None] * capacity`.

- `_front`: vị trí của phần tử đầu hàng.
- `_rear`: vị trí trống tiếp theo để thêm phần tử.
- `_size`: số phần tử hiện có.

Khi thêm một phần tử, ghi vào `_data[_rear]`, sau đó cập nhật:

`_rear = (_rear + 1) % capacity`

Khi lấy một phần tử, đọc `_data[_front]`, đặt ô đó về `None`, sau đó cập nhật:

`_front = (_front + 1) % capacity`

Phép chia lấy dư giúp chỉ số quay về 0 khi đi qua ô cuối cùng. `_size` giúp phân biệt hàng đầy và hàng rỗng, kể cả khi `_front == _rear`.

## 3. Minh họa wrap-around với capacity = 3

Ban đầu:

`[A, B, C]` với front ở A và rear quay về ô đầu.

Lấy A và B, hai ô đầu được giải phóng. Thêm D rồi E sẽ sử dụng lại các ô đầu mảng. Thứ tự logic lúc này là:

`[C, D, E]`

Dù dữ liệu nằm ở các vị trí vật lý khác nhau, `to_list()` vẫn duyệt từ front theo vòng tròn nên trả về đúng thứ tự.

## 4. Các trường hợp biên

1. Hàng đầy: `enqueue()` trả về `False`, không ghi đè dữ liệu cũ.
2. Hàng rỗng: `dequeue()` và `peek()` trả về `None`.
3. Chỉ số quay vòng: sau khi lấy phần tử ở cuối mảng, front quay về ô 0.
4. Capacity bằng 1: thêm/lấy lặp lại vẫn hoạt động đúng.
5. Sau khi lấy hết: mọi ô trong `_data` đều được đặt về `None`, tránh giữ tham chiếu không cần thiết.

## 5. So sánh với list dùng pop(0)

Với cách dùng `list.pop(0)`, mỗi lần lấy phần tử phải dịch các phần tử còn lại sang trái. Nếu hàng luôn được giữ ở 50 phần tử bằng cách lấy một đơn rồi thêm một đơn mới, mỗi lần lấy phải dịch 49 tham chiếu. Với 200.000 lần lấy, tổng số tham chiếu cần dịch là:

`200.000 * 49 = 9.800.000`

Circular Queue không dịch phần tử. Mỗi lần enqueue hoặc dequeue chỉ cập nhật một ô và một chỉ số.

## 6. Nếu cần tăng sức chứa

Có thể tạo mảng mới lớn hơn, sau đó sao chép các phần tử theo thứ tự logic:

`new_data[i] = old_data[(front + i) % old_capacity]`

Sau khi sao chép, đặt `front = 0` và `rear = size`. Việc tăng kích thước cần O(n) cho lần sao chép đó. Trong bài này mảng có sức chứa cố định nên không cần resize.

## 7. Độ phức tạp

| Phương thức | Thời gian | Giải thích |
|---|---:|---|
| `enqueue()` | O(1) | Ghi một ô, cập nhật rear và size |
| `dequeue()` | O(1) | Đọc/xóa một ô, cập nhật front và size |
| `peek()` | O(1) | Truy cập ô đầu hàng |
| `size()` | O(1) | Đọc biến size |
| `is_full()` | O(1) | So sánh size với capacity |
| `to_list()` | O(n) | Duyệt n phần tử theo thứ tự logic |

Bộ nhớ của hàng là O(capacity), vì mảng `_data` luôn có đúng capacity ô.

## 8. Bộ kiểm thử

File `test_hang_cho_vong.py` có 7 nhóm kiểm thử:
- Capacity không hợp lệ.
- Thêm đến khi đầy và thử thêm lần nữa.
- Lấy/xem khi hàng rỗng.
- Wrap-around.
- Capacity bằng 1.
- `to_list()` không làm thay đổi hàng.
- 200.000 lượt thêm/lấy.

Lưu ý: Vì không có file test gốc của lớp, file test đi kèm là bộ test mới viết theo yêu cầu, không phải 8 test gốc của giảng viên.

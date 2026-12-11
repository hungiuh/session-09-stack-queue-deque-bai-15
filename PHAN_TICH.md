# Phản biện mã do AI viết: hàng đợi bằng hai ngăn xếp

## 1. Các bộ dữ liệu thử

| Bộ | Chuỗi thao tác | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (TwoStackQueue / DequeQueue) |
|---|---|---|---|---|---|
| 1 | `enqueue(A), enqueue(B), dequeue(), dequeue()` | `A, B` | `A, B` | Đúng | `A, B / A, B` |
| 2 | `enqueue(A), dequeue(), enqueue(B), dequeue()` | `A, B` | `A, B` | Đúng | `A, B / A, B` |
| 3 | `enqueue(A), enqueue(B), dequeue(), enqueue(C), dequeue(), dequeue()` | `A, B, C` | `A, C, B` | Sai thứ tự | `A, B, C / A, B, C` |
| 4 | `enqueue(A), enqueue(B), peek()` | `A` | `A` | Sai khi chưa dequeue lần nào | `A / A` |
| 5 | `peek()` khi rỗng | `IndexError("hàng đợi rỗng")` | `IndexError("hàng đợi rỗng")` | Đúng | Đều đúng |
| 6 | `enqueue(A), enqueue(B), dequeue(), size()` | `1` | `1` | Sai | `1 / 1` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1. Sai thứ tự khi thêm xen kẽ | Bộ 3 | `while self._in` trong `dequeue` đổ `_in` mỗi lần | Khi `_out` còn phần tử cũ, phần tử mới được đổ lên trên `_out`, nên `pop()` lấy phiếu mới nhất thay vì FIFO |
| 2. `peek` trước lần lấy sai | Bộ 4 | `if not self._out: raise IndexError` trong `peek` | `_in` chưa được chuyển sang `_out`, nên mã coi hàng rỗng dù `_in` có phiếu |
| 3. `size` sai sau khi lấy | Bộ 6 | `return len(self._in)` | Phiếu còn lại trong `_out` không được tính |

### Chạy tay lỗi 1

Chuỗi ngắn nhất: `enqueue(A)`, `enqueue(B)`, `dequeue()`, `enqueue(C)`, `dequeue()`.

| Thao tác | `_in` | `_out` | Trả về |
|---|---|---|---|
| `enqueue(A)` | `[A]` | `[]` | |
| `enqueue(B)` | `[A, B]` | `[]` | |
| `dequeue()` | `[]` | `[A]` | `A` |
| `enqueue(C)` | `[B, C]` | `[A]` | |
| `dequeue()` | `[]` | `[A, C, B]` | Sau `pop`: `B` thay vì `C` |

Thực ra `_out` đúng phải không tham gia chuyển `_in` trong lần này: `_out=[A]` đã tách phần tử B/C mới cần chờ. Trong mã sửa, chỉ đổ `_in` sang `_out` khi `_out` rỗng.

### Chạy tay lỗi 2

| Thao tác | `_in` | `_out` | Trả về |
|---|---|---|---|
| `enqueue(A)` | `[A]` | `[]` | |
| `peek()` | `[A]` | `[]` | Mã AI: rỗng sai |

Sau sửa: `peek` đổ `_in` sang `_out`, rồi trả `_out[-1]`, kết quả `A`.

### Chạy tay lỗi 3

| Thao tác | `_in` | `_out` | Trả về |
|---|---|---|---|
| `enqueue(A)` | `[A]` | `[]` | |
| `enqueue(B)` | `[A, B]` | `[]` | |
| `dequeue()` | `[]` | `[A]` | `A` |
| `size()` | `[]` | `[A]` | Mã AI: `0`, đúng: `1` |

## 3. Chi phí khấu hao

Lời giải thích “mỗi phiếu chỉ được chép một lần” đúng khi `_out` chỉ được nạp lại khi rỗng. Mỗi phiếu đi `append` một lần vào `_in`, `append` một lần sang `_out`, `pop` một lần khỏi `_out`; vì vậy hai ngăn không liên tục đảo lại.

Sau khi sửa: chi phí khấu hao của `enqueue`, `dequeue`, `peek` là `O(1)`; mỗi phiếu bị đổ tối đa một lần. Trường hợp xấu nhất của một lần `dequeue` là `O(n)` nếu `_out` rỗng và `_in` đang chứa `n` phiếu. Sau lần đó, các lần `dequeue` tiếp theo là `O(1)`.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định | Lý do |
|---|---|---|
| Hai ngăn `_in`, `_out` | Giữ | Phù hợp yêu cầu và có thể cài FIFO đúng |
| Vòng đổ trong `dequeue` | Sửa | Chỉ đổ khi `_out` rỗng |
| `peek` đọc thẳng `_out` | Sửa | Chuyển `_in` sang `_out` khi cần |
| `size` chỉ đếm `_in` | Sửa | Cộng cả hai ngăn |
| Lời giải thích “thứ tự luôn đúng” | Sửa nội dung | Thứ tự chỉ đúng sau điều kiện không đổ `_in` vào `_out` đang có dữ liệu |

## 5. Giải pháp thứ hai

Giải pháp thứ hai dùng `collections.deque`, một cấu trúc deque đã học ở Lesson 03/04: `append` phiếu mới ở cuối và `popleft` ở đầu, đồng thời hỗ trợ xem phần tử đầu bằng `self._tickets[0]`.

| Tiêu chí | TwoStackQueue (đã sửa) | DequeQueue |
|---|---|---|
| Thời gian | `enqueue O(1)`, `peek O(1)` khấu hao; `dequeue O(n)` xấu nhất, `O(1)` khấu hao | `enqueue/dequeue/peek/size O(1)` trung bình và xấu nhất cho các thao tác này |
| Bộ nhớ phụ | `O(n)`, hai list | `O(n)`, một deque |
| Thời gian đo | Cần nhiều thao tác lần lượt để phân tán chi phí đổ ngăn | Trực tiếp qua cước `append/popleft` |
| Dễ đọc | Trung bình; phải theo dõi hai ngăn và điều kiện đổ | Cao; mô phỏng FIFO trực tiếp |
| Phù hợp kho | Có, nếu bắt buộc bằng hai ngăn xếp | Rất phù hợp: hiệu quả ổn định và thao tác FIFO trực tiếp |

Giải pháp chọn: `DequeQueue` cho hệ thống kho thực tế vì cả enqueue/dequeue đều hiệu quả đều đặn, code ngắn, dễ kiểm chứng. `TwoStackQueue` được sửa để đáp ứng yêu cầu hai ngăn xếp và minh họa chi phí khấu hao.

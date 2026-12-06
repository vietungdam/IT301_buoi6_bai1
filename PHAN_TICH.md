# Phân Tích Lỗi Phương Thức `insert` — Bài 6 (IT301)

## 1. Chạy tay lần chèn `"Chợ Lớn"` vào chỉ số `1` trên mã nguồn hiện tại

Trước khi gọi `route.insert(1, "Chợ Lớn")`, lộ trình đã có 3 điểm dừng:
- `_size = 3`, `_capacity = 4`
- `_data = ["Đón khách", "Bến Thành", "Sân bay", None]`
- `moves = 0`

Mã hiện tại chạy vòng lặp `for j in range(1, 3)` (tức `j` lần lượt là `1`, `2`):

| Bước lặp | Giá trị `j` | Thao tác thực hiện | Trạng thái mảng `_data` sau thao tác | `moves` |
| :--- | :---: | :--- | :--- | :---: |
| Ban đầu | — | Trước vòng lặp | `['Đón khách', 'Bến Thành', 'Sân bay', None]` | `0` |
| Vòng 1 | `j = 1` | `_data[2] = _data[1]` (`'Bến Thành'`) | `['Đón khách', 'Bến Thành', 'Bến Thành', None]` | `1` |
| Vòng 2 | `j = 2` | `_data[3] = _data[2]` (`'Bến Thành'`) | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Bến Thành']` | `2` |
| Kết thúc | — | `_data[1] = 'Chợ Lớn'`, `_size = 4` | `['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Bến Thành']` | `2` |

- **Vòng làm mất `"Sân bay"`:** Ngay ở **vòng lặp đầu tiên (`j = 1`)**, lệnh `_data[2] = _data[1]` đã ghi đè giá trị `'Bến Thành'` lên ô chỉ số `2` (nơi đang chứa `'Sân bay'`) trước khi `'Sân bay'` kịp được dịch sang phải.

---

## 2. Viết lại vòng dịch đúng chiều và chạy tay kiểm chứng

Để không ghi đè dữ liệu chưa dịch, vòng lặp phải duyệt **từ cuối về đầu**:

```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
```

Chạy tay lại với `_data = ['Đón khách', 'Bến Thành', 'Sân bay', None]`, `_size = 3`, `index = 1`:

| Bước lặp | Giá trị `j` | Thao tác thực hiện | Trạng thái mảng `_data` sau thao tác | `moves` |
| :--- | :---: | :--- | :--- | :---: |
| Ban đầu | — | Trước vòng lặp | `['Đón khách', 'Bến Thành', 'Sân bay', None]` | `0` |
| Vòng 1 | `j = 3` | `_data[3] = _data[2]` (`'Sân bay'`) | `['Đón khách', 'Bến Thành', 'Sân bay', 'Sân bay']` | `1` |
| Vòng 2 | `j = 2` | `_data[2] = _data[1]` (`'Bến Thành'`) | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Sân bay']` | `2` |
| Kết thúc | — | `_data[1] = 'Chợ Lớn'`, `_size = 4` | `['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Sân bay']` | `2` |

- **Số lần dịch (`moves`):** `2` lần (bằng đúng $n - i = 3 - 1 = 2$). Không điểm dừng nào bị mất.

---

## 3. Nguyên nhân lần chèn thứ hai gây `IndexError`

- Sau lần chèn thứ nhất (`"Chợ Lớn"`), mảng động có:
  - **`_size = 4`**
  - **`_capacity = 4`** (vùng lưu trữ đã đầy 100%).
- Khi gọi `route.insert(-1, "Quận 3")`, mã nguồn cũ **không kiểm tra `self._size == self._capacity` để gọi `self._resize(2 * self._capacity)`**.
- Do đó, khi vòng lặp truy cập tới `_data[j + 1]` (hoặc `_data[self._size]`, tức `_data[4]`), chỉ số hợp lệ của danh sách `_data` chỉ từ `0` đến `3`, dẫn đến ngoại lệ `IndexError: list assignment index out of range`.

---

## 4. Cách xử lý chỉ số âm (`index < 0`)

- **Mã hiện tại xử lý `index = -1` thế nào?**
  Mã cũ chỉ kiểm tra `if index > self._size: index = self._size`, hoàn toàn bỏ qua trường hợp `index < 0`. Vì `-1 <= 4`, biến `index` giữ nguyên giá trị `-1`. Khi chạy `range(-1, 4)`, vòng lặp dịch cả các phần tử không mong muốn và cuối cùng gán `_data[-1] = "Quận 3"` (ghi đè lên phần tử cuối cùng của mảng nội bộ thay vì chèn vào trước điểm cuối).
- **Theo đặc tả phải thành chỉ số nào?**
  - Với lộ trình đang có `_size = 4` điểm dừng:
    - `index = -1` $
ightarrow$ quy đổi thành `index + _size = -1 + 4 = 3` (chèn ngay trước phần tử cuối cùng ở chỉ số `3`).
    - `index = -99` $
ightarrow$ quy đổi thành `-99 + 4 = -95 < 0`, kẹp về `index = 0` (chèn vào đầu lộ trình, giống `list.insert`).

---

## 5. Bảng số tham chiếu phải dịch và độ phức tạp Big-O (Lộ trình $n = 6$ điểm)

Công thức số tham chiếu phải dịch khi chèn vào chỉ số hợp lệ $i \in [0, n]$ là: $	ext{moves} = n - i$.

| Vị trí chèn (`index`) | Số tham chiếu phải dịch ($n - i$) | Giải thích |
| :---: | :---: | :--- |
| `0` (Đầu lộ trình) | $6 - 0 = 6$ | Toàn bộ 6 phần tử hiện có đều phải lùi 1 ô sang phải. |
| `2` (Giữa lộ trình) | $6 - 2 = 4$ | Các phần tử tại chỉ số `2, 3, 4, 5` phải lùi 1 ô sang phải. |
| `len` (`6` — Cuối lộ trình) | $6 - 6 = 0$ | Chèn ngay sau phần tử cuối, không cần dịch phần tử nào. |

- **Độ phức tạp thời gian (Big-O) của `insert`:**
  - **Trường hợp tốt nhất (Best case):** $O(1)$ — xảy ra khi chèn vào cuối lộ trình (`index >= len`) và mảng nội bộ vẫn còn chỗ trống (`_size < _capacity`), không cần dịch phần tử và không cần `_resize`.
  - **Trường hợp xấu nhất (Worst case):** $O(n)$ — xảy ra khi chèn vào đầu lộ trình (`index = 0` hoặc `index <= -len`), buộc phải dịch toàn bộ $n$ phần tử sang phải (và tốn thêm $O(n)$ sao chép nếu mảng đầy phải `_resize`, tổng vẫn là $O(n)$).

---

## 6. Bốn bộ dữ liệu kiểm thử (Test Cases)

| STT | Kịch bản kiểm thử | Trạng thái ban đầu | Thao tác gọi hàm | Kết quả mong đợi (`stops()`, `len()`, `moves`) |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Lộ trình rỗng** | `Route()` (`_size = 0`, `_capacity = 1`) | `route.insert(0, "Đón khách")` | `stops() == ["Đón khách"]`, `len(route) == 1`, `moves == 0` |
| **2** | **Chèn khi đầy (`_size == _capacity`)** | `["A", "B", "C", "D"]` (`_size = 4`, `_capacity = 4`) | `route.insert(2, "X")` | `stops() == ["A", "B", "X", "C", "D"]`, `_capacity == 8`, `moves == 2`, `copies == 7` (tổng cộng 1 + 2 + 4 = 7 lần sao chép qua các lần mở rộng) |
| **3** | **Chỉ số âm (`-1` và nhỏ hơn `-len`)** | `["A", "B", "C"]` (`_size = 3`) | `route.insert(-1, "D")` rồi `route.insert(-99, "Start")` | Sau lần 1: `["A", "B", "D", "C"]`<br>Sau lần 2: `["Start", "A", "B", "D", "C"]` |
| **4** | **Chỉ số vượt (`index > len`)** | `["A", "B"]` (`_size = 2`) | `route.insert(99, "C")` | `stops() == ["A", "B", "C"]`, `len(route) == 3`, `moves == 0` |

# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| **1. Xem hàng chờ** | Lựa chọn menu `1` (`str`) | Các dòng `<stt>. <ma> \| <sdt>` và `Đang chờ: <n> cuộc gọi` | Hàng rỗng (`n = 0`): vẫn in `Đang chờ: 0 cuộc gọi` an toàn |
| **2. Có cuộc gọi đến** | Lựa chọn `2` (`str`), số điện thoại (`str` — 10 chữ số, bắt đầu bằng `0`) | `Đã xếp <ma> (<sdt>), vị trí <vi_tri>.` | • Bẫy 3 (đang chờ gọi lại): báo lỗi trùng số đang chờ; nếu đã nghe xong thì xếp mới với mã mới<br>• Bẫy 4 (số thiếu/thừa số, không bắt đầu bằng `0`, có chữ/rỗng): báo lỗi định dạng số |
| **3. Nhận cuộc gọi** | Lựa chọn `3` (`str`) | `Đang nghe <ma> (<sdt>).` | • Bẫy 1: khi lấy phần tử cuối, `head` và `tail` về `None`<br>• Bẫy 4 (hàng rỗng): báo lỗi hàng đợi rỗng (`IndexError("hàng đợi rỗng")`), không dừng chương trình |
| **4. Xem cuộc gọi tiếp theo** | Lựa chọn `4` (`str`) | `Tiếp theo: <ma> (<sdt>)` | • Bẫy 2: gọi nhiều lần vẫn ra cùng cuộc gọi, số đang chờ không đổi<br>• Bẫy 4 (hàng rỗng): báo lỗi hàng đợi rỗng (`IndexError("hàng đợi rỗng")`), không dừng chương trình |
| **5. Thoát** | Lựa chọn `5` (`str`) | Thoát vòng lặp menu | — |
| **Nhập menu sai** | Chuỗi khác `1`–`5` (`str`, ví dụ `0`, `9`, `abc`) | — | • Bẫy 4: báo lựa chọn không hợp lệ và in lại menu chính |

## 2. Luồng chương trình

1. **Khởi tạo:**
   - Gọi `make_queue()` để tạo `LinkedQueue` có sẵn 3 cuộc gọi mẫu (`CG001`, `CG002`, `CG003`), `head` trỏ `CG001`, `tail` trỏ `CG003`, `_size = 3`.
   - Khởi tạo bộ đếm số thứ tự mã cuộc gọi kế tiếp `next_call_number = 4` (để cấp `CG004`, `CG005`, ... không dùng lại mã cũ).
2. **Hiển thị menu và nhận lựa chọn:**
   - In menu `MOBIFONE - TỔNG ĐÀI 9090` (`1` đến `5`).
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
3. **Rẽ nhánh xử lý:**
   - **`choice == "1"` (Xem hàng chờ):** Duyệt từ `head` đến `None` để in từng cuộc gọi kèm STT từ `1`, sau đó in `Đang chờ: <waiting(queue)> cuộc gọi`.
   - **`choice == "2"` (Có cuộc gọi đến):** Đọc `phone = input("Số điện thoại: ").strip()`. Gọi hàm nghiệp vụ kiểm tra 10 chữ số, bắt đầu bằng `0`, chưa có trong danh sách số đang chờ; nếu hợp lệ thì `enqueue` vào cuối hàng, tăng bộ đếm mã và in `Đã xếp <ma> (<sdt>), vị trí <vi_tri>.`; nếu sai/trùng thì bắt lỗi và in thông báo lỗi.
   - **`choice == "3"` (Nhận cuộc gọi):** Gọi `dequeue()` lấy node ở `head`. Nếu thành công thì in `Đang nghe <ma> (<sdt>).`; nếu hàng rỗng thì bắt `IndexError("hàng đợi rỗng")` và in lỗi.
   - **`choice == "4"` (Xem cuộc gọi tiếp theo):** Gọi `peek()` đọc node ở `head` mà không xóa. Nếu thành công thì in `Tiếp theo: <ma> (<sdt>)`; nếu hàng rỗng thì bắt `IndexError("hàng đợi rỗng")` và in lỗi.
   - **`choice == "5"` (Thoát):** Kết thúc vòng lặp `while`.
   - **Trường hợp khác:** In thông báo menu không hợp lệ và quay lại bước 2.

## 3. Sơ đồ head, tail

Mô tả trạng thái hai con trỏ `head`, `tail` và kích thước `_size` khi **nhận cuộc gọi đến khi hết**, sau đó **thêm cuộc gọi mới**:

- **Khởi đầu (`make_queue()`):**
  - `head -> [CG001] -> [CG002] -> [CG003] -> None`
  - `tail -> [CG003]`
  - `_size = 3`
- **Nhận lần 1 (`dequeue` lấy `CG001`):**
  - `head -> [CG002] -> [CG003] -> None`
  - `tail -> [CG003]`
  - `_size = 2`
- **Nhận lần 2 (`dequeue` lấy `CG002`):**
  - `head -> [CG003] -> None`
  - `tail -> [CG003]`
  - `_size = 1`
- **Nhận lần 3 — lấy phần tử cuối (`dequeue` lấy `CG003`):**
  - `head = None`
  - `tail = None`
  - `_size = 0`
- **Có cuộc gọi mới đến (`enqueue` thêm `CG004`):**
  - `head -> [CG004] -> None`
  - `tail -> [CG004]`
  - `_size = 1`

## 4. Big-O và so với list

### Độ phức tạp thời gian của `LinkedQueue`
- `enqueue(...)`: **$O(1)$** — nối trực tiếp vào `tail` và cập nhật `tail` (hoặc cả `head` và `tail` khi rỗng).
- `dequeue()`: **$O(1)$** — tháo trực tiếp nút `head` và dời `head` sang nút kế tiếp (đưa cả `head` và `tail` về `None` khi `_size` về `0`).
- `peek()`: **$O(1)$** — đọc trực tiếp `head` mà không duyệt hay thay đổi hàng đợi.
- `is_empty()`: **$O(1)$** — kiểm tra `_size == 0`.
- `size()`: **$O(1)$** — trả về `_size`.

### Vì sao cần cả `head` và `tail`, và vì sao `list.pop(0)` kém hiệu quả khi hàng chờ dài?
- **Cần cả `head` và `tail`:** `head` giúp lấy/xem đầu hàng trong $O(1)$, còn `tail` giúp thêm vào cuối hàng trong $O(1)$ mà không cần duyệt từ đầu đến cuối danh sách liên kết đơn.
- **So với `list.pop(0)`:** `list` lưu phần tử liên tiếp trên mảng động; gọi `pop(0)` xóa phần tử đầu và bắt buộc dịch toàn bộ `n - 1` phần tử còn lại sang trái nên tốn **$O(n)$**. Khi giờ cao điểm hàng chờ dài, thao tác nhận cuộc gọi chậm dần theo độ dài hàng chờ.

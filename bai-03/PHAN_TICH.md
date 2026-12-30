# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng       | Input                            | Output / trường hợp lỗi                                                                                                                                                                 |
| --------------- | -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Xem lịch        | Tiêu chí `"1"`, `"2"` hoặc `"3"` | In danh sách đã sắp xếp; tiêu chí khác báo `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`.                                                                                                         |
| Đặt vé          | Mã suất, số vé                   | Trừ ghế và in số ghế còn lại; mã không tồn tại báo `Lỗi: Không có suất <mã>`; suất 0 ghế báo `Lỗi: Suất <mã> đã hết vé`; số vé không hợp lệ báo `Lỗi: Số vé phải từ 1 đến <ghế trống>`. |
| Xem suất còn vé | Không cần input                  | In các suất có ghế trống theo tiêu chí 1; suất hết vé bị loại.                                                                                                                          |
| Thoát           | Chọn `4`                         | Kết thúc vòng lặp.                                                                                                                                                                      |

Mã suất được so sánh không phân biệt hoa thường. Lỗi nhập liệu được bắt để chương trình tiếp tục chạy.

## 2. Luồng chương trình

1. Tạo dữ liệu bằng `make_shows()`.
2. Lặp và in menu chính.
3. Nếu chọn 1: in menu tiêu chí, kiểm tra tiêu chí, gọi `sort_shows()` rồi in kết quả.
4. Nếu chọn 2: nhận mã suất và số vé, gọi `book()`, in kết quả hoặc thông báo lỗi.
5. Nếu chọn 3: gọi `still_open()` rồi in danh sách.
6. Nếu chọn 4: kết thúc; lựa chọn khác báo lỗi và quay lại menu.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Python so sánh tuple lần lượt từ trái sang phải. Nếu phần tử ở vị trí hiện tại bằng nhau, Python xét phần tử tiếp theo.

- Tiêu chí 1: `(giờ, phòng)` — giờ tăng, sau đó phòng tăng.
- Tiêu chí 2: `(-ghế_trống, giờ, phòng)` — ghế giảm bằng cách đổi dấu, sau đó giờ tăng và phòng tăng.
- Tiêu chí 3: `(tên_phim.lower(), giờ)` — tên phim A-Z, sau đó giờ tăng.

Khóa tiêu chí 2 của từng suất:

| Mã  | Ghế trống | Khóa                 |
| --- | --------: | -------------------- |
| S01 |        42 | `(-42, "19:30", 3)`  |
| S02 |       120 | `(-120, "09:15", 1)` |
| S03 |        42 | `(-42, "09:15", 2)`  |
| S04 |         0 | `(0, "21:50", 1)`    |
| S05 |        80 | `(-80, "14:00", 2)`  |
| S06 |        42 | `(-42, "19:30", 1)`  |

Thứ tự sau khi `sorted`: **S02, S05, S03, S06, S01, S04**.

Trong nhóm 42 ghế, giờ `09:15` của S03 đứng trước giờ `19:30`; hai suất 19:30 được xếp theo phòng tăng: S06 (P1), rồi S01 (P3).

## 4. Vì sao `reverse=True` sai

Khóa `(ghế_trống, giờ, phòng)` kết hợp `reverse=True` sẽ giảm dần tất cả thành phần của tuple. Nhóm 42 ghế vì vậy bị xếp giờ `19:30` trước `09:15`, và phòng cũng giảm dần. Kết quả sai trong nhóm này là **S01 (19:30, P3), S06 (19:30, P1), S03 (09:15, P2)**. Yêu cầu đúng là **S03, S06, S01**.

Dùng khóa `(-ghế_trống, giờ, phòng)` giải quyết đúng yêu cầu mà không cần `reverse=True`.

## 5. Big-O, sorted và list.sort()

`sort_shows` gọi `sorted` đúng một lần. Với `n` suất, thời gian sắp xếp trung bình và trong trường hợp xấu là **O(n log n)**; tạo danh sách kết quả cần **O(n)** bộ nhớ phụ. Việc tạo khóa cho từng suất là O(n), không làm thay đổi độ phức tạp tổng thể.

`sorted(shows, key=...)` tạo và trả về một list mới, nên `shows` giữ nguyên. `shows.sort(key=...)` sắp xếp trực tiếp list ban đầu và trả về `None`; vì vậy không gán kết quả của `sort()` cho một biến để lấy danh sách đã sắp xếp.

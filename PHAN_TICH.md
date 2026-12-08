# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không cần nhập | In danh sách khách và `Đang chờ: <n> khách` | Hàng trống: `None`, số khách bằng 0 |
| 2. Lấy số | Không cần nhập | Cấp mã mới, ví dụ `Đã cấp số VP005. Phía trước có 3 khách.` | Không sử dụng lại số đã cấp trước đó |
| 3. Gọi khách tiếp theo | Không cần nhập | Xóa khách đầu hàng chờ và in `Mời khách số VP001 đến quầy.` | Hàng trống: `Không còn khách trong hàng chờ.` |
| 4. Tra vị trí | Số thứ tự (str) | In vị trí và số khách đứng phía trước | Sai định dạng: `Số thứ tự phải có dạng VP và 3 chữ số`; không tìm thấy: `Không có số VPxxx trong hàng chờ` |
| 5. Khách bỏ về | Số thứ tự (str) | Xóa khách có mã tương ứng khỏi hàng chờ | Sai định dạng hoặc không tìm thấy mã: thông báo lỗi tương ứng |
| 6. Thoát | Không cần nhập | In thông báo thoát và kết thúc chương trình | Không có |

**Quy tắc xử lý dữ liệu:**
- Mã số có định dạng `VP` và 3 chữ số, ví dụ `VP001`.
- Không phân biệt chữ hoa, chữ thường (`vp003` hợp lệ).
- Loại bỏ khoảng trắng ở đầu và cuối chuỗi.
- Dữ liệu sai phải thông báo lỗi nhưng chương trình không được dừng.
- Số thứ tự mới luôn tăng theo số lượt đã cấp, không cấp lại số cũ.

## 2. Luồng chương trình

**Các bước thực hiện:**

1. Khởi tạo hàng chờ bằng `make_line()`.
2. Hiển thị menu gồm 6 chức năng.
3. Nhập lựa chọn từ bàn phím.
4. Kiểm tra lựa chọn:
   - Chọn 1: Hiển thị danh sách và số lượng khách.
   - Chọn 2: Cấp số mới và thêm khách vào cuối hàng chờ.
   - Chọn 3: Xóa khách đầu hàng chờ và thông báo mời khách.
   - Chọn 4: Nhập mã, chuẩn hóa và tìm vị trí khách.
   - Chọn 5: Nhập mã, chuẩn hóa và xóa khách khỏi hàng chờ.
   - Chọn 6: Thoát chương trình.
   - Lựa chọn khác: Thông báo lựa chọn không hợp lệ.
5. Nếu xảy ra lỗi dữ liệu, hiển thị thông báo tương ứng và tiếp tục vòng lặp.
6. Nếu chưa chọn chức năng 6, quay lại bước 2.

**Sơ đồ luồng chương trình:**

```text
BẮT ĐẦU
   |
   v
Khởi tạo hàng chờ bằng make_line()
   |
   v
Hiển thị menu chức năng 1 - 6
   |
   v
Nhập lựa chọn
   |
   v
Kiểm tra lựa chọn
   |
   +---- 1: Xem danh sách và số lượng khách
   |
   +---- 2: Cấp số mới và thêm vào cuối hàng chờ
   |
   +---- 3: Gọi khách đầu tiên và xóa khỏi hàng chờ
   |
   +---- 4: Nhập mã, chuẩn hóa và tìm vị trí
   |
   +---- 5: Nhập mã, chuẩn hóa và xóa khách
   |
   +---- 6: Thoát chương trình
   |
   +---- Khác: Thông báo lựa chọn không hợp lệ
   |
   v
Xử lý lỗi nếu có
   |
   v
Nếu chưa chọn 6 thì quay lại menu
   |
   v
KẾT THÚC
```

## 3. Sơ đồ head, tail sau từng thao tác

**Ban đầu:** Hàng chờ có 4 khách VP001 đến VP004.

```text
head
 |
 v
VP001 -> VP002 -> VP003 -> VP004 -> None
                              ^
                              |
                             tail
```

**Thao tác 1: Gọi khách tiếp theo**

Xóa VP001 khỏi hàng chờ, `head` chuyển sang VP002.

```text
head
 |
 v
VP002 -> VP003 -> VP004 -> None
                   ^
                   |
                  tail
```

**Thao tác 2: Lấy số mới**

Cấp VP005 và thêm vào cuối hàng chờ, `tail` chuyển sang VP005.

```text
head
 |
 v
VP002 -> VP003 -> VP004 -> VP005 -> None
                                       ^
                                       |
                                      tail
```

**Thao tác 3: Khách VP003 bỏ về**

Xóa VP003, nối VP002 trực tiếp với VP004.

```text
head
 |
 v
VP002 -> VP004 -> VP005 -> None
                            ^
                            |
                           tail
```

**Thao tác 4: Khách cuối VP005 bỏ về**

Xóa VP005, cập nhật `tail` về VP004.

```text
head
 |
 v
VP002 -> VP004 -> None
          ^
          |
         tail
```

**Lưu ý:**
- `head` luôn trỏ đến node đầu tiên.
- `tail` luôn trỏ đến node cuối cùng.
- Khi xóa node cuối, phải cập nhật `tail` về node đứng trước.
- Khi xóa node cuối cùng, cả `head` và `tail` phải bằng `None`.
- Khi thêm node vào danh sách rỗng, `head` và `tail` cùng trỏ đến node mới.

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| `remove_first()` | Danh sách rỗng | `head = None`, `tail = None` | Phát sinh `IndexError("danh sách rỗng, không có phần tử để lấy")` |
| `remove_first()` | Danh sách có một node | `head` và `tail` cùng trỏ một node | Xóa node, cả `head` và `tail` bằng `None` |
| `remove_first()` | Danh sách có nhiều node | `head` trỏ node đầu, `tail` trỏ node cuối | Xóa node đầu, `head` chuyển sang node kế tiếp |
| `remove()` | Danh sách rỗng | `head = None`, `tail = None` | Trả về `False`, danh sách không đổi |
| `remove()` | Danh sách có một node, tìm thấy | `head` và `tail` cùng trỏ node cần xóa | Xóa node, cả `head` và `tail` bằng `None`, trả về `True` |
| `remove()` | Xóa node đầu (`head`) | Node cần xóa nằm ở đầu danh sách | `head` chuyển sang node kế tiếp, trả về `True` |
| `remove()` | Xóa node cuối (`tail`) | Node cần xóa nằm ở cuối danh sách | Node trước nối với `None`, `tail` chuyển về node trước, trả về `True` |
| `remove()` | Xóa node ở giữa | Node cần xóa có node trước và node sau | Node trước nối trực tiếp với node sau, trả về `True` |
| `remove()` | Không tìm thấy giá trị | Giá trị cần xóa không tồn tại | Trả về `False`, danh sách không đổi |
| `add_last()` | Thêm vào danh sách rỗng | `head = None`, `tail = None` | `head` và `tail` cùng trỏ node mới |
| `add_last()` | Thêm vào danh sách có phần tử | `tail` trỏ node cuối cũ | Node cuối cũ nối với node mới, cập nhật `tail` |
| `find()` | Không tìm thấy giá trị | Danh sách không chứa giá trị cần tìm | Trả về `None` |
| `normalize()` | Nhập chữ thường | `"vp003"` | Chuẩn hóa thành `"VP003"` |
| `normalize()` | Nhập sai định dạng | `"VP1"` hoặc `"ABC001"` | Phát sinh `ValueError` |
| `position()` | Không tìm thấy mã | Mã không tồn tại trong hàng chờ | Phát sinh `ValueError` |
| `take_ticket()` | Khách cũ đã rời hàng chờ | Bộ đếm vẫn giữ số lượt đã cấp | Cấp số tiếp theo, không sử dụng lại số cũ |

## 5. Big-O

Trong đó `n` là số lượng node hiện có trong hàng chờ.

| Phương thức | Big-O | Lý do |
|---|---|---|
| `add_last()` | O(1) | Có sẵn `tail`, thêm node mới trực tiếp vào cuối |
| `remove_first()` | O(1) | Chỉ cần cập nhật `head` sang node kế tiếp |
| `count()` | O(n) | Phải duyệt toàn bộ danh sách để đếm số node |
| `find()` | O(n) | Phải duyệt danh sách để tìm giá trị |
| `remove()` | O(n) | Có thể phải duyệt toàn bộ danh sách để tìm node cần xóa |
| `to_text()` | O(n) | Duyệt toàn bộ danh sách để tạo chuỗi |
| `take_ticket()` | O(1) | Tăng bộ đếm, tạo mã và gọi `add_last()` |
| `normalize()` | O(1) | Chuẩn hóa chuỗi có độ dài cố định |
| `call_next()` | O(1) | Gọi phương thức `remove_first()` |
| `position()` | O(n) | Phải duyệt danh sách để xác định vị trí |
| `leave()` | O(n) | Phải tìm và xóa node có mã tương ứng |

**Giải thích:**
- `O(1)`: Thời gian thực hiện không phụ thuộc vào số lượng node.
- `O(n)`: Thời gian thực hiện tăng tuyến tính theo số lượng node.

**Kết luận:**

Sử dụng danh sách liên kết đơn có hai con trỏ `head` và `tail` giúp thao tác thêm khách vào cuối (`add_last`) và gọi khách tiếp theo (`remove_first`) đạt độ phức tạp O(1). Các thao tác tìm kiếm và xóa khách bất kỳ có độ phức tạp O(n) do cần duyệt danh sách. Cấu trúc này phù hợp với mô hình hàng chờ FIFO (First In, First Out).
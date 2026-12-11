
# PHÂN TÍCH - ZALO DRAFT UNDO CLI

## 1. Input / Output các chức năng

| Chức năng | Input | Output |
|---|---|---|
| Xem tin nhắn | Không | Nội dung tin nhắn |
| Gõ một từ | Từ 1-20 ký tự, không có khoảng trắng | Thêm từ vào cuối |
| Xóa từ cuối | Không | Từ bị xóa và tin nhắn mới |
| Hoàn tác | Không | Khôi phục thao tác gần nhất |
| Làm lại | Không | Thực hiện lại thao tác vừa hoàn tác |
| Thoát | Chọn 6 | Kết thúc chương trình |

## 2. Các trường hợp đặc biệt

- Gõ từ hợp lệ: thêm từ vào cuối tin nhắn.
- Gõ từ rỗng, có khoảng trắng hoặc dài hơn 20 ký tự: báo lỗi.
- Xóa khi tin nhắn rỗng: báo "Tin nhắn đang trống".
- Hoàn tác khi không còn thao tác: báo "Không có thao tác để hoàn tác".
- Làm lại khi không còn thao tác: báo "Không có thao tác để làm lại".
- Hoàn tác rồi gõ từ mới: xóa lịch sử Redo.
- Tin nhắn rỗng: hiển thị "(trống)".
- Nhập sai menu: thông báo và yêu cầu chọn lại.

## 3. Thiết kế hai ngăn xếp

Sử dụng hai ngăn xếp:

- undo_stack: lưu các thao tác để hoàn tác.
- redo_stack: lưu các thao tác đã hoàn tác.

Quy tắc:
- Gõ hoặc xóa: lưu thao tác vào undo_stack, xóa redo_stack.
- Undo: lấy thao tác từ undo_stack, chuyển sang redo_stack.
- Redo: lấy thao tác từ redo_stack, chuyển sang undo_stack.

## 4. Mô phỏng hai ngăn xếp

Ban đầu:

Tin nhắn: Chào anh Hùng
undo_stack: [gõ Chào, gõ anh, gõ Hùng]
redo_stack: []

Bước 1: Xóa Hùng

Tin nhắn: Chào anh
undo_stack: [gõ Chào, gõ anh, gõ Hùng, xóa Hùng]
redo_stack: []

Bước 2: Gõ Lan

Tin nhắn: Chào anh Lan
undo_stack: [gõ Chào, gõ anh, gõ Hùng, xóa Hùng, gõ Lan]
redo_stack: []

Bước 3: Hoàn tác gõ Lan

Tin nhắn: Chào anh
undo_stack: [gõ Chào, gõ anh, gõ Hùng, xóa Hùng]
redo_stack: [gõ Lan]

Bước 4: Hoàn tác xóa Hùng

Tin nhắn: Chào anh Hùng
undo_stack: [gõ Chào, gõ anh, gõ Hùng]
redo_stack: [gõ Lan, xóa Hùng]

## 5. Các trường hợp kiểm thử

### Test 1: Hoàn tác thao tác xóa

- Gõ Chào, anh, Hùng.
- Xóa Hùng.
- Hoàn tác.
- Kết quả: Chào anh Hùng.

### Test 2: Thao tác mới sau hoàn tác

- Hoàn tác thao tác gần nhất.
- Gõ từ mới.
- Làm lại.
- Kết quả: báo không có thao tác để làm lại.

### Test 3: Hoàn tác hết

- Hoàn tác tất cả thao tác.
- Tin nhắn hiển thị (trống).
- Hoàn tác tiếp.
- Kết quả: báo không có thao tác để hoàn tác.

### Test 4: Peek liên tiếp

- Push A, B, C.
- Peek lần 1 trả về C.
- Peek lần 2 vẫn trả về C.
- Size vẫn bằng 3.

### Test 5: Nhập sai

- Gõ từ rỗng.
- Gõ từ có khoảng trắng.
- Gõ từ dài hơn 20 ký tự.
- Xóa khi tin nhắn rỗng.
- Nhập sai lựa chọn menu.

Kết quả: chương trình báo lỗi và tiếp tục chạy.

## 6. Độ phức tạp Big-O

Đặt đỉnh ngăn xếp ở cuối list:

- push(): O(1) trung bình.
- pop(): O(1).

Nếu đặt đỉnh ở đầu list:

- push(): O(n).
- pop(): O(n).

Vì phải dịch chuyển các phần tử còn lại khi thêm hoặc xóa ở đầu list.

Do đó nên đặt đỉnh ở cuối list để thao tác nhanh hơn.

## 7. Luồng chương trình

1. Khởi tạo Draft.
2. Gõ ba từ Chào, anh, Hùng.
3. Hiển thị menu.
4. Nhận lựa chọn của người dùng.
5. Thực hiện chức năng tương ứng.
6. Nếu có lỗi, thông báo và quay lại menu.
7. Nếu chọn 6, kết thúc chương trình.

## 8. Kết luận

Sử dụng hai ngăn xếp để quản lý Undo và Redo.

Đảm bảo:
- Hoàn tác đúng thao tác gần nhất.
- Làm lại đúng thao tác vừa hoàn tác.
- Thao tác mới xóa lịch sử Redo.
- Kiểm tra dữ liệu nhập và ngăn xếp rỗng.
- Các thao tác Stack tuân theo nguyên tắc LIFO.

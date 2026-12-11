
# PHÂN TÍCH - ZALO DRAFT UNDO CLI

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem tin nhắn | Không | Nội dung tin nhắn |
| Gõ một từ | Từ 1-20 ký tự, không có khoảng trắng | Thêm từ vào cuối |
| Xóa từ cuối | Không | Từ bị xóa và tin nhắn mới |
| Hoàn tác | Không | Khôi phục thao tác gần nhất |
| Làm lại | Không | Thực hiện lại thao tác vừa hoàn tác |
| Thoát | Chọn 6 | Kết thúc chương trình |

## 2. Các trường hợp đặc biệt

- Gõ từ rỗng, có khoảng trắng hoặc dài hơn 20 ký tự: báo lỗi.
- Xóa khi tin nhắn rỗng: báo "Tin nhắn đang trống".
- Hoàn tác khi không còn thao tác: báo "Không có thao tác để hoàn tác".
- Làm lại khi không còn thao tác: báo "Không có thao tác để làm lại".
- Hoàn tác rồi gõ từ mới: xóa lịch sử Redo.
- Tin nhắn rỗng hiển thị "(trống)".
- Nhập sai menu: thông báo và yêu cầu nhập lại.

## 3. Thiết kế hai ngăn xếp

Sử dụng hai Stack:

- undo_stack: lưu thao tác để hoàn tác.
- redo_stack: lưu thao tác đã hoàn tác.

Quy tắc:
- Gõ hoặc xóa: lưu vào undo_stack, xóa redo_stack.
- Undo: lấy thao tác từ undo_stack, chuyển sang redo_stack.
- Redo: lấy thao tác từ redo_stack, chuyển sang undo_stack.

## 4. Mô phỏng hai ngăn xếp theo màn hình mẫu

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

- Hoàn tác thao tác xóa: từ bị xóa được thêm lại cuối tin nhắn.
- Thao tác mới sau Undo: lịch sử Redo bị xóa.
- Hoàn tác hết: tin nhắn hiển thị "(trống)".
- Hoàn tác tiếp khi rỗng: báo lỗi đúng.
- Peek hai lần: trả về cùng phần tử, size không đổi.
- Nhập sai: báo lỗi nhưng chương trình vẫn tiếp tục.

## 6. Độ phức tạp Big-O

Đặt đỉnh Stack ở cuối list:

- push(): O(1) trung bình.
- pop(): O(1).

Nếu đặt đỉnh ở đầu list:

- push(): O(n).
- pop(): O(n).

Vì phải dịch chuyển các phần tử còn lại khi thêm hoặc xóa ở đầu list.

Do đó đặt đỉnh ở cuối list sẽ hiệu quả hơn.

## 7. Luồng chương trình

1. Khởi tạo Draft.
2. Gõ Chào, anh, Hùng.
3. Hiển thị menu.
4. Nhận lựa chọn người dùng.
5. Thực hiện chức năng tương ứng.
6. Nếu nhập sai hoặc thao tác không hợp lệ, thông báo lỗi và quay lại menu.
7. Chọn 6 để thoát.

## 8. Kết luận

Sử dụng hai ngăn xếp để quản lý Undo và Redo.

Chương trình đảm bảo:
- Hoàn tác đúng thao tác gần nhất.
- Làm lại đúng thao tác vừa hoàn tác.
- Thao tác mới xóa lịch sử Redo.
- Kiểm tra dữ liệu nhập và ngăn xếp rỗng.
- Các thao tác Stack tuân theo nguyên tắc LIFO.

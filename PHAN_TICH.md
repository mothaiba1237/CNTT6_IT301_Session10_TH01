## 1. Input / Output của các chức năng

| Chức năng | Input | Output |
|---|---|---|
| Xem tin nhắn | Không | Nội dung tin nhắn |
| Gõ một từ | Từ 1-20 ký tự, không có khoảng trắng | Tin nhắn mới |
| Xóa từ cuối | Không | Từ bị xóa, tin nhắn mới |
| Hoàn tác | Không | Khôi phục thao tác trước |
| Làm lại | Không | Thực hiện lại thao tác vừa hoàn tác |
| Thoát | Chọn 6 | Kết thúc chương trình |

## 2. Các trường hợp đặc biệt

- Gõ từ hợp lệ: thêm từ vào cuối tin nhắn.
- Gõ từ trống, có khoảng trắng hoặc dài hơn 20 ký tự: báo lỗi.
- Xóa khi tin nhắn trống: báo lỗi.
- Hoàn tác khi không có thao tác: báo "Lỗi: Không có thao tác để hoàn tác".
- Làm lại khi không có thao tác: báo "Lỗi: Không có thao tác để làm lại".
- Hoàn tác rồi gõ từ mới: xóa lịch sử làm lại.
- Tin nhắn rỗng: hiển thị "(trống)".
- Nhập sai menu: thông báo lỗi và yêu cầu chọn lại.

## 3. Thiết kế hai ngăn xếp

Sử dụng hai Stack:

- undo_stack: lưu các thao tác để hoàn tác.
- redo_stack: lưu các thao tác đã hoàn tác.

Quy tắc:
- Gõ hoặc xóa: lưu thao tác vào undo_stack, xóa redo_stack.
- Undo: lấy thao tác từ undo_stack, chuyển sang redo_stack.
- Redo: lấy thao tác từ redo_stack, chuyển sang undo_stack.

## 4. Mô phỏng hai ngăn xếp

Ban đầu:

Tin nhắn: Chào anh Hùng
undo_stack: []
redo_stack: []

Bước 1: Xóa Hùng

Tin nhắn: Chào anh
undo_stack: [Xóa Hùng]
redo_stack: []

Bước 2: Gõ Lan

Tin nhắn: Chào anh Lan
undo_stack: [Xóa Hùng, Gõ Lan]
redo_stack: []

Bước 3: Hoàn tác

Tin nhắn: Chào anh
undo_stack: [Xóa Hùng]
redo_stack: [Gõ Lan]

Bước 4: Làm lại

Tin nhắn: Chào anh Lan
undo_stack: [Xóa Hùng, Gõ Lan]
redo_stack: []

Bước 5: Hoàn tác rồi gõ Minh

Tin nhắn: Chào anh Minh
undo_stack: [Xóa Hùng, Gõ Minh]
redo_stack: []

Lịch sử làm lại đã bị xóa.

## 5. Độ phức tạp Big-O

Nên đặt đỉnh Stack ở cuối list.

- push(): O(1) trung bình.
- pop(): O(1).
- peek(): O(1).

Nếu đặt đỉnh ở đầu list:

- push(): O(n).
- pop(): O(n).

Vì phải dịch chuyển các phần tử còn lại khi thêm hoặc xóa ở đầu list.

## 6. Kết luận

Sử dụng hai ngăn xếp để quản lý lịch sử Undo và Redo.

Chương trình hỗ trợ gõ từ, xóa từ, hoàn tác và làm lại.

Các thao tác mới sẽ xóa lịch sử Redo.
Có kiểm tra dữ liệu nhập và trường hợp ngăn xếp rỗng.

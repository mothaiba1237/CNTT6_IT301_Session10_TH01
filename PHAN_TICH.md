## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem tin nhắn | Không | Nội dung tin nhắn |
| Gõ một từ | Từ 1-20 ký tự | Thêm từ vào cuối |
| Xóa từ cuối | Không | Từ bị xóa |
| Hoàn tác | Không | Khôi phục thao tác trước |
| Làm lại | Không | Thực hiện lại thao tác |
| Thoát | Chọn 6 | Kết thúc chương trình |

## 2. Các trường hợp đặc biệt

- Gõ từ rỗng, có khoảng trắng hoặc dài hơn 20 ký tự: báo lỗi.
- Xóa khi tin nhắn rỗng: báo lỗi.
- Hoàn tác khi không có thao tác: báo lỗi.
- Làm lại khi không có thao tác: báo lỗi.
- Hoàn tác rồi gõ từ mới: xóa lịch sử làm lại.
- Tin nhắn rỗng hiển thị "(trống)".
- Nhập sai menu: yêu cầu nhập lại.

## 3. Thiết kế hai ngăn xếp

Sử dụng:
- undo_stack: lưu thao tác để hoàn tác.
- redo_stack: lưu thao tác đã hoàn tác.

Quy tắc:
- Gõ hoặc xóa: lưu vào undo_stack, xóa redo_stack.
- Undo: chuyển thao tác từ undo_stack sang redo_stack.
- Redo: chuyển thao tác từ redo_stack sang undo_stack.

## 4. Mô phỏng hai ngăn xếp

Ban đầu:

Tin nhắn: Chào anh Hùng
undo_stack: []
redo_stack: []

Bước 1: Xóa Hùng

Tin nhắn: Chào anh
undo_stack: [xóa Hùng]
redo_stack: []

Bước 2: Gõ Lan

Tin nhắn: Chào anh Lan
undo_stack: [xóa Hùng, gõ Lan]
redo_stack: []

Bước 3: Hoàn tác

Tin nhắn: Chào anh
undo_stack: [xóa Hùng]
redo_stack: [gõ Lan]

Bước 4: Hoàn tác tiếp

Tin nhắn: Chào anh Hùng
undo_stack: []
redo_stack: [gõ Lan, xóa Hùng]

Bước 5: Làm lại

Tin nhắn: Chào anh
undo_stack: [xóa Hùng]
redo_stack: [gõ Lan]

Bước 6: Thao tác mới

Gõ từ ơi:

Tin nhắn: Chào anh ơi
undo_stack: [xóa Hùng, gõ ơi]
redo_stack: []

Lịch sử làm lại đã bị xóa.

## 5. Độ phức tạp Big-O

Đỉnh Stack đặt ở cuối list:

- push(): O(1) trung bình.
- pop(): O(1).
- peek(): O(1).

Nếu đặt đỉnh ở đầu list:

- push(): O(n).
- pop(): O(n).

Vì phải dịch chuyển các phần tử còn lại.

## 6. Kết luận

Sử dụng hai ngăn xếp để thực hiện Undo và Redo.

Đảm bảo hoàn tác, làm lại đúng thứ tự LIFO.
Thao tác mới sẽ xóa lịch sử làm lại.
Có kiểm tra dữ liệu nhập và trường hợp ngăn xếp rỗng.

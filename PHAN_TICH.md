
# PHÂN TÍCH – ZALO DRAFT UNDO CLI

## 1. Chức năng và Input/Output

| Chức năng | Input | Output / xử lý |
|---|---|---|
| Xem tin nhắn | Không | Hiển thị nội dung hiện tại; rỗng thì hiện `(trống)`. |
| Gõ một từ | Chuỗi từ 1–20 ký tự | Thêm từ vào cuối và lưu lịch sử. |
| Xóa từ cuối | Không | Xóa và trả về từ cuối; nếu rỗng thì báo lỗi. |
| Hoàn tác | Không | Đảo ngược thao tác gần nhất. |
| Làm lại | Không | Thực hiện lại thao tác vừa hoàn tác. |
| Thoát | Chọn 6 | Kết thúc chương trình. |

Các trường hợp cần xử lý:
- Từ rỗng, chỉ có khoảng trắng, chứa khoảng trắng ở giữa hoặc dài hơn 20 ký tự: báo lỗi.
- Xóa khi tin nhắn trống: báo lỗi.
- Undo khi Stack rỗng: báo không có thao tác để hoàn tác.
- Redo khi Stack rỗng: báo không có thao tác để làm lại.
- Có thao tác mới sau Undo: xóa lịch sử Redo.
- Tin nhắn không còn từ nào: hiển thị `(trống)`.

## 2. Cách tổ chức và luồng xử lý

Lớp Draft lưu danh sách từ hiện tại cùng hai Stack là undo_stack và redo_stack.

Mỗi thao tác gõ hoặc xóa được lưu dưới dạng cặp (loại thao tác, từ) vào Undo.

Khi Undo, chương trình lấy thao tác gần nhất, đảo ngược thao tác đó rồi chuyển sang Redo.

Khi Redo, chương trình thực hiện lại thao tác và chuyển nó về Undo.

Nếu người dùng gõ hoặc xóa từ mới, lịch sử Redo sẽ bị xóa vì thao tác mới đã tạo ra một nhánh lịch sử khác.

## 3. Minh họa hai Stack

Quy ước: phần tử bên phải là đỉnh Stack.

| Bước | Tin nhắn | Undo (đáy → đỉnh) | Redo (đáy → đỉnh) |
|---|---|---|---|
| Khởi tạo | Chào anh Hùng | Gõ(Chào), Gõ(anh), Gõ(Hùng) | Rỗng |
| Xóa Hùng | Chào anh | Gõ(Chào), Gõ(anh), Gõ(Hùng), Xóa(Hùng) | Rỗng |
| Gõ Lan | Chào anh Lan | Gõ(Chào), Gõ(anh), Gõ(Hùng), Xóa(Hùng), Gõ(Lan) | Rỗng |
| Undo gõ Lan | Chào anh | Gõ(Chào), Gõ(anh), Gõ(Hùng), Xóa(Hùng) | Gõ(Lan) |

Khi Undo thao tác xóa Hùng, chương trình thêm Hùng trở lại tin nhắn và chuyển thao tác sang Redo.

## 4. Vì sao đặt đỉnh Stack ở cuối list?

| Thao tác | Đỉnh ở cuối list | Đỉnh ở đầu list |
|---|---|---|
| push | O(1) trung bình | O(n) |
| pop | O(1) | O(n) |

Đặt đỉnh ở cuối giúp sử dụng append() và pop() trực tiếp, không cần dịch chuyển các phần tử còn lại. Vì vậy cách này tiết kiệm thời gian hơn.

## 5. Kết luận

Hai Stack giúp quản lý lịch sử theo nguyên tắc LIFO (vào sau, ra trước). Nhờ đó chương trình có thể hoàn tác và làm lại chính xác cả thao tác gõ lẫn xóa từ.

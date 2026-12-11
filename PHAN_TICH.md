# PHÂN TÍCH – ZALO DRAFT UNDO CLI

## 1. Phân tích chức năng

Chương trình mô phỏng việc soạn tin nhắn, cho phép thêm từ, xóa từ cuối, hoàn tác và làm lại.

| Chức năng | Input | Output |
|---|---|---|
| Xem tin nhắn | Không | Hiển thị tin nhắn |
| Gõ một từ | Từ cần thêm | Tin nhắn sau khi thêm |
| Xóa từ cuối | Không | Tin nhắn sau khi xóa |
| Hoàn tác | Không | Khôi phục thao tác trước |
| Làm lại | Không | Thực hiện lại thao tác |
| Thoát | Chọn 6 | Kết thúc chương trình |

Các trường hợp cần chú ý:

- Không cho nhập từ rỗng, có khoảng trắng hoặc dài hơn 20 ký tự.
- Không cho xóa khi tin nhắn trống.
- Không Undo khi lịch sử hoàn tác rỗng.
- Không Redo khi lịch sử làm lại rỗng.
- Khi có thao tác mới sau Undo, phải xóa lịch sử Redo.
- Khi tin nhắn không còn từ nào thì hiển thị `(trống)`.

## 2. Luồng xử lý

1. Khởi tạo tin nhắn `Chào anh Hùng`.
2. Tạo hai Stack là Undo và Redo.
3. Người dùng chọn chức năng trên menu.
4. Khi gõ hoặc xóa từ, lưu thao tác vào Undo và xóa Redo.
5. Khi Undo, lấy thao tác gần nhất và đảo ngược nó.
6. Khi Redo, thực hiện lại thao tác vừa Undo.
7. Chọn 6 để kết thúc.

## 3. Minh họa hai ngăn xếp

Quy ước: phần tử bên phải là đỉnh Stack.

| Thao tác | Tin nhắn | Undo | Redo |
|---|---|---|---|
| Ban đầu | Chào anh Hùng | Rỗng | Rỗng |
| Xóa Hùng | Chào anh | [Xóa Hùng] | Rỗng |
| Gõ Lan | Chào anh Lan | [Xóa Hùng, Gõ Lan] | Rỗng |
| Undo | Chào anh | [Xóa Hùng] | [Gõ Lan] |

Khi làm lại, thao tác Gõ Lan được lấy từ Redo và chuyển về Undo.

## 4. Phân tích độ phức tạp

Chương trình sử dụng list của Python để cài đặt Stack, với đỉnh nằm ở cuối danh sách.

| Thao tác | Đỉnh ở cuối | Đỉnh ở đầu |
|---|---|---|
| Push | O(1) trung bình | O(n) |
| Pop | O(1) | O(n) |

Đặt đỉnh ở cuối giúp thêm và lấy phần tử nhanh hơn vì không cần dịch chuyển các phần tử còn lại.

## 5. Kết luận

Hai Stack giúp quản lý lịch sử thao tác theo nguyên tắc LIFO (vào sau, ra trước). Nhờ đó, chương trình có thể Undo và Redo chính xác, đồng thời xử lý được trường hợp người dùng thay đổi nội dung sau khi hoàn tác.
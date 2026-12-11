
class ArrayStack:
    """Ngăn xếp sử dụng list, đỉnh nằm ở cuối danh sách."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """Thêm phần tử vào đỉnh Stack."""
        self.items.append(item)

    def pop(self):
        """Lấy phần tử ở đỉnh Stack."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.items.pop()

    def peek(self):
        """Xem phần tử ở đỉnh nhưng không lấy ra."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


class Draft:
    """Quản lý nội dung tin nhắn và lịch sử Undo/Redo."""

    def __init__(self, initial_text="Chào anh Hùng"):
        self.words = initial_text.split()
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def get_message(self):
        """Lấy nội dung tin nhắn hiện tại."""
        if not self.words:
            return "(trống)"
        return " ".join(self.words)

    def type_word(self, word):
        """Thêm một từ vào cuối tin nhắn."""
        if not isinstance(word, str) or not word:
            return "Lỗi: Từ không được để trống"

        if len(word) > 20:
            return "Lỗi: Từ không được dài hơn 20 ký tự"

        if any(char.isspace() for char in word):
            return "Lỗi: Từ không được chứa khoảng trắng"

        self.words.append(word)

        # Lưu thao tác để có thể Undo.
        self.undo_stack.push(("type", word))

        # Thao tác mới làm mất lịch sử Redo.
        self.redo_stack = ArrayStack()

        return f'Tin nhắn: {self.get_message()}'

    def delete_last_word(self):
        """Xóa từ cuối cùng trong tin nhắn."""
        if not self.words:
            return "Lỗi: Không có từ để xóa"

        deleted_word = self.words.pop()

        # Lưu từ đã xóa để có thể khôi phục.
        self.undo_stack.push(("delete", deleted_word))

        self.redo_stack = ArrayStack()

        return (
            f'Đã xóa "{deleted_word}". '
            f'Tin nhắn: {self.get_message()}'
        )

    def undo(self):
        """Hoàn tác thao tác gần nhất."""
        if self.undo_stack.is_empty():
            return "Lỗi: Không có thao tác để hoàn tác"

        action, word = self.undo_stack.pop()

        if action == "type":
            # Hoàn tác gõ từ: xóa từ vừa gõ.
            self.words.pop()
            description = f'gõ "{word}"'

        else:
            # Hoàn tác xóa: thêm lại từ đã xóa.
            self.words.append(word)
            description = f'xóa "{word}"'

        self.redo_stack.push((action, word))

        return (
            f'Đã hoàn tác ({description}). '
            f'Tin nhắn: {self.get_message()}'
        )

    def redo(self):
        """Làm lại thao tác vừa hoàn tác."""
        if self.redo_stack.is_empty():
            return "Lỗi: Không có thao tác để làm lại"

        action, word = self.redo_stack.pop()

        if action == "type":
            self.words.append(word)
            description = f'gõ "{word}"'

        else:
            self.words.pop()
            description = f'xóa "{word}"'

        self.undo_stack.push((action, word))

        return (
            f'Đã làm lại ({description}). '
            f'Tin nhắn: {self.get_message()}'
        )

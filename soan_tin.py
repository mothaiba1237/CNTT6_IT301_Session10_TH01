class ArrayStack:
    """Ngăn xếp sử dụng list, đỉnh nằm ở cuối list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class Draft:
    """Quản lý nội dung tin nhắn và lịch sử Undo/Redo."""

    def __init__(self):
        self.words = ["Chào", "anh", "Hùng"]
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def get_message(self):
        if not self.words:
            return "(trống)"
        return " ".join(self.words)

    def type_word(self, word):
        # Kiểm tra từ nhập vào.
        if not word or len(word) > 20 or any(char.isspace() for char in word):
            return "Lỗi: Từ phải có từ 1 đến 20 ký tự và không có khoảng trắng"

        # Lưu thao tác gõ vào lịch sử Undo.
        self.undo_stack.push(("type", word))
        self.words.append(word)

        # Thao tác mới làm mất lịch sử Redo.
        self.redo_stack = ArrayStack()

        return f'Tin nhắn: {self.get_message()}'

    def delete_last_word(self):
        if not self.words:
            return "Lỗi: Không có từ để xóa"

        # Xóa từ cuối và lưu thao tác.
        word = self.words.pop()
        self.undo_stack.push(("delete", word))

        # Xóa lịch sử Redo.
        self.redo_stack = ArrayStack()

        return f'Đã xóa "{word}". Tin nhắn: {self.get_message()}'

    def undo(self):
        if self.undo_stack.is_empty():
            return "Lỗi: Không có thao tác để hoàn tác"

        action = self.undo_stack.pop()
        action_type, word = action

        if action_type == "type":
            self.words.pop()
            description = f'gõ "{word}"'
        else:
            self.words.append(word)
            description = f'xóa "{word}"'

        self.redo_stack.push(action)

        return (
            f"Đã hoàn tác ({description}). "
            f"Tin nhắn: {self.get_message()}"
        )

    def redo(self):
        if self.redo_stack.is_empty():
            return "Lỗi: Không có thao tác để làm lại"

        action = self.redo_stack.pop()
        action_type, word = action

        if action_type == "type":
            self.words.append(word)
            description = f'gõ "{word}"'
        else:
            self.words.pop()
            description = f'xóa "{word}"'

        self.undo_stack.push(action)

        return (
            f"Đã làm lại ({description}). "
            f"Tin nhắn: {self.get_message()}"
        )

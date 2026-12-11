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
    """Quản lý nội dung tin nhắn và lịch sử thao tác."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        if not self.words:
            return "(trống)"
        return " ".join(self.words)


def type_word(draft, word):
    # Loại bỏ khoảng trắng ở đầu và cuối.
    word = word.strip()

    # Kiểm tra dữ liệu nhập.
    if not word or len(word) > 20 or any(char.isspace() for char in word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    # Thêm từ và lưu thao tác.
    draft.words.append(word)
    draft.undo_stack.push(("gõ", word))

    # Thao tác mới xóa lịch sử làm lại.
    draft.redo_stack = ArrayStack()

    return word


def delete_word(draft):
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")

    # Xóa từ cuối.
    word = draft.words.pop()

    # Lưu thao tác để hoàn tác.
    draft.undo_stack.push(("xóa", word))

    # Xóa lịch sử làm lại.
    draft.redo_stack = ArrayStack()

    return word


def undo(draft):
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")

    action, word = draft.undo_stack.pop()

    if action == "gõ":
        draft.words.pop()
    else:
        draft.words.append(word)

    # Chuyển thao tác sang Stack làm lại.
    draft.redo_stack.push((action, word))

    return action, word


def redo(draft):
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")

    action, word = draft.redo_stack.pop()

    if action == "gõ":
        draft.words.append(word)
    else:
        draft.words.pop()

    # Chuyển thao tác trở lại Stack hoàn tác.
    draft.undo_stack.push((action, word))

    return action, word

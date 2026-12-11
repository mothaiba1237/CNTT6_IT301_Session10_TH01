
"""Module quản lý tin nhắn và chức năng Undo, Redo."""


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
    """Lớp quản lý nội dung tin nhắn."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        if self.words == []:
            return "(trống)"
        return " ".join(self.words)


def type_word(draft, word):
    # Xóa khoảng trắng ở đầu và cuối.
    word = word.strip()

    # Kiểm tra từ hợp lệ.
    if not word or len(word) > 20 or any(c.isspace() for c in word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    # Thêm từ vào tin nhắn.
    draft.words.append(word)

    # Lưu thao tác để có thể hoàn tác.
    draft.undo_stack.push(("gõ", word))

    # Thao tác mới làm mất lịch sử làm lại.
    draft.redo_stack = ArrayStack()

    return word


def delete_word(draft):
    # Không cho xóa khi tin nhắn rỗng.
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")

    # Lấy và xóa từ cuối.
    word = draft.words.pop()

    # Lưu thao tác xóa.
    draft.undo_stack.push(("xóa", word))

    # Xóa lịch sử làm lại.
    draft.redo_stack = ArrayStack()

    return word


def undo(draft):
    # Kiểm tra lịch sử hoàn tác.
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
    # Kiểm tra lịch sử làm lại.
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")

    action, word = draft.redo_stack.pop()

    if action == "gõ":
        draft.words.append(word)
    else:
        draft.words.pop()

    # Chuyển thao tác về Stack hoàn tác.
    draft.undo_stack.push((action, word))

    return action, word

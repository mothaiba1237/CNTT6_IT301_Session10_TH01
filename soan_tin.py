class ArrayStack:
    """Ngăn xếp sử dụng list, đỉnh nằm ở cuối."""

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
    """Lưu nội dung tin nhắn và lịch sử thao tác."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        if not self.words:
            return "(trống)"
        return " ".join(self.words)


def type_word(draft, word):
    # Loại bỏ khoảng trắng thừa ở hai đầu.
    word = word.strip()

    if not word or len(word) > 20 or any(c.isspace() for c in word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    draft.words.append(word)
    draft.undo_stack.push(("gõ", word))

    # Thao tác mới xóa lịch sử làm lại.
    draft.redo_stack = ArrayStack()

    return word


def delete_word(draft):
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")

    word = draft.words.pop()
    draft.undo_stack.push(("xóa", word))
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

    draft.undo_stack.push((action, word))

    return action, word

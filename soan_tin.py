
class ArrayStack:
    """Ngăn xếp dùng list, phần tử ở cuối list là đỉnh."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """Thêm phần tử vào đỉnh ngăn xếp."""
        self.items.append(item)

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.items.pop()

    def peek(self):
        """Xem phần tử ở đỉnh mà không lấy ra."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


class Draft:
    """Lưu nội dung bản nháp cùng lịch sử hoàn tác và làm lại."""

    def __init__(self, initial_text=""):
        self.words = initial_text.split() if initial_text else []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        """Trả về nội dung bản nháp."""
        return " ".join(self.words) if self.words else "(trống)"


def type_word(draft, word):
    """Thêm một từ; trả về từ đã chuẩn hóa."""
    cleaned = word.strip() if isinstance(word, str) else ""

    if (
        not cleaned
        or any(char.isspace() for char in cleaned)
        or not 1 <= len(cleaned) <= 20
    ):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    draft.words.append(cleaned)
    draft.undo_stack.push(("gõ", cleaned))

    # Thao tác mới làm mất lịch sử làm lại.
    draft.redo_stack = ArrayStack()

    return cleaned


def delete_word(draft):
    """Xóa từ cuối và trả về từ vừa xóa."""
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")

    deleted = draft.words.pop()

    # Lưu thao tác để có thể hoàn tác.
    draft.undo_stack.push(("xóa", deleted))

    draft.redo_stack = ArrayStack()

    return deleted


def undo(draft):
    """Đảo ngược thao tác gần nhất."""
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
    """Thực hiện lại thao tác vừa hoàn tác."""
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

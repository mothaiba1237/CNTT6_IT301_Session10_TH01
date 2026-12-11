
from soan_tin import Draft


def show_menu():
    """Hiển thị menu chính."""
    print("\n===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    # Khởi tạo tin nhắn ban đầu.
    draft = Draft("Chào anh Hùng")

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Tin nhắn: {draft.get_message()}")

        elif choice == "2":
            word = input("Từ: ")
            result = draft.type_word(word)
            print(result)

        elif choice == "3":
            print(draft.delete_last_word())

        elif choice == "4":
            print(draft.undo())

        elif choice == "5":
            print(draft.redo())

        elif choice == "6":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6")


if __name__ == "__main__":
    main()

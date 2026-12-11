from soan_tin import Draft


def show_menu():
    print("\n===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    draft = Draft()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("Tin nhắn:", draft.get_message())

        elif choice == "2":
            word = input("Từ: ")
            result = draft.type_word(word)
            print(result)

        elif choice == "3":
            result = draft.delete_last_word()
            print(result)

        elif choice == "4":
            result = draft.undo()
            print(result)

        elif choice == "5":
            result = draft.redo()
            print(result)

        elif choice == "6":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Chức năng không hợp lệ")


if __name__ == "__main__":
    main()

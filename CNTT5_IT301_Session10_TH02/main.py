"""Chương trình menu dòng lệnh hàng chờ tổng đài Mobifone. Chạy: python main.py"""

from tong_dai import answer, incoming, make_queue, waiting


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def _print_waiting_queue(queue):
    """In danh sách cuộc gọi đang chờ và tổng số cuộc gọi."""
    items = waiting(queue)
    for index, (code, phone) in enumerate(items, start=1):
        print(f"{index}. {code} | {phone}")
    print(f"Đang chờ: {len(items)} cuộc gọi")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            _print_waiting_queue(queue)
        elif choice == "2":
            phone_text = input("Số điện thoại: ")
            try:
                code, phone = incoming(queue, phone_text)
                position = queue.size()
                print(f"Đã xếp {code} ({phone}), vị trí {position}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                code, phone = answer(queue)
                print(f"Đang nghe {code} ({phone}).")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                code, phone = queue.peek()
                print(f"Tiếp theo: {code} ({phone})")
            except IndexError:
                print("Không có cuộc gọi đang chờ.")
        elif choice == "5":
            print("Tổng đài kết thúc ca trực. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
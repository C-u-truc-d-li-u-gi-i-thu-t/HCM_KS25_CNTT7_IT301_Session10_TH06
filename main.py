"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    board = make_board()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Bếp đóng ca. Tạm biệt!")
            break

        if choice == "1":
            for code, dish in board.orders:
                print(f"{code} | {dish}")
            print(f"Đang hiện {len(board.orders)}/{board.orders.maxlen} đơn")

        elif choice == "2":
            try:
                dish = input("Món: ")
                order, removed = add_order(board, dish)
                print(f"Đã thêm {order[0]}: {order[1]}.")
                if removed is not None:
                    print(f"{removed[0]} rời màn hình.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                code = input("Mã đơn: ")
                order = finish(board, code)
                print(f"Đã xong {order[0]}: {order[1]}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
            for n, del_ms, slice_ms, deque_ms in bench_window(SIZES):
                print(f"{n} | {del_ms:.1f} | {slice_ms:.1f} | {deque_ms:.1f}")

        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

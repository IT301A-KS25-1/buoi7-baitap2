"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""

from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in Lỗi: <thông báo>."""
    hall = make_sample_hall()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Hiển thị sơ đồ và số ghế còn trống.
            print(render(hall))

            free, total = free_count(hall)
            print(f"Còn trống {free}/{total} ghế")

        elif choice == "2":
            # Đặt ghế.
            seat = input("Ghế (ví dụ C5): ")

            try:
                booked_seat = book(hall, seat)
                print(f"Đã đặt ghế {booked_seat}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Hủy ghế.
            seat = input("Ghế (ví dụ C5): ")

            try:
                canceled_seat = cancel(hall, seat)
                print(f"Đã hủy ghế {canceled_seat}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Tìm nhóm ghế ngồi cạnh nhau.
            people = input("Số người: ")

            try:
                k = int(people)

                if not 1 <= k <= 10:
                    raise ValueError(
                        "Số người phải là số nguyên từ 1 đến 10"
                    )

                result = find_block(hall, k)

                if result is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    first_seat, last_seat = result
                    print(f"Gợi ý: {first_seat} đến {last_seat}")

            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")

        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()

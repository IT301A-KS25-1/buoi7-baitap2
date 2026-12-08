"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt).
Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Tạo phòng chiếu, mỗi hàng là một list riêng."""
    if (not isinstance(rows, int) or isinstance(rows, bool)
            or not isinstance(cols, int) or isinstance(cols, bool)
            or not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")

    # Tạo list riêng cho từng hàng, tránh dùng chung tham chiếu.
    hall = [["." for _ in range(cols)] for _ in range(rows)]
    return hall


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Vẽ sơ đồ phòng chiếu."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Chuyển tên ghế thành chỉ số hàng và cột."""
    seat = text.strip().upper() if isinstance(text, str) else ""

    # Kiểm tra đúng định dạng: một chữ cái và các chữ số.
    if (len(seat) < 2 or seat[0] not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            or not all(char in "0123456789" for char in seat[1:])):
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(seat[0]) - ord("A")
    col_index = int(seat[1:]) - 1

    # Kiểm tra ghế có nằm trong phòng chiếu không.
    if (row_index >= len(hall) or col_index < 0
            or col_index >= len(hall[0])):
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_index, col_index


def book(hall, text):
    """Đặt ghế, không cho phép đặt trùng."""
    row_index, col_index = parse_seat(hall, text)

    seat = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat} đã có người đặt")

    hall[row_index][col_index] = "X"
    return seat


def cancel(hall, text):
    """Hủy đặt ghế, không cho phép hủy ghế đang trống."""
    row_index, col_index = parse_seat(hall, text)

    seat = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat} chưa được đặt")

    hall[row_index][col_index] = "."
    return seat


def free_count(hall):
    """Đếm số ghế trống và tổng số ghế."""
    total = 0
    free = 0

    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1

    return free, total


def find_block(hall, k):
    """Tìm khối k ghế trống liên tiếp đầu tiên."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        return None

    for row_index, row in enumerate(hall):
        consecutive = 0

        for col_index, seat in enumerate(row):
            if seat == ".":
                consecutive += 1
            else:
                consecutive = 0

            # Đã tìm đủ k ghế liên tiếp.
            if consecutive == k:
                start_col = col_index - k + 1

                first_seat = f"{chr(65 + row_index)}{start_col + 1}"
                last_seat = f"{chr(65 + row_index)}{col_index + 1}"

                return first_seat, last_seat

    return None

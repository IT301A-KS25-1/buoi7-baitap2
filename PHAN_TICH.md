# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem sơ đồ ghế | Lựa chọn menu (chuỗi số) | Hiển thị sơ đồ ghế và `Còn trống 44/50 ghế` | Không có bẫy dữ liệu |
| Đặt ghế | Tên ghế (str), ví dụ `C5`, `a5` | `Đã đặt ghế C5.` | Ghế sai định dạng: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; đặt trùng: `Lỗi: Ghế C5 đã có người đặt` |
| Hủy ghế | Tên ghế (str), ví dụ `C5` | `Đã hủy ghế C5.` | Ghế sai định dạng: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; ghế trống: `Lỗi: Ghế C5 chưa được đặt` |
| Tìm ghế ngồi cùng nhau | Số người k (int từ 1 đến 10) | `Gợi ý: A5 đến A7` | Nhập không phải số nguyên hoặc ngoài khoảng: `Lỗi: Số người phải là số nguyên từ 1 đến 10`; không đủ ghế: `Không còn đủ ghế liền nhau.` |
| Thoát | Lựa chọn `5` | `Chúc quý khách xem phim vui vẻ!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Dữ liệu ban đầu:**
- Phòng chiếu có 5 hàng (A, B, C, D, E).
- Mỗi hàng có 10 ghế.
- Tổng cộng 50 ghế.
- Các ghế đã đặt: A3, A4, C5, C6, C7, E1.
- Số ghế trống ban đầu: 44.

## 2. Luồng chương trình

1. Bắt đầu chương trình.
2. Gọi `make_sample_hall()` để tạo phòng chiếu 5 hàng x 10 ghế và đặt trước các ghế trong `BOOKED`.
3. Hiển thị menu bằng hàm `show_menu()`.
4. Nhập lựa chọn từ 1 đến 5.
5. Xử lý theo lựa chọn:
   - **Chọn 1:** Gọi `render()` để hiển thị sơ đồ, gọi `free_count()` để đếm ghế trống.
   - **Chọn 2:** Nhập tên ghế, gọi `book()` để kiểm tra và đặt ghế. Nếu có lỗi thì in thông báo lỗi.
   - **Chọn 3:** Nhập tên ghế, gọi `cancel()` để kiểm tra và hủy ghế. Nếu có lỗi thì in thông báo lỗi.
   - **Chọn 4:** Nhập số người k, kiểm tra k từ 1 đến 10, gọi `find_block()` để tìm nhóm ghế trống liên tiếp đầu tiên.
   - **Chọn 5:** In `Chúc quý khách xem phim vui vẻ!` và kết thúc chương trình.
6. Nếu lựa chọn không hợp lệ, in thông báo lỗi và quay lại menu.
7. Lặp lại menu cho đến khi người dùng chọn 5.

**Mã giả:**

```text
BẮT ĐẦU
    hall = make_sample_hall()

    LẶP VÔ HẠN
        show_menu()
        Nhập choice

        NẾU choice = 1
            Hiển thị sơ đồ
            Đếm ghế trống

        NẾU choice = 2
            Nhập tên ghế
            Thử đặt ghế
            Nếu lỗi thì thông báo

        NẾU choice = 3
            Nhập tên ghế
            Thử hủy ghế
            Nếu lỗi thì thông báo

        NẾU choice = 4
            Nhập số người k
            Kiểm tra k
            Tìm khối ghế liên tiếp
            Hiển thị kết quả

        NẾU choice = 5
            In lời chúc
            THOÁT VÒNG LẶP

        NẾU lựa chọn sai
            In thông báo lỗi

KẾT THÚC
```

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

**Cách tạo sai:**

```python
hall = [["."] * 3] * 2
```

Sơ đồ tham chiếu:

```text
hall
 |
 +---- hall[0] ----+
 |                 |
 +---- hall[1] ----+----> [".", ".", "."]
```

Hai hàng cùng trỏ đến một list nên khi thay đổi một hàng, hàng còn lại cũng thay đổi.

Kiểm chứng:

```python
hall = [["."] * 3] * 2

print(hall[0] is hall[1])  # True

hall[0][0] = "X"
print(hall)
# [['X', '.', '.'], ['X', '.', '.']]
```

**Cách tạo đúng:**

```python
hall = [["." for _ in range(3)] for _ in range(2)]
```

Sơ đồ tham chiếu:

```text
hall
 |
 +---- hall[0] ----> [".", ".", "."]
 |
 +---- hall[1] ----> [".", ".", "."]
```

Mỗi hàng là một list riêng biệt nên thay đổi hàng này không ảnh hưởng đến hàng khác.

Kiểm chứng:

```python
hall = [["." for _ in range(3)] for _ in range(2)]

print(hall[0] is hall[1])  # False

hall[0][0] = "X"
print(hall)
# [['X', '.', '.'], ['.', '.', '.']]
```

**Kết luận:** Phải sử dụng list comprehension để tạo từng hàng riêng biệt, tránh lỗi các hàng dùng chung tham chiếu.

## 4. Công thức chỉ số và Big-O

### 4.1. Công thức chuyển tên ghế thành chỉ số

Với tên ghế có dạng một chữ cái hàng và một số ghế, ví dụ `C5`:

- Chỉ số hàng: `ord("C") - ord("A") = 2`.
- Chỉ số ghế: `5 - 1 = 4`.

Công thức tổng quát:

```python
row_index = ord(seat[0]) - ord("A")
col_index = int(seat[1:]) - 1
```

Ví dụ:

| Tên ghế | Chỉ số hàng | Chỉ số cột |
|---|---:|---:|
| A1 | 0 | 0 |
| A5 | 0 | 4 |
| C5 | 2 | 4 |
| E10 | 4 | 9 |

### 4.2. Độ phức tạp thuật toán

Gọi:
- R: số hàng trong phòng chiếu.
- C: số ghế trong mỗi hàng.

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Tạo phòng `make_hall` | O(R × C) | Phải tạo R hàng, mỗi hàng có C ghế |
| Đổi tên ghế `parse_seat` | O(L), xem như O(1) | Kiểm tra chuỗi tên ghế có độ dài L; độ dài bị giới hạn |
| Đặt ghế `book` | O(1) | Truy cập trực tiếp một ô bằng chỉ số và cập nhật trạng thái |
| Hủy ghế `cancel` | O(1) | Truy cập trực tiếp một ô và đổi trạng thái |
| Đếm ghế trống `free_count` | O(R × C) | Phải duyệt toàn bộ các hàng và ghế |
| Tìm khối ghế `find_block` | O(R × C) | Trong trường hợp xấu nhất phải duyệt tất cả R × C ghế |


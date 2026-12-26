# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|----|----|----|----|
| Xem lịch theo tiêu chí | 1 , 2 , 3 - str | Danh sách đánh số k. <mã> | <giờ> |
| Đặt vé | suất str , không phân biệt hoa thường | Đã đặt vé suất <mã>, còn <n> ghế | Lỗi: Không có suất <mã>Lỗi: Suất <mã> đã hết véLỗi: Số vé phải từ 1 đến <ghế trống> |
| Xem suất còn vé | Không có input bổ sung (lọc seats > 0, xếp như tiêu chí "1") | Danh sách đánh số các suất còn ghế |    |
| Thoát | số | Tạm biệt |    |

## 2. Luồng chương trình

\-Khởi tạo shows = make_shows() (6 suất theo thứ tự lên lịch).

\-Vào vòng lặp

while True: In menu chính qua show_menu() và đọc choice = input("Chọn chức năng (1-4): ").strip(). match choice: "1": In menu phụ (1..3),

đọc criterion,

gọi sort_shows(shows, criterion).

Nếu ValueError -> in Lỗi: ; ngược lại gọi show_rows(rows). "2":

Đọc code và seats_text,

gọi book(shows, code, seats_text). Nếu ValueError -> in Lỗi: ;

ngược lại in Đã đặt vé suất mã, còn n ghế. "3": Gọi still_open(shows) rồi show_rows().

"4": In Tạm biệt! và break. _ : In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4..

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Cấu trúc mỗi phần tử: s = \[mã, phim, giờ, phòng, ghế_trống\].

* Tiêu chí "1": key=lambda s: (s\[2\], s\[3\]) — giờ tăng, cùng giờ thì phòng tăng.
* Tiêu chí "2": key=lambda s: (-s\[4\], s\[2\], s\[3\]) — ghế trống giảm (-s\[4\]), cùng ghế thì giờ tăng, rồi phòng tăng.
* Tiêu chí "3": key=lambda s: (s\[1\], s\[2\]) — tên phim tăng, cùng phim thì giờ tăng.

## 4. Vì sao reverse=True sai

đảo chiều toàn bộ tuple khóa, không thể chỉ đảo riêng số ghế trống

## 5. Big-O, sorted và list.sort()

| **Tiêu chí** | sorted(shows, key=...) | shows.sort(key=...) |
|----|----|----|
| **Độ phức tạp thời gian** | O(n \\log n) | O(n \\log n)  |
| **Không gian phụ** | O(n) - tạo list mới | O(n) bộ nhớ làm việc Timsort, nhưng sửa tại chỗ |
| **Tác động lên** shows **gốc** | Không đổi  | Có  ghi đè thứ tự gốc |
| **Phù hợp với đề bài** | **Bắt buộc** (1 lần gọi, không sửa lịch gốc, đạt 20.000 suất trong 2s) | Không dùng |



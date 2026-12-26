# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|----|----|----|----|
| 1. Xem danh sách ưu tiên | Không | Danh sách đánh số theo độ ưu tiên (không sửa waitlist) | Rỗng: in rỗng |
| 2. Thêm hành khách chờ | code, name, tier_text, points_text, time_text (str) | Đã thêm  | Lỗi: Mã hành khách phải có dạng VN và 4 chữ sốLỗi: Hành khách đã trong danh sách chờ: Lỗi: Tên hành khách không được để trốngLỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, ThườngLỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000Lỗi: Giờ check-in phải có dạng HH:MM |
| 3. Cấp ghế Thương gia | seats_text (str số nguyên 1..n) | Danh sách nâng hạng + Còn <n> hành khách chờ | Lỗi: Danh sách chờ đang trốngLỗi: Số ghế phải từ 1 đến <n> |
| 4. Thoát | "4" (str) | Tạm biệt! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình


1. Khởi tạo waitlist = make_waitlist().
2. Vòng lặp menu: in menu, đọc choice, dùng match/case:
   * "1": show_rows(priority_list(waitlist)).
   * "2": đọc 5 trường -> gọi add_passenger(...), bắt ValueError in Lỗi: .
   * "3": đọc seats_text -> gọi upgrade(...), bắt ValueError in Lỗi: .
   * "4": in Tạm biệt!, break.
   * _: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4..

## 3. Khóa tuple, chạy tay

TIER_RANK[check_tier(p[2])], -p[3], p[4], p[0]
 Python so sánh từng phần tử từ trái sang phải


1. VN1003 Chi: (0, -150000, "07:20", "VN1003")
2. VN1007 Khánh: (1, -120000, "07:05", "VN1007")
3. VN1004 Dũng: (1, -88000, "06:30", "VN1004")
4. VN1002 Bình: (1, -88000, "06:55", "VN1002")
5. VN1005 Giang: (2, -61000, "06:10", "VN1005")
6. VN1001 An: (3, -52000, "06:40", "VN1001")
7. VN1006 Hà: (4, 0, "06:05", "VN1006")

## 4. Hai cách làm sai và kết quả sai

* So chuỗi tên hạng thẻ: Xếp theo thứ tự thay vì thứ bậc nghiệp vụ (ví dụ "Bạc" đứng trước "Bạch kim").
* Dùng reverse=True: Đảo chiều toàn bộ tuple khóa, làm giờ check-in bị đảo (muộn trước sớm) và mã hành khách bị đảo.

## 5. Big-O

* priority_list: O(n log n) thời gian 1 lần sorted, O(n) không gian phụ.
* upgrade: O(n log n) thời gian (gọi priority_list), O(n) không gian phụ.
* Tra TIER_RANK: O(1) trung bình nhờ bảng băm (dict).



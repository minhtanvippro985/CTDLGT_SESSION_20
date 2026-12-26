"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""
import re

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    if not isinstance(text, str):
        raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")
    cleaned = " ".join(text.strip().split()).casefold()
    for tier in TIERS:
        if tier.casefold() == cleaned:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    if not re.fullmatch(r"VN\d{4}", normalized_code):
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    for item in waitlist:
        if item[0].upper() == normalized_code:
            raise ValueError(f"Hành khách đã trong danh sách chờ: {normalized_code}")

    cleaned_name = name.strip() if isinstance(name, str) else ""
    if not cleaned_name:
        raise ValueError("Tên hành khách không được để trống")

    tier = check_tier(tier_text)

    if isinstance(points_text, bool):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10.000.000")
    if isinstance(points_text, int):
        points = points_text
    elif isinstance(points_text, str):
        raw_points = points_text.strip()
        if not re.fullmatch(r"[+-]?\d+", raw_points):
            raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10.000.000")
        points = int(raw_points)
    else:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10.000.000")
    if points < 0 or points > 10_000_000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10.000.000")

    cleaned_time = time_text.strip() if isinstance(time_text, str) else ""
    if not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", cleaned_time):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((normalized_code, cleaned_name, tier, points, cleaned_time))
    return normalized_code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(
        waitlist,
        key=lambda p: (TIER_RANK[check_tier(p[2])], -p[3], p[4], p[0]),
    )


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")

    n = len(waitlist)
    if isinstance(seats_text, bool):
        raise ValueError(f"Số ghế phải từ 1 đến {n}")
    if isinstance(seats_text, int):
        k = seats_text
    elif isinstance(seats_text, str):
        raw_seats = seats_text.strip()
        if not re.fullmatch(r"[+-]?\d+", raw_seats):
            raise ValueError(f"Số ghế phải từ 1 đến {n}")
        k = int(raw_seats)
    else:
        raise ValueError(f"Số ghế phải từ 1 đến {n}")

    if k < 1 or k > n:
        raise ValueError(f"Số ghế phải từ 1 đến {n}")

    granted = priority_list(waitlist)[:k]
    granted_codes = {p[0] for p in granted}
    waitlist[:] = [p for p in waitlist if p[0] not in granted_codes]
    return granted

"""Lịch suất chiếu trong ngày của CGV."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu theo thứ tự lên lịch."""
    return [
        ["S01", "Lật Mặt 8", "19:30", 3, 42],
        ["S02", "Doraemon", "09:15", 1, 120],
        ["S03", "Lật Mặt 8", "09:15", 2, 42],
        ["S04", "Mai", "21:50", 1, 0],
        ["S05", "Doraemon", "14:00", 2, 80],
        ["S06", "Mai", "19:30", 1, 42],
    ]


def check_criterion(text):
    """Chuẩn hóa và kiểm tra tiêu chí 1, 2 hoặc 3."""
    criterion = str(text).strip()
    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return criterion


def sort_shows(shows, criterion):
    """Trả list mới đã sắp xếp; không làm thay đổi lịch gốc."""
    criterion = check_criterion(criterion)

    if criterion == "1":
        return sorted(shows, key=lambda show: (show[2], show[3]))

    if criterion == "2":
        return sorted(shows, key=lambda show: (-show[4], show[2], show[3]))

    return sorted(shows, key=lambda show: (show[1].lower(), show[2]))


def find_show(shows, code):
    """Tìm suất theo mã, không phân biệt chữ hoa và chữ thường."""
    target = str(code).strip().lower()
    for show in shows:
        if show[0].lower() == target:
            return show
    raise ValueError("Không có suất " + str(code).strip())


def book(shows, code, seats_text):
    """Đặt vé, cập nhật số ghế trống và trả về mã cùng số ghế còn lại."""
    show = find_show(shows, code)

    if show[4] == 0:
        raise ValueError("Suất " + show[0] + " đã hết vé")

    try:
        seats = int(str(seats_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số vé phải là số nguyên")

    if seats < 1 or seats > show[4]:
        raise ValueError("Số vé phải từ 1 đến " + str(show[4]))

    show[4] -= seats
    return show[0], show[4]


def still_open(shows):
    """Trả list mới gồm các suất còn ghế, theo tiêu chí 1."""
    available_shows = [show for show in shows if show[4] > 0]
    return sort_shows(available_shows, "1")

"""Nghiệp vụ thưởng chuỗi ngày mua hàng của khách thân thiết Bách Hóa Xanh.

Lịch sử là list các ngày mua (số nguyên: số thứ tự ngày, date.toordinal()), tăng dần, không trùng.
Một "chuỗi" là các ngày mua liên tiếp nhau (ngày sau = ngày trước + 1). Mỗi ngày mua được điểm bằng độ dài chuỗi
tính đến ngày đó, tối đa 7 điểm.
"""
import timeit
from datetime import date


SAMPLE_DAYS = [date(2026, 11, d).toordinal() for d in (1, 2, 3, 5, 6, 10, 11, 12, 13)]


def make_days():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_DAYS[:]


def make_big_days(n):
    """Có sẵn. Lịch sử giả lập n ngày mua."""
    start = date(2020, 1, 1).toordinal()
    return [start + k + k // 9 for k in range(n)]


def to_text(day):
    """Có sẵn. Số thứ tự ngày -> "2026-11-13"."""
    return date.fromordinal(day).isoformat()


def _streak_end(days):
    """Tính độ dài chuỗi liên tiếp kết thúc tại ngày cuối."""
    if not days:
        return 0

    streak = 1

    for i in range(len(days) - 1, 0, -1):
        if days[i] == days[i - 1] + 1:
            streak += 1
        else:
            break

    return streak


def report_slow(days):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về (chuỗi dài nhất, chuỗi hiện tại kết thúc ở ngày cuối, tổng điểm);
    lịch sử rỗng trả (0, 0, 0)."""
    if not days:
        return 0, 0, 0
    longest, _, points = report_slow(days[:-1])
    current = _streak_end(days)
    return max(longest, current), current, points + min(current, 7)


def report_fast(days):
    """Cùng kết quả với report_slow; một lượt duyệt; 100.000 ngày trong 1 giây, không RecursionError.
    Không gọi report_slow, không đổi giới hạn đệ quy, không làm đổi days."""
    longest_streak = 0
    current_streak = 0
    total_points = 0
    previous_day = None

    for day in days:
        if previous_day is not None and day == previous_day + 1:
            current_streak += 1
        else:
            current_streak = 1

        if current_streak > longest_streak:
            longest_streak = current_streak

        total_points += min(current_streak, 7)
        previous_day = day

    return longest_streak, current_streak, total_points


def add_day(days, text):
    """Ghi ngày mua "YYYY-MM-DD" vào cuối lịch sử, trả về số thứ tự ngày. Lỗi (lịch sử giữ nguyên):
    "Ngày phải có dạng YYYY-MM-DD", "Ngày mua phải sau ngày mua gần nhất (<YYYY-MM-DD>)"."""
    try:
        if not isinstance(text, str):
            raise ValueError

        text = text.strip()

        if len(text) != 10 or text[4] != "-" or text[7] != "-":
            raise ValueError

        new_date = date.fromisoformat(text)

        if new_date.isoformat() != text:
            raise ValueError

    except (ValueError, TypeError):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    ordinal = new_date.toordinal()

    if days and ordinal <= days[-1]:
        latest = to_text(days[-1])
        raise ValueError(
            f"Ngày mua phải sau ngày mua gần nhất ({latest})"
        )

    days.append(ordinal)
    return ordinal


def benchmark(sizes, number=3):
    """Với từng n trong sizes, trên make_big_days(n): đo bằng timeit một lần report_slow và report_fast (ms).
    Trả về list bộ (n, ms bản cũ, ms bản mới)."""
    results = []

    for n in sizes:
        days = make_big_days(n)

        slow_time = timeit.timeit(
            lambda: report_slow(days),
            number=number
        ) * 1000 / number

        fast_time = timeit.timeit(
            lambda: report_fast(days),
            number=number
        ) * 1000 / number

        results.append((n, slow_time, fast_time))

    return results


def slow_fails(n):
    """True nếu report_slow trên make_big_days(n) gặp RecursionError."""
    try:
        report_slow(make_big_days(n))
        return False
    except RecursionError:
        return True
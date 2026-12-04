"""Chương trình menu dòng lệnh thưởng chuỗi ngày mua Bách Hóa Xanh. Chạy: python main.py"""
from chuoi_ngay import (
    make_days,
    make_big_days,
    to_text,
    report_fast,
    add_day,
    benchmark,
    slow_fails
)

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - THƯỞNG CHUỖI NGÀY MUA =====")
    print("1. Xem các ngày mua gần nhất")
    print("2. Ghi ngày mua")
    print("3. Báo cáo chuỗi và điểm thưởng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    days = make_days()

    while True:
        show_menu()
        choice = input("Vui lòng chọn chức năng: ").strip()

        if choice == "1":
            try:
                k = int(input("Nhập số ngày muốn xem: ").strip())

                if k <= 0:
                    raise ValueError("Số ngày phải là số nguyên dương")

                recent_days = days[-k:]

                for day in reversed(recent_days):
                    print(to_text(day), end="")

                    if day != recent_days[0]:
                        print(", ", end="")

                print()

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            text = input("Nhập ngày mua (YYYY-MM-DD): ")

            try:
                ordinal = add_day(days, text)
                current_streak = report_fast(days)[1]

                print(
                    f"Đã ghi {to_text(ordinal)}. "
                    f"Chuỗi hiện tại: {current_streak} ngày."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            longest, current, points = report_fast(days)

            print(
                f"Chuỗi dài nhất: {longest} ngày | "
                f"Chuỗi hiện tại: {current} ngày | "
                f"Điểm thưởng: {points}"
            )

        elif choice == "4":
            try:
                rows = benchmark(SIZES)

                print("Số ngày | Bản cũ (ms) | Bản mới (ms)")

                for n, slow_ms, fast_ms in rows:
                    print(
                        f"{n:7d} | "
                        f"{slow_ms:11.3f} | "
                        f"{fast_ms:11.3f}"
                    )

                if slow_fails(3000):
                    print("Bản cũ với 3.000 ngày: RecursionError")

            except (ValueError, RecursionError) as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
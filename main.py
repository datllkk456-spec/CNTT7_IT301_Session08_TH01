
"""Chương trình menu dòng lệnh hàng chờ bưu cục Viettel Post.
Chạy: python main.py
"""

from hang_cho import (
    make_line,
    take_ticket,
    call_next,
    position,
    leave
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in Lỗi: <thông báo>."""

    # Khởi tạo hàng chờ mẫu
    line = make_line()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                # Xem hàng chờ
                print(line.to_text())
                print(f"Đang chờ: {line.count()} khách")

            elif choice == "2":
                # Cấp số mới
                ticket = take_ticket(line)
                waiting = line.count() - 1

                print(
                    f"Đã cấp số {ticket}. "
                    f"Phía trước có {waiting} khách."
                )

            elif choice == "3":
                # Gọi khách tiếp theo
                try:
                    ticket = call_next(line)
                    print(f"Mời khách số {ticket} đến quầy.")
                except IndexError:
                    print("Không còn khách trong hàng chờ.")

            elif choice == "4":
                # Tra vị trí khách
                text = input("Nhập số thứ tự: ")
                index = position(line, text)

                waiting_ahead = index - 1
                remaining = line.count() - index

                ticket = text.strip().upper()

                print(
                    f"{ticket} đang ở vị trí {index}, "
                    f"còn {remaining} khách phía trước."
                )

            elif choice == "5":
                # Khách bỏ về
                text = input("Nhập số thứ tự khách bỏ về: ")
                ticket = leave(line, text)

                print(f"Đã xóa khách số {ticket} khỏi hàng chờ.")

            elif choice == "6":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")

        except IndexError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()


"""Nghiệp vụ hàng chờ nhận hàng tại bưu cục Viettel Post.

Hàng chờ là danh sách liên kết đơn có head (khách được gọi tiếp theo) và tail (khách vừa lấy số).
Mỗi node giữ một số thứ tự dạng "VP001". Không dùng list Python để lưu hàng chờ.
"""

import re

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail; issued là số lượt đã cấp số."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        """Chuỗi dạng VP001 -> VP002 -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        """Thêm node mới vào cuối hàng."""
        new_node = Node(value)

        # Nếu hàng đang rỗng
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới sau tail hiện tại
            self.tail.next = new_node
            self.tail = new_node

    def remove_first(self):
        """Lấy và trả về giá trị ở đầu hàng."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)

        # Lưu giá trị khách đầu hàng
        value = self.head.value

        # Chuyển head sang node tiếp theo
        self.head = self.head.next

        # Nếu hàng không còn khách, tail cũng phải về None
        if self.head is None:
            self.tail = None

        return value

    def count(self):
        """Đếm số node trong hàng."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def find(self, value):
        """Tìm vị trí node, bắt đầu từ 0."""
        current = self.head
        index = 0

        while current is not None:
            if current.value == value:
                return index

            current = current.next
            index += 1

        return None

    def remove(self, value):
        """Xóa node đầu tiên có giá trị cần tìm."""
        current = self.head
        previous = None

        while current is not None:
            if current.value == value:

                # Trường hợp xóa node đầu tiên
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                # Nếu xóa node cuối, cập nhật tail
                if current == self.tail:
                    self.tail = previous

                # Nếu hàng rỗng, cả head và tail đều None
                if self.head is None:
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False


def take_ticket(line):
    """Cấp số mới và thêm khách vào cuối hàng."""
    line.issued += 1

    ticket = f"VP{line.issued:03d}"

    line.add_last(ticket)

    return ticket


def make_line():
    """Hàng chờ mẫu: đã cấp VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    """Chuẩn hóa số thứ tự và kiểm tra định dạng."""
    ticket = text.strip().upper()

    if re.fullmatch(r"VP\d{3}", ticket) is None:
        raise ValueError(
            "Số thứ tự phải có dạng VP và 3 chữ số"
        )

    return ticket


def call_next(line):
    """Gọi khách đầu hàng."""
    return line.remove_first()


def position(line, text):
    """Tìm vị trí khách, đếm từ 1."""
    ticket = normalize(text)

    index = line.find(ticket)

    if index is None:
        raise ValueError(
            f"Không có số {ticket} trong hàng chờ"
        )

    return index + 1


def leave(line, text):
    """Xóa khách khỏi hàng chờ."""
    ticket = normalize(text)

    if not line.remove(ticket):
        raise ValueError(
            f"Không có số {ticket} trong hàng chờ"
        )

    return ticket

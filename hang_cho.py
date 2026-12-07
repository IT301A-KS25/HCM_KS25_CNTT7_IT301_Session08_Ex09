"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()

        # kiểm tra tồn tại
        current = self.head

        while current is not None:
            if current.value.split(" - ")[0] == code:
                return f"Bài {code} đã có trong hàng chờ."

            current = current.next

        # tạo node mới
        song = f"{code} - {title}"
        new_node = Node(song)

        # hàng chờ rỗng
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # nối node cuối htai -> node mới
            self.tail.next = new_node

            # update node cuối
            self.tail = new_node

        self.size += 1

        return f"Đã thêm: {song}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        # kiểm tra rỗng
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."

        # bài đầu tiên
        song = self.head.value

        # chuyển head -> node tiếp theo
        self.head = self.head.next

        self.size -= 1

        # không còn bài 
        if self.head is None:
            self.tail = None

        return f"Đang phát: {song}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        code = code.strip().upper()

        previous = None
        current = self.head

        # tìm node xóa
        while current is not None:
            current_code = current.value.split(" - ")[0]

            if current_code == code:
                break

            previous = current
            current = current.next

        # không tìm thấy
        if current is None:
            return f"Không tìm thấy bài {code} trong hàng chờ."

        # xóa node đầu
        if previous is None:
            self.head = current.next
        else:
            # nối node trước với sau
            previous.next = current.next

        # xóa node cuối
        if current is self.tail:
            self.tail = previous

        self.size -= 1

        return f"Đã bỏ: {current.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        lines = []

        current = self.head
        index = 1

        # duyệt hàng chờ
        while current is not None:
            lines.append(f"{index}. {current.value}")

            current = current.next
            index += 1

        # hàng chờ rỗng
        if len(lines) == 0:
            return ["Hàng chờ đang trống."]

        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)

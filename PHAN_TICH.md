# Phân tích và thiết kế: hàng chờ phát nhạc Zing MP3

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | code: str, title: str | Thông báo thêm bài thành công | Bẫy 1: Chuẩn hóa mã thành chữ hoa, xóa khoảng trắng và trả về "Đã thêm: ZM002 - Mưa đêm". Bẫy 2: Nếu mã đã tồn tại, trả về "Bài ZM001 đã có trong hàng chờ." |
| `play_next()` | Không có | Thông báo bài đang phát | Bẫy 3: Nếu hàng chờ rỗng, trả về "Hàng chờ đang trống, không có bài để phát." |
| `remove_song(code)` | code: str | Thông báo bỏ bài thành công | Bẫy 4: Nếu không tìm thấy mã bài, trả về "Không tìm thấy bài ZM999 trong hàng chờ.". Bẫy 5: Nếu xóa bài cuối, phải cập nhật tail về node đứng trước để có thể thêm bài mới chính xác. |
| `to_lines()` | Không có | List chứa các bài trong hàng chờ | Nếu hàng chờ rỗng, trả về ["Hàng chờ đang trống."]. |

## 2. Giải pháp cho remove_song
Hình vẽ ba trường hợp (bỏ bài đầu, bỏ bài giữa, bỏ bài cuối) và các liên kết phải sửa:

1. Trường hợp 1: Xóa node đầu
trước khi xóa:
head
 ↓
[ZM001] → [ZM002] → [ZM003] → None

sau khi xóa:
head
 ↓
[ZM002] → [ZM003] → None

liên kết phải sửa:
Cập nhật head sang node tiếp theo.
Nếu danh sách chỉ có một node thì tail = None.
self.head = current.next

2. Trường hợp 2: Xóa node giữa
trước khi xóa: [ZM001] → [ZM002] → [ZM003] → None
sau khi xóa: [ZM001] ─────────→ [ZM003] → None

liên kết phải sửa:
Cho node đứng trước trỏ đến node đứng sau.
Node cần xóa không còn nằm trong danh sách.
previous.next = current.next

3. Trường hợp 3: Xóa node cuối
trước khi xóa:
head
 ↓
[ZM001] → [ZM002] → [ZM003] → None
                         ↑
                        tail

sau khi xóa:
head
 ↓
[ZM001] → [ZM002] → None
             ↑
            tail

liên kết phải sửa:
Cho node đứng trước trỏ đến None.
Cập nhật tail về node đứng trước.
previous.next = None
self.tail = previous

## 3. Mã giả

### add_song
Ý tưởng: Thêm node mới vào cuối hàng chờ.
Các bước:
1. Xóa khoảng trắng hai đầu của code và title.
2. Chuyển code thành chữ hoa.
3. Duyệt hàng chờ để kiểm tra mã bài đã tồn tại chưa.
4. Nếu trùng, trả về thông báo.
5. Tạo node mới.
6. Nếu hàng chờ rỗng, cho head và tail cùng trỏ đến node mới.
7. Nếu không rỗng, nối tail.next đến node mới rồi cập nhật tail.
8. Tăng size lên 1.

### remove_song
Ý tưởng: Tìm node có mã cần xóa rồi nối lại danh sách.
Các bước:
1. Chuẩn hóa mã bài.
2. Tạo current = self.head.
3. Tạo previous = None.
4. Duyệt danh sách để tìm mã bài.
5. Nếu không tìm thấy, trả về thông báo.
6. Nếu node cần xóa là đầu, cập nhật head.
7. Nếu không phải đầu, cho previous.next trỏ đến current.next.
8. Nếu node cần xóa là cuối, cập nhật tail = previous.
9. Giảm size đi 1.
10. Trả về thông báo thành công.

## 4. Big-O thời gian (n là số bài đang chờ)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(n) | Phải duyệt để kiểm tra mã trùng |
| `play_next` | O(1) | Chỉ cập nhật head |
| `remove_song` | O(n) | Có thể phải duyệt toàn bộ danh sách |
| `to_lines` | O(n) | Phải duyệt tất cả node |

# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `str` (chuỗi thời điểm dạng `"HH:MM"`) | `int` từ `0` đến `23` (vd: `"20:15"` -> `20`) | Bẫy 1 (`" 09:05 "`): `9`; Bẫy 2 (sai định dạng / ngoài khoảng): `None` |
| `count_by_hour(times)` | `list[str]` (hoặc iterable chuỗi thời điểm) | Tuple `(counts, invalid_count)` với `counts` là list 24 `int`, `invalid_count` là `int` | Bẫy 1: +1 vào giờ đó; Bẫy 2: tăng `invalid_count`; Bẫy 5 (rỗng/toàn lỗi): list toàn `0`, `invalid_count` bằng số dòng lỗi |
| `peak_hour_message(times)` | `list[str]` | `str` thông báo giờ cao điểm, số đơn và số dòng lỗi | Bẫy 3 (bằng nhau): chọn giờ sớm hơn; Bẫy 4 (giờ 1 chữ số): định dạng `00:00 - 00:59`, `08:00 - 08:59`; Bẫy 5: `"Chưa có đơn hàng hợp lệ. Bỏ qua <k> dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử
- Trong ngày chỉ có 24 giờ tròn (`0` đến `23`), mỗi đơn chỉ cần biết rơi vào giờ nào để cộng dồn số lượng, không cần giữ từng đơn hay phút/giây riêng lẻ.
- Vì vậy mảng 24 ô lưu sẵn tổng số đơn theo từng giờ đã đủ để tìm khung giờ cao điểm mà không cần lưu cả danh sách đơn.

| Giờ | Số đơn |
|---|---|
| 20 | 3 |
| *(Các giờ còn lại trên danh sách mẫu có số đơn tương ứng, ô không có đơn là 0)* | |

## 3. Các bước kiểm tra trong parse_hour
1. Xóa khoảng trắng hai đầu bằng `strip()`.
2. Kiểm tra chuỗi có đúng độ dài `5` và ký tự thứ 3 (`index 2`) là `":"`.
3. Tách phần giờ (`[:2]`) và phút (`[3:]`), kiểm tra cả hai đều chỉ gồm chữ số (`isdigit()`).
4. Ép kiểu `int()` và kiểm tra `0 <= hour <= 23` cùng `0 <= minute <= 59`.
- Phải kiểm tra độ dài và dấu `":"` trước khi gọi `int()` để tránh lỗi `ValueError` hoặc cắt sai vị trí khi gặp chuỗi rỗng, thiếu số 0 đầu (như `"9:05"`), hoặc chứa chữ cái/ký tự lạ.

## 4. Mã giả của peak_hour_message
```text
hàm peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    best_hour = -1
    best_count = 0

    for hour từ 0 đến 23:
        # Chỉ lấy '>' nghiêm ngặt để khi bằng nhau thì giữ giờ sớm hơn
        if counts[hour] > best_count:
            best_count = counts[hour]
            best_hour = hour

    if best_count == 0:
        trả về "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    trả về "Giờ cao điểm: " + format_2so(best_hour) + ":00 - " + format_2so(best_hour) + ":59 (" + best_count + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."
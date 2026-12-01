"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    if not isinstance(text, str):
        return None
    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None

    hour_part = cleaned[:2]
    minute_part = cleaned[3:]
    if not (hour_part.isdigit() and minute_part.isdigit()):
        return None

    hour = int(hour_part)
    minute = int(minute_part)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0

    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    best_hour = -1
    best_count = 0

    for hour in range(24):
        if counts[hour] > best_count:
            best_count = counts[hour]
            best_hour = hour

    if best_hour == -1 or best_count == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    start_label = f"{best_hour:02d}:00"
    end_label = f"{best_hour:02d}:59"
    return (
        f"Giờ cao điểm: {start_label} - {end_label} ({best_count} đơn). "
        f"Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
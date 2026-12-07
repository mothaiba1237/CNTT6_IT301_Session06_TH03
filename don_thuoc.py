import re

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Trả về bản sao danh sách đơn mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Định dạng số tiền theo kiểu Việt Nam."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái MOI vào cuối danh sách."""
    code = code.strip().upper()

    if re.fullmatch(r"PC[0-9]{4}", code) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    amount_text = amount_text.strip()

    if not amount_text.isdigit() or int(amount_text) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [code, "MOI", int(amount_text)]
    orders.append(order)
    return order


def cancel_order(orders, code):
    """Hủy tất cả đơn đang MOI có mã tương ứng."""
    code = code.strip().upper()
    count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return count


def compact(orders):
    """Dồn đơn MOI lên đầu, HUY về cuối bằng một lượt duyệt."""
    write = 0
    assignments = 0

    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if read != write:
                # Đổi chỗ đơn MOI với đơn HUY đang nằm ở vị trí ghi.
                temp = orders[write]
                orders[write] = orders[read]
                orders[read] = temp
                assignments += 2

            write += 1

    return write, assignments


def drop_cancelled(orders):
    """Bỏ đơn HUY tại chỗ bằng cách dồn và cắt đuôi một lần."""
    write = 0

    for read in range(len(orders)):
        if orders[read][1] != "HUY":
            if write != read:
                orders[write] = orders[read]
            write += 1

    removed = len(orders) - write
    del orders[write:]

    return removed


def merge_duplicates(orders):
    """Gộp các đơn trùng mã đứng liền nhau, giữ đơn đầu mỗi nhóm."""
    if len(orders) == 0:
        return 0

    write = 1

    for read in range(1, len(orders)):
        if orders[read][0] != orders[write - 1][0]:
            if write != read:
                orders[write] = orders[read]
            write += 1

    removed = len(orders) - write
    del orders[write:]

    return removed


def reverse_in_place(orders):
    """Đảo thứ tự danh sách tại chỗ bằng hai chỉ số."""
    left = 0
    right = len(orders) - 1

    while left < right:
        temp = orders[left]
        orders[left] = orders[right]
        orders[right] = temp

        left += 1
        right -= 1

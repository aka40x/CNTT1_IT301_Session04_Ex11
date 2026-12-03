"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""

# Tóm tắt phân tích (bản đầy đủ ở PHAN_TICH.md):
# - digits_value: đệ quy bỏ chữ số cuối, O(d^2) do cắt chuỗi.
# - parse_amount: strip -> bỏ "đ" -> kiểm tra nhóm -> đọc chữ số.
# - total_amounts: đệ quy xử lý dòng đầu + phần còn lại, O(n^2 + n*d^2).


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    # Chuỗi rỗng hoặc chữ số cuối là ký tự lạ: không hợp lệ
    if digits == "" or digits[-1] not in DIGITS:
        return None
    last_value = DIGITS.index(digits[-1])
    # Cơ sở: còn đúng một chữ số
    if len(digits) == 1:
        return last_value
    head_value = digits_value(digits[:-1])
    if head_value is None:  # phần đầu sai thì truyền None lên
        return None
    # Phần ghép: giá trị phần đầu * 10 + chữ số cuối
    return head_value * 10 + last_value


def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    cleaned = text.strip()
    if cleaned.endswith("đ"):
        cleaned = cleaned[:-1].rstrip()
    groups = cleaned.split(".")
    if len(groups) > 1:
        # Nhóm đầu 1-3 chữ số, mỗi nhóm sau đúng 3 chữ số
        if not 1 <= len(groups[0]) <= 3:
            return None
        for group in groups[1:]:
            if len(group) != 3:
                return None
    # digits_value từ chối chuỗi rỗng và ký tự lạ
    return digits_value("".join(groups))


def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    # Cơ sở: không còn dòng nào
    if not texts:
        return 0, 0
    amount = parse_amount(texts[0])
    rest_total, rest_invalid = total_amounts(texts[1:])
    # Phần ghép: cộng dòng đầu vào kết quả của các dòng còn lại
    if amount is None:
        return rest_total, rest_invalid + 1
    return rest_total + amount, rest_invalid


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
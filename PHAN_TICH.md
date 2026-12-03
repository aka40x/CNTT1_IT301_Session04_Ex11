# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `digits_value` | `digits: str` | `int`, ví dụ `"007"` → `7` | Chuỗi rỗng hoặc có ký tự khác chữ số → `None` |
| `parse_amount` | `text: str` | `int`, ví dụ `" 20.000 đ "` → `20000`; `"0"` → `0` | Bẫy 1: `"đ"` → `None`. Bẫy 2: nhóm sai → `None`. Bẫy 3: ký tự lạ → `None`. Bẫy 4: `""` → `None` |
| `total_amounts` | `texts: list[str]` | `tuple[int, int]`: (tổng hợp lệ, số dòng sai) | Bẫy 5: dòng sai không được cộng, chỉ tăng bộ đếm; `[]` → `(0, 0)` |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi | digits_value | total_amounts |
|---|---|---|
| Cơ sở | Chuỗi còn 1 chữ số → vị trí của nó trong `DIGITS`. Chuỗi rỗng hoặc chữ số cuối là ký tự lạ → `None` | List rỗng → `(0, 0)` |
| Phần ghép | `digits_value(digits[:-1]) * 10 + giá trị chữ số cuối`; nếu kết quả nhỏ là `None` thì trả `None` | Lấy kết quả của `texts[1:]`, rồi cộng số tiền dòng đầu, hoặc tăng số dòng sai |
| Tiến về cơ sở | Mỗi lần gọi chuỗi ngắn đi 1 ký tự | Mỗi lần gọi list ngắn đi 1 phần tử |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào

Đi xuống:

1. `digits_value("305")`: chữ số cuối là 5, gọi `digits_value("30")`
2. `digits_value("30")`: chữ số cuối là 0, gọi `digits_value("3")`
3. `digits_value("3")`: cơ sở, trả về `3`

Quay lên:

- `"30"` trả về `3 * 10 + 0 = 30`
- `"305"` trả về `30 * 10 + 5 = 305`

Truyền `None`: mỗi tầng kiểm tra chữ số cuối của mình trước. Gặp ký tự lạ thì tầng đó trả `None` ngay và không gọi tiếp. Tầng trên thấy `head_value is None` thì cũng trả `None`, cứ thế đến tầng đầu tiên.

Ví dụ `"3a5"`: `"3a5"` gọi `"3a"`; `"3a"` thấy `a` nên trả `None`; `"3a5"` nhận `None` và trả `None`.

## 4. Các bước của parse_amount

1. Bỏ khoảng trắng hai đầu.
2. Nếu cuối chuỗi là `đ` thì bỏ `đ`, rồi bỏ khoảng trắng đứng trước nó.
3. Tách theo dấu chấm. Nếu có từ 2 nhóm trở lên: nhóm đầu dài 1 đến 3, mỗi nhóm sau dài đúng 3.
4. Ghép các nhóm và đọc giá trị bằng `digits_value`.

Thứ tự bắt buộc:

- Bước 1 trước bước 2: với `" 20.000 đ "`, nếu chưa bỏ khoảng trắng thì ký tự cuối không phải `đ`.
- Bước 2 trước bước 3: nếu còn `đ`, nhóm cuối bị tính dư độ dài.
- Bước 3 trước bước 4: ghép nhóm làm mất vị trí dấu chấm, `"1.23.456"` sẽ thành `"123456"` và bị nhận nhầm.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

- Bỏ chữ số cuối: `giá trị(đầu) * 10 + chữ số cuối`. Hệ số luôn là 10, không cần biết độ dài.
- Bỏ chữ số đầu: `chữ số đầu * 10^(d-1) + giá trị(phần còn lại)`. Cần biết thêm số chữ số d (độ dài phần còn lại) để tính đúng hàng. Ví dụ `"305"` = `3 * 100 + giá trị("05")`.

## 6. Bộ dữ liệu thử

| Đầu vào | Bẫy | Mong đợi (tính tay) | Chạy thật |
|---|---|---|---|
| `parse_amount(" 20.000 đ ")` | 1 | `20000` | `20000` |
| `parse_amount("đ")` | 1 | `None` | `None` |
| `parse_amount("1.23.456")` | 2 | `None` | `None` |
| `parse_amount("1234.567")` | 2 | `None` | `None` |
| `parse_amount("1..000")` | 2 | `None` | `None` |
| `parse_amount("5,000")` | 3 | `None` | `None` |
| `parse_amount("-5.000")` | 3 | `None` | `None` |
| `parse_amount("")` | 4 | `None` | `None` |
| `parse_amount("0")` | 4 | `0` | `0` |
| `total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"])` | 5 | `(1205500, 1)` | `(1205500, 1)` |
| `total_amounts([])` | 5 | `(0, 0)` | `(0, 0)` |

## 7. Độ phức tạp

- `digits_value`: có d lời gọi, mỗi lời gọi cắt chuỗi `digits[:-1]` tốn O(d), tổng **O(d²)**. Coi phép tính số nguyên là O(1).
- `total_amounts`: có n lời gọi. Cắt list `texts[1:]` tốn tổng O(n²), đọc mỗi dòng tốn O(d²), tổng **O(n² + n·d²)**. Ở đây d là độ dài tối đa của một dòng.
- Giới hạn: Python mặc định chỉ cho đệ quy sâu khoảng 1000 tầng, nên danh sách gần 1000 dòng sẽ gây `RecursionError`. Yêu cầu đề (vài chục thành viên) nằm trong giới hạn.
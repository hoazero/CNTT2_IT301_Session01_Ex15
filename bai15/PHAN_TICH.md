
# PHẢN BIỆN MÃ DO AI VIẾT: BÁO CÁO KHÁCH HÀNG THÂN THIẾT

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 2 | `(["KH03", "kh03 "], 2)` | `["KH03"]` | `[]` | Sai | `["KH03"]` / `["KH03"]` |
| 3 | `(["KH01", " KH01 ", "kh01"], 3)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 4 | `(["KH09", "KH02", "KH09", "KH02"], 1)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` |
| 5 | `(["KH04", "KH02", "KH04", "KH03", "KH02", "KH04"], 3)` | `["KH04"]` | `["KH04"]` | Đúng | `["KH04"]` / `["KH04"]` |
| 6 | `(["KH01", "KH02", "KH03"], 2)` | `[]` | `[]` | Đúng | `[]` / `[]` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1. Sai điều kiện ngưỡng | Bộ 1 | `buyers.count(b) > min_orders` | Sử dụng `>` thay vì `>=`, khiến khách có đúng số đơn tối thiểu bị loại. |
| 2. Không chuẩn hóa mã khách | Bộ 2 | `buyers.count(b)` | Không chuyển mã về chữ hoa và loại bỏ khoảng trắng nên cùng một khách bị coi là hai khách khác nhau. |
| 3. Không sắp xếp kết quả | Bộ 4 | `result.append(b)` và `return result` | Kết quả được thêm theo thứ tự xuất hiện trong danh sách đơn, không theo thứ tự tăng dần của mã khách. |

### Chạy tay lỗi 1

Dữ liệu:

```python
buyers = ["KH01", "KH01"]
min_orders = 2
```

| Lần duyệt | b | buyers.count(b) | Điều kiện `> 2` | Kết quả |
|---|---|---|---|---|
| 1 | KH01 | 2 | False | `[]` |
| 2 | KH01 | 2 | False | `[]` |

Kết quả AI: `[]`.

Kết quả đúng: `["KH01"]`.

Nguyên nhân: Khách có đúng 2 đơn vẫn phải được nhận quà. Vì vậy cần sử dụng `>=` thay cho `>`.

### Chạy tay lỗi 2

Dữ liệu:

```python
buyers = ["KH03", "kh03 "]
min_orders = 2
```

| Lần duyệt | b | buyers.count(b) | Điều kiện `> 2` | Kết quả |
|---|---|---|---|---|
| 1 | KH03 | 1 | False | `[]` |
| 2 | kh03 | 1 | False | `[]` |

Kết quả AI: `[]`.

Kết quả đúng: `["KH03"]`.

Nguyên nhân: `"KH03"` và `"kh03 "` phải được chuẩn hóa thành cùng một mã `"KH03"` trước khi đếm.

### Chạy tay lỗi 3

Dữ liệu:

```python
buyers = ["KH09", "KH02", "KH09", "KH02"]
min_orders = 1
```

| Lần duyệt | b | Số lần xuất hiện | Kết quả |
|---|---|---|---|
| 1 | KH09 | 2 | `["KH09"]` |
| 2 | KH02 | 2 | `["KH09", "KH02"]` |
| 3 | KH09 | 2 | Không thay đổi |
| 4 | KH02 | 2 | Không thay đổi |

Kết quả AI: `["KH09", "KH02"]`.

Kết quả đúng: `["KH02", "KH09"]`.

Nguyên nhân: Chương trình chưa thực hiện sắp xếp danh sách kết quả.

Cách sửa: Sử dụng `result.sort()` trước khi trả về.

## 3. Độ phức tạp thật của mã AI

### Số lần so sánh của count() với n đơn của n khách khác nhau

Mỗi lần gọi `count()` phải duyệt toàn bộ danh sách gồm n phần tử.

Có n lần gọi `count()`, mỗi lần thực hiện n lượt kiểm tra.

Tổng số lượt kiểm tra:

\[
n \times n = n^2
\]

Vậy số lượt kiểm tra của `count()` là n².

### Số lần so sánh của `in result`

Trong trường hợp xấu nhất, tất cả mã khách đều khác nhau và đều được thêm vào kết quả.

Tổng số phép so sánh tối đa:

\[
0+1+2+\dots+(n-1)
=\frac{n(n-1)}{2}
\]

### Kết luận

- Big-O thời gian: O(n²).
- Bộ nhớ phụ: O(n), vì danh sách result có thể chứa tối đa n phần tử.

### Thời gian đo với 50.000 đơn

- Số đơn: 50.000.
- Số khách khác nhau: 25.000.
- Mỗi khách có 2 đơn.
- min_orders = 2.
- Thời gian chạy mã AI ban đầu: ........ giây.
- Thời gian chạy hàm 1 sau sửa: ........ giây.
- Thời gian chạy hàm 2: ........ giây.
- Phiên bản Python: ........
- Máy tính: ........ (CPU, RAM).

Lưu ý: Điền thời gian sau khi chạy thực tế trên máy tính, không sử dụng số liệu ước lượng.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Giữ | Cách duyệt từng đơn đơn giản và dễ hiểu. |
| `buyers.count(b) > min_orders` | Sửa | Chuẩn hóa dữ liệu trước khi đếm và đổi `>` thành `>=`. |
| `b not in result` và `append` | Giữ | Giúp tránh thêm một mã khách nhiều lần. |
| Giá trị trả về `result` | Sửa | Cần sắp xếp tăng dần trước khi trả về. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Không đúng vì `count()` và `in result` đều có thể duyệt tuyến tính. |

## 5. Giải pháp thứ hai

### Ý tưởng

Không sử dụng `count()` nhiều lần, thay vào đó:

1. Chuẩn hóa tất cả mã khách bằng `strip().upper()`.
2. Sắp xếp danh sách mã khách.
3. Duyệt danh sách đã sắp xếp.
4. Đếm các mã giống nhau nằm liên tiếp.
5. Nếu số lần xuất hiện lớn hơn hoặc bằng `min_orders`, thêm mã vào kết quả.

### Mã giả

```text
FUNCTION loyal_customers_fast(buyers, min_orders)

    normalized = chuẩn hóa từng mã khách
    SORT normalized

    result = []
    i = 0

    WHILE i < độ dài normalized

        j = i + 1

        WHILE j < độ dài normalized
              AND normalized[j] == normalized[i]
            j = j + 1

        IF j - i >= min_orders
            thêm normalized[i] vào result

        i = j

    RETURN result
```

### So sánh hai giải pháp

| Tiêu chí | Mã AI đã sửa (hàm 1) | Giải pháp thứ hai (hàm 2) |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | ........ giây | ........ giây |
| Dễ đọc | Dễ đọc, dễ hiểu | Cần hiểu cách sắp xếp và hai chỉ số |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp 100 đơn, không phù hợp dữ liệu lớn | Phù hợp cả 100 và 50.000 đơn |

### Giải pháp chọn cho báo cáo quý và lý do

Em chọn `loyal_customers_fast` để sử dụng cho báo cáo quý.

Lý do:

- Có độ phức tạp thời gian O(n log n), nhanh hơn O(n²).
- Phù hợp với dữ liệu lớn lên tới 50.000 đơn.
- Đảm bảo chuẩn hóa mã khách, đếm đúng số đơn và sắp xếp kết quả.
- Không sử dụng `set`, `dict` hoặc `collections`.
- Không làm thay đổi danh sách dữ liệu đầu vào.

**Kết luận:** Mã do AI sinh không nên được sử dụng ngay dù các bài kiểm tra ban đầu đều đạt. Người duyệt cần tự xây dựng dữ liệu kiểm thử, phân tích độ phức tạp, sửa lỗi và kiểm chứng lại trước khi đưa vào sử dụng thực tế.

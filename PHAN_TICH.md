# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `["KH01","KH01","KH02"]`, 2 (khách có đúng 2 đơn) | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` – đúng |
| 2 | `["KH05","kh05"," KH05"]`, 2 (cùng khách, viết khác nhau) | `["KH05"]` | `[]` | Sai | `["KH05"]` / `["KH05"]` – đúng |
| 3 | `["kh05","kh05","kh05"]`, 2 (toàn chữ thường) | `["KH05"]` | `["kh05"]` | Sai | `["KH05"]` / `["KH05"]` – đúng |
| 4 | `["KH09","KH02","KH09","KH02","KH09","KH02"]`, 2 (KH09 đặt trước KH02) | `["KH02","KH09"]` | `["KH09","KH02"]` | Sai | `["KH02","KH09"]` / `["KH02","KH09"]` – đúng |
| 5 | `["KH03","KH01","kh03 ","KH02"," kh01","KH03"]`, 2 (ví dụ trong đề, trộn mọi lỗi) | `["KH01","KH03"]` | `[]` | Sai | `["KH01","KH03"]` / `["KH01","KH03"]` – đúng |
| 6 | `["KH02","KH01"]`, 1 (ngưỡng 1, mã đảo thứ tự) | `["KH01","KH02"]` | `[]` | Sai | `["KH01","KH02"]` / `["KH01","KH02"]` – đúng |
| 7 | `["KH01","KH02","KH01","KH03","KH01"]`, 2 (dữ liệu "đẹp" của AI) | `["KH01"]` | `["KH01"]` | Đúng | `["KH01"]` / `["KH01"]` – đúng |

Ngoài ra: cả hai hàm sau khi sửa đều giữ nguyên list đầu vào (đã kiểm tra `buyers` không đổi sau khi gọi), và so khớp hai hàm trên 2.000 bộ dữ liệu ngẫu nhiên đều cho cùng kết quả. `python kiem_tra.py` vẫn đạt 3/3.

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1. Sai ngưỡng | Bộ 1 (và bộ 6) | `if buyers.count(b) > min_orders and ...` | Đề yêu cầu "từ `min_orders` đơn **trở lên**" (≥) nhưng mã dùng `>`, nên khách có đúng `min_orders` đơn bị bỏ sót. |
| 2. Không chuẩn hóa mã khách | Bộ 2, bộ 3 (và bộ 5) | `for b in buyers:` / `buyers.count(b)` / `result.append(b)` | Mã dùng nguyên chuỗi gốc. `"kh05"`, `" KH05"`, `"KH05"` bị coi là 3 khách khác nhau, mỗi khách chỉ có 1 đơn nên không đủ ngưỡng. Nếu đủ ngưỡng thì mã trả về dạng chưa chuẩn hóa (`"kh05"`). |
| 3. Không sắp xếp kết quả | Bộ 4 | `return result` (không có bước sắp xếp) | `result` được thêm theo thứ tự xuất hiện đầu tiên trong `buyers`, trong khi đề yêu cầu tăng dần theo mã. |

### Chạy tay lỗi 1

Dữ liệu nhỏ nhất: `buyers = ["KH01","KH01","KH02"]`, `min_orders = 2`, `result = []`.

| Vòng | b | `buyers.count(b)` | `count > 2`? | Thêm vào result? | result |
|---|---|---|---|---|---|
| 1 | KH01 | 2 | 2 > 2 → Sai | Không | `[]` |
| 2 | KH01 | 2 | 2 > 2 → Sai | Không | `[]` |
| 3 | KH02 | 1 | 1 > 2 → Sai | Không | `[]` |

Trả về `[]`, đúng ra phải là `["KH01"]` vì KH01 có đúng 2 đơn. Sửa thành `>=`: vòng 1 có 2 >= 2 → Đúng, thêm KH01.

### Chạy tay lỗi 2

Dữ liệu nhỏ nhất: `buyers = ["KH05","kh05"," KH05"]`, `min_orders = 2`.

| Vòng | b | `buyers.count(b)` | Lý do | `count > 2`? | result |
|---|---|---|---|---|---|
| 1 | "KH05" | 1 | Chỉ khớp chính nó, `"kh05"` và `" KH05"` là chuỗi khác | Sai | `[]` |
| 2 | "kh05" | 1 | như trên | Sai | `[]` |
| 3 | " KH05" | 1 | như trên | Sai | `[]` |

Trả về `[]`, đúng ra là `["KH05"]` (3 đơn của cùng một khách). Sau khi sửa: `clean = ["KH05","KH05","KH05"]`, `clean.count("KH05") = 3 >= 2` → thêm `"KH05"`.
(Bộ 3 cùng nguyên nhân: `["kh05","kh05","kh05"]` đủ ngưỡng nên mã AI trả về `["kh05"]`, sai dạng chuẩn hóa.)

### Chạy tay lỗi 3

Dữ liệu: `buyers = ["KH09","KH02","KH09","KH02","KH09","KH02"]`, `min_orders = 2` (mỗi khách có 3 đơn nên `3 > 2` đúng).

| Vòng | b | `count(b)` | `b not in result`? | result sau vòng |
|---|---|---|---|---|
| 1 | KH09 | 3 | Đúng | `["KH09"]` |
| 2 | KH02 | 3 | Đúng | `["KH09","KH02"]` |
| 3 | KH09 | 3 | Sai (đã có) | không đổi |
| 4 | KH02 | 3 | Sai (đã có) | không đổi |
| 5 | KH09 | 3 | Sai (đã có) | không đổi |
| 6 | KH02 | 3 | Sai (đã có) | không đổi |

Trả về `["KH09","KH02"]`, đúng ra là `["KH02","KH09"]`. Sửa bằng `result.sort()` trước khi trả về.

## 3. Độ phức tạp thật của mã AI

Gọi n là số đơn. Xét n đơn của n khách khác nhau (mỗi khách 1 đơn):

Số lần so sánh của `count()`: `list.count(x)` không dừng sớm, luôn duyệt hết cả n phần tử để so sánh với x, tức n phép so sánh mỗi lần gọi. Vòng `for` gọi n lần nên tổng là n × n = **n²**. (Với 50.000 đơn của 25.000 khách, mỗi khách 2 đơn: 50.000 × 50.000 = 2,5 × 10⁹ phép so sánh.)

Số lần so sánh của `in result`: `b not in result` duyệt tuyến tính trong `result`. Trường hợp xấu nhất là mọi khách đều đủ ngưỡng (ví dụ `min_orders = 0` hoặc dùng `>=` với ngưỡng 1): khi xét khách thứ k, `result` có k−1 phần tử và không có b, nên mất k−1 so sánh. Tổng 0 + 1 + … + (n−1) = **n(n−1)/2 ≈ n²/2**.

Tổng cộng khoảng 1,5·n² phép so sánh, nên:

Big-O thời gian: **O(n²)** (không phải O(n) như AI nói); bộ nhớ phụ: **O(n)** trong trường hợp xấu nhất (list `result` có thể chứa tới n mã khách khác nhau; không phải O(1)). Mã đã sửa dùng thêm list `clean` nên bộ nhớ phụ cũng O(n).

Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn, xáo trộn thứ tự):

| Hàm | Thời gian |
|---|---|
| Mã AI gốc (ngưỡng 1) | ≈ 35,2 giây |
| Mã AI đã sửa (`count()`, ngưỡng 2) | ≈ 35,1 giây |
| Giải pháp thứ hai (sắp xếp + quét) | ≈ 0,02 giây |

Thời gian đo với 50.000 đơn: mã AI ≈ 35,2 giây (Python 3.12.3, Intel Xeon 2,1 GHz, 1 nhân, Linux). *Đây là số đo trên máy chạy thử; khi nộp hãy chạy lại trên máy của bạn rồi sửa số cho khớp.*

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Giữ cấu trúc duyệt từng đơn, nhưng duyệt trên danh sách `clean` đã chuẩn hóa (`strip().upper()`) chứ không phải `buyers` gốc, để mã viết khác nhau được tính là cùng một khách. |
| `buyers.count(b) > min_orders` | Sửa | Giữ cách đếm bằng `count()` theo yêu cầu, nhưng đổi `>` thành `>=` và đếm trên `clean`. |
| `b not in result` và `append` | Giữ | Đây là cách tránh thêm trùng một khách, đúng và dễ hiểu. (Chậm với dữ liệu lớn, đã nêu ở mục 3, nhưng đúng về kết quả.) |
| Giá trị trả về `result` | Sửa | Thêm `result.sort()` trước khi trả về để kết quả tăng dần theo mã, như đề yêu cầu. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai: `count()` bản thân là O(n) và được gọi n lần nên thời gian O(n²); `result` có thể lớn tới n nên bộ nhớ phụ O(n). Thay bằng lời giải thích đúng trong chú thích và mục 3. |

## 5. Giải pháp thứ hai

Ý tưởng: chuẩn hóa tất cả mã, **sắp xếp** danh sách để các đơn của cùng một khách đứng cạnh nhau thành một nhóm liên tiếp. Sau đó quét một lượt: với mỗi nhóm, độ dài nhóm chính là số đơn của khách đó; nếu độ dài >= `min_orders` thì thêm mã vào kết quả. Kết quả tự động tăng dần vì danh sách đã sắp xếp, nên không cần sắp xếp lại. Không cần `set`, `dict`, `collections`.

Mã giả:

```
clean = sắp xếp tăng dần các mã sau khi strip() và upper()   # list mới
result = []
i = 0
trong khi i < độ dài clean:
    j = i
    trong khi j < độ dài clean và clean[j] == clean[i]:
        j = j + 1                      # đi hết nhóm mã giống nhau
    nếu (j - i) >= min_orders:         # nhóm dài = số đơn của khách
        thêm clean[i] vào result
    i = j                              # sang nhóm tiếp theo
trả về result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) (do sắp xếp; vòng quét chỉ O(n)) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) (list `clean` đã sắp xếp) |
| Thời gian đo với 50.000 đơn | ≈ 35,1 giây | ≈ 0,02 giây (nhanh hơn khoảng 1.500 lần) |
| Dễ đọc | Dễ đọc hơn: ý nghĩa "đếm rồi thêm nếu đủ" rất trực tiếp, mã ngắn | Hơi khó hơn: cần hiểu ý tưởng "sắp xếp rồi đếm nhóm liên tiếp" và hai chỉ số i, j |
| Phù hợp với 100 đơn / 50.000 đơn | 100 đơn: rất phù hợp (chỉ cỡ 10⁴ phép so sánh, tức thì, đơn giản). 50.000 đơn: không phù hợp (hơn 30 giây). | 100 đơn: dùng được nhưng phức tạp hơn mức cần thiết. 50.000 đơn: rất phù hợp (hàng chục mili giây). |

Giải pháp chọn cho báo cáo quý và lý do: chọn **giải pháp thứ hai (`loyal_customers_fast`)**. Gian hàng lớn có tới 50.000 đơn mỗi quý, mã dùng `count()` mất khoảng 35 giây còn giải pháp thứ hai chỉ khoảng 0,02 giây trong khi cho kết quả giống hệt (đã so khớp trên 2.000 bộ ngẫu nhiên và 7 bộ dữ liệu thử). Độ khó đọc tăng không đáng kể. Với gian hàng nhỏ (cỡ 100 đơn) hai hàm đều đủ nhanh, có thể dùng hàm `count()` cho đơn giản, nhưng dùng một hàm chung cho mọi quy mô sẽ an toàn hơn.

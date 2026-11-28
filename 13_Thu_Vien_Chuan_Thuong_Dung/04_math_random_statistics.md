# 📐 BÀI 04: TOÁN HỌC, NGẪU NHIÊN VÀ THỐNG KÊ (MATH, RANDOM, STATISTICS, DECIMAL)

> **Góc nhìn người học**: Bạn hãy mở Python lên và gõ thử phép tính: `0.1 + 0.2`. Kết quả màn hình in ra là gì? `0.30000000000000004`! Và `0.1 + 0.2 == 0.3` lại trả về `False`! Tại sao chiếc máy tính hiện đại trị giá cả chục triệu đồng lại tính sai một bài toán lớp 1 như vậy? Đó không phải là lỗi của riêng Python, mà là cách **mọi máy tính trên hành tinh này lưu trữ số thực dưới dạng nhị phân theo chuẩn IEEE-754**! Hiểu được bài học này, bạn sẽ biết cách tính tiền không bao giờ bị lệch một xu với `decimal`, tạo số ngẫu nhiên an toàn cho ngân hàng với `secrets`, và tính toán thống kê khoa học với `statistics`!

---

## 1. Khái Niệm Là Gì & Tại Sao Đời Thực Cần Các Thư Viện Này?

Trong các ứng dụng thực tế:
1. **Ứng dụng Tài chính / Ngân hàng / Thương mại điện tử**: Sai số dù chỉ `0.0000000000000001` đồng nếu nhân với 10 triệu giao dịch sẽ làm thất thoát hàng tỷ đồng. Do đó không bao giờ được dùng kiểu `float` thông thường để tính tiền, mà phải dùng **`Decimal`**!
2. **Bảo mật và Tạo Token**: Hàm `random.randint()` rất tốt cho game tung xúc xắc, nhưng thuật toán sinh số giả ngẫu nhiên Mersenne Twister có thể bị tin tặc đoán trước chuỗi tiếp theo. Với mật khẩu, mã OTP, token khôi phục tài khoản, bạn bắt buộc phải dùng **`secrets`**!
3. **Phân tích số liệu**: Tính điểm trung bình (`mean`), điểm trung vị (`median`), mốt xuất hiện nhiều nhất (`mode`), và độ lệch chuẩn (`stdev`) để đánh giá độ phân tán của điểm thi bằng thư viện chuẩn **`statistics`**.

---

## 2. Bảng Tóm Tắt & Cú Pháp Cốt Lõi

| Thư viện | Hàm tiêu biểu | Ý nghĩa sử dụng | Lưu ý quan trọng |
| :--- | :--- | :--- | :--- |
| `math` | `math.sqrt(x)`, `math.pow(x, y)` | Căn bậc 2, lũy thừa | Trả về kiểu số thực `float` |
| `math` | `math.ceil(x)` / `math.floor(x)` | Làm tròn LÊN / Làm tròn XUỐNG | `ceil(7.2) = 8`, `floor(7.8) = 7` |
| `math` | `math.gcd(a, b)` | Tìm ước số chung lớn nhất | Dùng rút gọn phân số |
| `math` | `math.isclose(a, b)` | So sánh bằng nhau cho số thực `float` | Tránh bẫy `0.1 + 0.2 == 0.3` |
| `random` | `random.randint(a, b)` | Sinh số nguyên ngẫu nhiên trong đoạn `[a, b]` | Bao gồm cả hai đầu `a` và `b` |
| `random` | `random.choice(ds)` | Bốc ngẫu nhiên 1 phần tử từ danh sách | Cực tiện cho mini game bốc thăm |
| `random` | `random.shuffle(ds)` | Trộn xáo xào danh sách tại chỗ | Sửa trực tiếp trên danh sách gốc |
| `random` | `random.seed(k)` | Cố định hạt giống ngẫu nhiên | Giúp kết quả tái lập được khi viết Unit test |
| `secrets` | `secrets.token_hex(n)` | Sinh chuỗi ngẫu nhiên bảo mật cao | Dùng tạo API Key, Token xác thực |
| `decimal` | `Decimal('0.1')` | Số thập phân chính xác tuyệt đối | **Bắt buộc truyền dạng chuỗi `'0.1'`**, không truyền float `0.1` |
| `fractions` | `Fraction(1, 3)` | Phân số chính xác (Tử số, Mẫu số) | Hỗ trợ cộng trừ nhân chia phân số |

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi hoàn chỉnh nằm tại `04_math_random_statistics.py`.

### 3.1. Hóa giải bẫy số thực với `decimal.Decimal`
```python
from decimal import Decimal

# Cách sai: Float thông thường
print("0.1 + 0.2 =", 0.1 + 0.2)             # 0.30000000000000004
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3) # False

# Cách đúng 1: Dùng math.isclose khi làm việc với float khoa học
import math
print("math.isclose:", math.isclose(0.1 + 0.2, 0.3)) # True

# Cách đúng 2: Dùng Decimal cho tiền bạc tài chính
tien_a = Decimal('0.1')
tien_b = Decimal('0.2')
tong = tien_a + tien_b
print(f"Decimal: {tong} (== 0.3: {tong == Decimal('0.3')})") # True
```

### 3.2. Bẫy làm tròn kiểu ngân hàng (Banker's Rounding) trong Python
Python mặc định sử dụng quy tắc làm tròn đến **số chẵn gần nhất**:
```python
print(round(0.5)) # 0 (số chẵn gần nhất)
print(round(1.5)) # 2 (số chẵn gần nhất)
print(round(2.5)) # 2 (số chẵn gần nhất)
print(round(3.5)) # 4 (số chẵn gần nhất)
```
Nếu bạn muốn làm tròn kiểu "nửa lên trên" (>= 0.5 thì làm tròn lên như trường học dạy), bạn phải dùng `Decimal` kết hợp cờ `ROUND_HALF_UP`.

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Truyền `float` vào `Decimal(0.1)`
```python
# ❌ LỖI VÔ NGHĨA:
x = Decimal(0.1)
# Kết quả: Decimal('0.1000000000000000055511151231257827021181583404541015625')
# Vì số 0.1 dạng float đã bị sai số sẵn trước khi truyền vào Decimal!

# ✅ CÁCH SỬA CHUẨN: Luôn truyền vào chuỗi string!
x = Decimal('0.1')
```

### ⚠️ Bẫy 2: Dùng `random` để sinh mã OTP gửi cho khách hàng
Hàm `random` sử dụng thuật toán giả ngẫu nhiên có tính chu kỳ. Một kẻ tấn công quan sát được một vài mã OTP trước đó có thể giải mã ra trạng thái hạt giống `seed` và dự đoán chính xác 100% mã OTP kế tiếp! Hãy luôn dùng `secrets.choice()` hoặc `secrets.randbelow()`.

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Tính số lượng xe khách cần thuê
Một công ty tổ chức dã ngoại cho `N` nhân viên. Mỗi chiếc xe khách chở được tối đa 29 người. Hãy viết hàm `tinh_so_xe(so_nguoi: int) -> int` sử dụng thư viện `math` để tính xem công ty phải thuê ít nhất bao nhiêu xe.
Ví dụ: 30 người ➔ cần 2 xe; 58 người ➔ cần 2 xe; 59 người ➔ cần 3 xe.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

```python
import math

def tinh_so_xe(so_nguoi: int) -> int:
    # math.ceil() làm tròn lên số nguyên kế tiếp
    return math.ceil(so_nguoi / 29)

print("30 người :", tinh_so_xe(30))  # 2 xe
print("58 người :", tinh_so_xe(58))  # 2 xe
print("59 người :", tinh_so_xe(59))  # 3 xe
```
</details>

---

### 📝 Bài tập 2: Sinh mã OTP an toàn 6 chữ số
Hãy viết hàm `tao_ma_otp() -> str` sử dụng thư viện chuẩn `secrets` để tạo ra một chuỗi OTP gồm đúng 6 chữ số ngẫu nhiên an toàn tuyệt đối (từ `"000000"` đến `"999999"`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import secrets

def tao_ma_otp() -> str:
    # randbelow(1_000_000) sinh số từ 0 đến 999,999
    so = secrets.randbelow(1_000_000)
    # Định dạng đủ 6 chữ số, nếu thiếu thì đệm số 0 ở đầu
    return f"{so:06d}"

print("Mã OTP an toàn:", tao_ma_otp())
```
</details>

---

### 📝 Bài tập 3: Thống kê điểm thi và lọc điểm ngoại lai (Outliers)
Cho danh sách điểm kiểm tra của một lớp học: `diem = [8, 9, 8.5, 9, 10, 8, 2, 8.5]`.
Sử dụng thư viện `statistics` để:
1. Tính điểm trung bình (`mean`).
2. Tính điểm trung vị (`median`).
3. Tìm điểm số xuất hiện nhiều nhất (`mode`).

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

```python
import statistics

diem = [8, 9, 8.5, 9, 10, 8, 2, 8.5]

tb = statistics.mean(diem)
tv = statistics.median(diem)
mode = statistics.mode(diem)

print(f"Điểm trung bình (Mean)  : {tb:.2f}") # 7.88
print(f"Điểm trung vị (Median) : {tv:.2f}") # 8.50 (điểm chia đôi lớp)
print(f"Điểm phổ biến (Mode)   : {mode}")   # 8 (từ Python 3.8+, mode() luôn trả giá trị xuất hiện đầu tiên khi hòa; dùng statistics.multimode(diem) -> [8, 9, 8.5])
```
</details>


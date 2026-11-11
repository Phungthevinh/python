# 📘 BÀI 02: PHÂN TÍCH BYTECODE VÀ ĐỊNH VỊ NÚT THẮT HIỆU NĂNG VỚI CPROFILE

---

## 💡 1. Bên Dưới Nắp Ca-pô: Python Thực Sự Chạy Như Thế Nào?

Khi bạn nhấn nút chạy một file `.py`, máy tính không hề đọc trực tiếp từng chữ tiếng Anh `def`, `for`, `print` hay `x = a + b` của bạn:
1. **Biên dịch sang Bytecode**: Python dịch code của bạn thành một tập hợp các chỉ thị máy ảo nhị phân gọi là **Bytecode** (lưu đệm trong thư mục `__pycache__/*.pyc`).
2. **Máy ảo Python (Python Virtual Machine - PVM)**: Đóng vai trò như người điều khiển dàn nhạc, đọc từng chỉ thị Bytecode trên một ngăn xếp (Stack) và ra lệnh cho CPU phần cứng thực thi.

> 🧠 **Ẩn dụ đời thực:**
> - Code Python bạn viết giống như một **bản thảo câu chuyện bằng tiếng Việt**.
> - Bytecode giống như **bản nốt nhạc chi tiết từng phím đàn**: Người chơi đàn (máy ảo PVM) chỉ cần nhìn nốt nhạc `Đô - Rê - Mi` là gõ phím ngay mà không cần dịch nghĩa câu chuyện.
> - Module **`dis` (Disassembler)** tích hợp sẵn trong Python chính là chiếc kính lúp giúp bạn nhìn thấy rõ bản nhạc nốt mà máy ảo đang đọc!

---

## 🛠️ 2. Cú Pháp & Cách Đo Đạc Hiệu Năng

### 2.1. Đọc hiểu các chỉ lệnh Bytecode cơ bản trong `dis`
Khi gọi `dis.dis(ham)`, bạn sẽ thấy các chỉ thị quen thuộc:

| Tên chỉ lệnh Bytecode | Ý nghĩa thực thi |
| :--- | :--- |
| **`LOAD_FAST`** | Đẩy một biến cục bộ (Local Variable) lên đỉnh ngăn xếp tính toán |
| **`LOAD_CONST`** | Đẩy một hằng số (như số `2`, chuỗi `"hello"`) lên đỉnh ngăn xếp |
| **`BINARY_OP`** | Thực hiện phép toán nhị phân (cộng, trừ, nhân, chia) trên 2 giá trị đỉnh ngăn xếp |
| **`STORE_FAST`** | Lấy giá trị từ đỉnh ngăn xếp và lưu vào biến cục bộ |
| **`RETURN_VALUE`** | Kết thúc hàm và trả giá trị đỉnh ngăn xếp về cho nơi gọi |

### 2.2. Đo đạc nút thắt hiệu năng với `cProfile` & `pstats`

> [!TIP]
> **Quy tắc vàng của Knuth:** *"Tối ưu hóa sớm là nguồn gốc của mọi tội lỗi. Đừng đoán mò dòng nào chậm, hãy dùng Profiler để bắt bệnh chính xác!"*

Ý nghĩa các cột thông số trong bảng báo cáo `cProfile`:

| Cột | Tên tiếng Anh đầy đủ | Ý nghĩa thực tế |
| :--- | :--- | :--- |
| **`ncalls`** | Number of calls | Số lần hàm được gọi trong suốt chương trình |
| **`tottime`** | Total time | Tổng thời gian thực thi **bên trong hàm đó** (không tính thời gian các hàm con mà nó gọi) |
| **`percall`** | Time per call | Thời gian trung bình cho 1 lần gọi (`tottime / ncalls`) |
| **`cumtime`** | Cumulative time | Tổng thời gian tích lũy (tính cả thời gian chờ các hàm con chạy xong) |
| **`filename:lineno`** | Function location | Tên file và số dòng định nghĩa hàm |

---

## 💻 3. Ví Dụ Chạy Thử Hoàn Chỉnh

Mã nguồn triển khai hoàn chỉnh trong file [02_bytecode_dis_va_cprofile.py](02_bytecode_dis_va_cprofile.py):

```python
import dis
import cProfile
import pstats
import io

# 1. Hàm mẫu mổ xẻ Bytecode
def tinh_bieu_thuc_don_gian(a: int, b: int) -> int:
    x = a * 2
    y = b + 3
    return x + y

# 2. Hai hàm mô phỏng tốc độ khác nhau
def ham_chay_nhanh() -> None:
    _ = [i for i in range(10_000)]

def ham_chay_cham() -> None:
    tong = 0
    for i in range(500_000):
        tong += i

def quy_trinh_tong_hop() -> None:
    ham_chay_nhanh()
    ham_chay_cham()
```

### Chạy file thực thi:
```bash
python 11_Toi_Uu_Hieu_Nang_Va_Bo_Nho/02_bytecode_dis_va_cprofile.py
```

### Kết quả hiển thị thực tế:
```text
======================================================================
📘 BÀI 11_02: PHÂN TÍCH BYTECODE VÀ ĐỊNH VỊ NÚT THẮT VỚI CPROFILE
======================================================================

--- 1. MỔ XẺ MÃ BYTECODE CỦA HÀM (MODULE DIS) ---
--- INPUT ---: Hàm tinh_bieu_thuc_don_gian(a, b)
--- OUTPUT ---: Các chỉ lệnh Bytecode thực tế mà CPython 3.15 thực thi:
  1           0 RESUME                   0

  2           2 LOAD_FAST                0 (a)
              4 LOAD_CONST               1 (2)
              6 BINARY_OP                5 (*)
             10 STORE_FAST               2 (x)

  3          12 LOAD_FAST                1 (b)
             14 LOAD_CONST               2 (3)
             16 BINARY_OP                0 (+)
             20 STORE_FAST               3 (y)

  4          22 LOAD_FAST                2 (x)
             24 LOAD_FAST                3 (y)
             26 BINARY_OP                0 (+)
             30 RETURN_VALUE

--- 2. ĐỊNH VỊ NÚT THẮT CỔ CHAI VỚI CPROFILE & PSTATS ---
--- INPUT ---: Chạy quy_trinh_tong_hop() gồm 1 hàm nhanh và 1 hàm chậm
--- OUTPUT ---: Thống kê 5 lời gọi hàm tốn nhiều thời gian nhất:
         4 function calls in 0.016 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.016    0.016 02_bytecode_dis_va_cprofile.py:41(quy_trinh_tong_hop)
        1    0.015    0.015    0.015    0.015 02_bytecode_dis_va_cprofile.py:34(ham_chay_cham)
        1    0.001    0.001    0.001    0.001 02_bytecode_dis_va_cprofile.py:30(ham_chay_nhanh)
        1    0.000    0.000    0.000    0.000 02_bytecode_dis_va_cprofile.py:31(<listcomp>)


======================================================================
✅ Hoàn tất bài học!
======================================================================
```

Nhìn vào cột `cumtime`, ta thấy ngay lập tức `ham_chay_cham` chiếm tới 0.015s trên tổng số 0.016s của toàn bộ chương trình (hơn 93% thời gian). Nhờ đó, bạn biết chính xác cần tập trung tối ưu hàm nào mà không lãng phí thời gian vào những chỗ không cần thiết!

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Tối ưu hóa sớm (Premature Optimization)
Nhiều người dành hàng giờ viết code loằng ngoằng để tối ưu một đoạn logic chỉ chạy 1 lần khi khởi động app mất 0.001 giây, trong khi bỏ qua một vòng lặp trong database query chạy hàng triệu lần mỗi ngày.  
**Nguyên tắc:** Luôn chạy `cProfile` trước, tìm ra hàm có `tottime` hoặc `cumtime` cao nhất rồi mới bắt tay vào tối ưu!

### ⚠️ Bẫy 2: Nhầm lẫn giữa `tottime` và `cumtime`
- Một hàm điều phối `main()` gọi 10 hàm con khác. Cột `cumtime` của nó rất cao (vì tổng thời gian chờ các con), nhưng `tottime` của nó gần bằng 0 (vì bản thân nó không làm phép tính nặng nào).
- Nếu chỉ nhìn `cumtime`, bạn sẽ tưởng lầm `main()` bị chậm. Hãy nhìn vào cột **`tottime`** để tìm ra chính xác hàm nào đang trực tiếp ngốn CPU nhiều nhất!

### ⚠️ Bẫy 3: Dùng `time.time()` để đo các đoạn code chạy siêu nhanh
Hàm `time.time()` bị ảnh hưởng bởi độ phân giải của đồng hồ hệ điều hành và các tiến trình nền. Để đo một đoạn code cực ngắn (vài micro-giây), hãy dùng module **`timeit`** thay vì `time.time()`.

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Dùng `dis` so sánh tốc độ tạo danh sách giữa `[]` và `list()`
Hãy dùng `dis.dis` để xem Bytecode của hai hàm:
- Hàm 1: `def f1(): return []`
- Hàm 2: `def f2(): return list()`
Giải thích vì sao `[]` luôn chạy nhanh hơn `list()`.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
import dis

def f1(): return []
def f2(): return list()

print("--- Bytecode f1: [] ---")
dis.dis(f1)
# Chỉ gồm: BUILD_LIST 0, RETURN_VALUE

print("\n--- Bytecode f2: list() ---")
dis.dis(f2)
# Gồm: LOAD_GLOBAL (tìm kiếm tên 'list' trong bảng global/builtin), CALL 0, RETURN_VALUE
```
*Giải thích*: Cú pháp `[]` là một chỉ lệnh Bytecode chuyên biệt (`BUILD_LIST`) tạo list ngay tức thì ở cấp C. Còn `list()` là một lời gọi hàm, Python phải mất thêm công đoạn tra cứu tên biến toàn cục `list` trong từ điển `__builtins__` rồi mới gọi hàm, nên chậm hơn đáng kể.
</details>

---

### 📌 Bài tập 2: Đo thời gian chạy của hàm bằng Decorator kết hợp `cProfile`
Hãy viết một Decorator `@profile_ham` để khi gắn lên bất kỳ hàm nào, nó sẽ tự động chạy `cProfile` và in ra bảng thống kê hiệu năng của riêng hàm đó.

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
import cProfile
import pstats
import functools

def profile_ham(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        pr = cProfile.Profile()
        pr.enable()
        ket_qua = func(*args, **kwargs)
        pr.disable()
        ps = pstats.Stats(pr).sort_stats("cumulative")
        print(f"\n📊 BÁO CÁO HIỆU NĂNG CHO HÀM: {func.__name__}")
        ps.print_stats(5)
        return ket_qua
    return wrapper

# Chạy thử:
@profile_ham
def tinh_tong_lon():
    return sum(i * i for i in range(200_000))

tinh_tong_lon()
```
</details>

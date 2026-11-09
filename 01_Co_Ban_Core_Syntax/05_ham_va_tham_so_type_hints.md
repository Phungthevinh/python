# 📘 BÀI 05: HÀM, QUY CHUẨN THAM SỐ (/ VÀ *), ARGS, KWARGS VÀ TYPE HINTS HIỆN ĐẠI

---

## 🎯 Giới Thiệu Trọng Tâm Bài Học
Trong bài này, chúng ta sẽ mổ xẻ tường tận mọi khía cạnh chuyên sâu về Hàm trong Python hiện đại:
1. **Bản chất của Hàm, phân biệt rõ `return` và `print()`**.
2. **Quy chuẩn kiểm soát tham số nâng cao (PEP 570):**
   - Dấu gạch chéo `/`: Tham số chỉ nhận theo vị trí (Positional-only).
   - Dấu hoa thị `*`: Tham số bắt buộc phải đặt tên (Keyword-only).
3. **Đóng gói và giải nén linh hoạt với `*args` (Tuple) và `**kwargs` (Dictionary)**.
4. **Cạm bẫy giá trị mặc định khả biến (Mutable Default Argument Pitfall)**.
5. **Cú pháp định nghĩa kiểu dữ liệu tĩnh hiện đại chuẩn Python 3.12 - 3.15 (PEP 695):**
   - Từ khóa `type`.
   - Hàm Generic `def f[T](x: T)`.

---

## 💡 1. Bản Chất Của Hàm & Phân Biệt `return` vs `print()`

### 1.1. Máy xay sinh tố & Chiếc ly thành phẩm
Hàm (`def`) là một cỗ máy xử lý dữ liệu:
- Bạn truyền nguyên liệu vào qua **Tham số (Parameters)**.
- Thân hàm thực hiện các bước tính toán.
- Lệnh **`return`** chính là hành động rót ly nước ép thành phẩm trao tận tay cho bạn!

### 1.2. Tại sao người mới hay nhầm `print()` và `return`?
- **`print()`**: Giống như bạn bật đèn chiếu hình ảnh chiếc ly nước lên tường. Bạn nhìn thấy nó, nhưng **bạn không thể uống được, không thể cầm chiếc ly đó đổ vào bình khác được**!
- **`return`**: Trao tận tay vật thể thật. Bạn có thể gán nó vào biến khác, lưu vào Database, hoặc lấy nó cộng trừ tiếp!

```python
def tinh_tong_print(a, b):
    print(a + b)  # Chỉ in lên terminal rồi biến mất

def tinh_tong_return(a, b):
    return a + b  # Trao kết quả thật cho chương trình

x = tinh_tong_print(2, 3)   # In số 5 ra màn hình, nhưng biến x nhận giá trị rỗng (None)!
y = tinh_tong_return(2, 3)  # Biến y nhận được số 5 thật. Có thể lấy y * 10 = 50!
```

---

## 🛑 2. Kiểm Soát Tham Số Nâng Cao: Dấu `/` Và Dấu `*` (PEP 570)

Nhiều người mới đọc code Python 3.8+ thấy xuất hiện dấu gạch chéo `/` hoặc dấu sao `*` đứng bơ vơ giữa các tham số và không hiểu gì cả:

```python
def cau_hinh(ip, port, /, che_do="TCP", *, timeout=30, ma_hoa=True):
    pass
```

```text
               Dấu /                             Dấu *
                 │                                 │
   ip, port      │          che_do                 │     timeout, ma_hoa
  ───────────────┼─────────────────────────────────┼─────────────────────────
  BẮT BUỘC chỉ   │  Muốn truyền kiểu gì cũng được  │  BẮT BUỘC phải đặt tên
  truyền vị trí  │  (vị trí hoặc đặt tên đều xong) │  (Keyword-only)
```

### 2.1. Phía trước dấu `/` (Positional-only):
- Bạn **KHÔNG ĐƯỢC PHÉP** ghi tên tham số khi gọi hàm.
- `cau_hinh("127.0.0.1", 8080)` ➔ ✅ Hợp lệ.
- `cau_hinh(ip="127.0.0.1", port=8080)` ➔ ❌ **Lỗi ngay:** `TypeError: cau_hinh() got some positional-only arguments passed as keyword arguments`.
- **Mục đích:** Giúp lập trình viên sau này có thể đổi tên biến nội bộ `ip` thành `dia_chi_ip` mà không làm hỏng code của người dùng gọi hàm!

### 2.2. Phía sau dấu `*` (Keyword-only):
- Bạn **BẮT BUỘC PHẢI** ghi rõ tên tham số khi gọi hàm!
- `cau_hinh("127.0.0.1", 8080, timeout=15)` ➔ ✅ Hợp lệ.
- `cau_hinh("127.0.0.1", 8080, "TCP", 15)` ➔ ❌ **Lỗi ngay:** Không được truyền 15 theo vị trí!
- **Mục đích:** Ép người gọi hàm phải viết tường minh tên tham số, tránh nhầm lẫn tai hại (ví dụ nhầm giữa `timeout` và `so_lan_thu_lai`).

---

## 🎒 3. Đóng Gói Tham Số Bất Kỳ: `*args` Và `**kwargs`

Khi bạn không biết trước người dùng sẽ truyền vào bao nhiêu tham số:

### 3.1. `*args` (Thu gom các tham số vị trí vào một `Tuple`):
```python
def tinh_tong_tat_ca(*so):
    # Biến 'so' sẽ là một tuple chứa toàn bộ các số được truyền vào
    print(f"Dữ liệu nhận được: {so} (Kiểu: {type(so).__name__})")
    return sum(so)

tinh_tong_tat_ca(1, 2, 3, 4, 5)  # Nhận vào tuple: (1, 2, 3, 4, 5)
```

### 3.2. `**kwargs` (Thu gom các tham số có đặt tên vào một `Dictionary`):
```python
def in_ho_so(**thong_tin):
    # Biến 'thong_tin' sẽ là một Dictionary chứa các cặp khóa: giá trị
    for k, v in thong_tin.items():
        print(f"  * {k}: {v}")

in_ho_so(ten="Minh", tuoi=25, vi_tri="Developer")
# Nhận vào dict: {'ten': 'Minh', 'tuoi': 25, 'vi_tri': 'Developer'}
```

---

## 🏷️ 4. Hệ Thống Type Hints & Cú Pháp Generic Hiện Đại (PEP 695)

Từ **Python 3.12 đến Python 3.15**, việc khai báo kiểu dữ liệu đã bước sang trang mới:

### 4.1. Cú pháp `type` mới:
```python
# Cách cũ: Phải import Union từ module typing
# Cách mới Python 3.12+: Dùng thẳng từ khóa 'type' và dấu gạch đứng '|'
type DinhDanh = int | str
type DanhSachDiem = list[float]
```

### 4.2. Cú pháp Generic hàm với `[T]`:
```python
# T: (int, float) nghĩa là kiểu T chỉ chấp nhận int hoặc float
def tinh_trung_binh[T: (int, float)](danh_sach: list[T]) -> float:
    if not danh_sach:
        return 0.0
    return sum(danh_sach) / len(danh_sach)
```

---

## ⚠️ 5. Cạm Bẫy Kinh Điển: Mutable Default Argument

> [!CAUTION]
> **Đây là câu hỏi kiểm tra lập trình viên Python số 1 thế giới:**
> ```python
> # ❌ SAI LẦM NGUY HIỂM:
> def them_hoc_sinh(ten: str, danh_sach: list = []):
>     danh_sach.append(ten)
>     return danh_sach
> 
> lop1 = them_hoc_sinh("An")      # In ra: ['An']
> lop2 = them_hoc_sinh("Bình")    # In ra: ['An', 'Bình']  <-- ỦA SAO LẠI CÓ AN Ở ĐÂY?
> ```
> **Tại sao lại xảy ra hiện tượng này?**  
> Vì trong Python, giá trị mặc định của tham số hàm **chỉ được tạo ra đúng 1 lần duy nhất trong RAM lúc máy tính đọc định nghĩa hàm**. Do đó, tất cả các lần gọi hàm sau đều xài chung **đúng 1 cái list cũ đó**!
> 
> **Cách viết chuẩn mực 100%:**
> ```python
> def them_hoc_sinh(ten: str, danh_sach: list | None = None):
>     if danh_sach is None:
>         danh_sach = []  # Tạo một danh sách mới độc lập cho mỗi lần gọi
>     danh_sach.append(ten)
>     return danh_sach
> ```

---

## 📥📤 6. Mã Nguồn Mẫu Chạy Thử Hoàn Chỉnh

```python
# File: 05_ham_va_tham_so_type_hints.py

# 1. Cú pháp Type statement (PEP 695)
type DinhDanh = int | str


# 2. Hàm Generic PEP 695
def tinh_trung_binh[T: (int, float)](danh_sach: list[T]) -> float:
    if not danh_sach:
        return 0.0
    return sum(danh_sach) / len(danh_sach)


# 3. Hàm kiểm soát tham số PEP 570 với / và *
def cau_hinh_ket_noi(
    ip: str,
    port: int,
    /,                       # Trước /: Positional-only
    che_do: str = "TCP",
    *,                       # Sau *: Keyword-only
    timeout: int = 30,
    ma_hoa: bool = True
) -> dict[str, str | int | bool]:
    return {
        "endpoint": f"{ip}:{port}",
        "che_do": che_do,
        "timeout_s": timeout,
        "ma_hoa": ma_hoa
    }


# 4. Hàm linh hoạt với *args và **kwargs
def ghi_nhat_ky(su_kien: str, *thong_tin_bo_sung: str, **metadata: str | int) -> str:
    dong_log = f"[LOG] {su_kien}"
    if thong_tin_bo_sung:
        dong_log += f" | Bổ sung: {', '.join(thong_tin_bo_sung)}"
    if metadata:
        meta_str = ", ".join(f"{k}={v}" for k, v in metadata.items())
        dong_log += f" | Metadata: [{meta_str}]"
    return dong_log


# --- THỰC THI KIỂM THỬ ĐẦU VÀO VÀ ĐẦU RA ---
if __name__ == "__main__":
    print("=" * 70)
    print("📘 DEMO BÀI 05: HÀM, QUY CHUẨN THAM SỐ VÀ TYPE HINTS HIỆN ĐẠI")
    print("=" * 70)

    # 1. Generic demo
    print("\n--- 1. HÀM GENERIC PYTHON 3.12+ (PEP 695) ---")
    diem_thi = [8.5, 9.0, 7.5, 10.0]
    print(f"--- INPUT --- : {diem_thi}")
    dtb = tinh_trung_binh(diem_thi)
    print(f"--- OUTPUT ---: Điểm trung bình = {dtb:.2f}")

    # 2. Positional-only và Keyword-only demo
    print("\n--- 2. THAM SỐ VỊ TRÍ (/) VÀ BẮT BUỘC ĐẶT TÊN (*) ---")
    print("--- INPUT --- : ip='192.168.1.1', port=8080, che_do='HTTP', timeout=15, ma_hoa=True")
    ket_noi = cau_hinh_ket_noi("192.168.1.1", 8080, "HTTP", timeout=15, ma_hoa=True)
    print("--- OUTPUT ---:")
    for k, v in ket_noi.items():
        print(f"   {k:<12}: {v}")

    # 3. *args và **kwargs demo
    print("\n--- 3. LINH HOẠT VỚI *ARGS VÀ **KWARGS ---")
    print("--- INPUT --- : su_kien='UserLogin', 'IP: 10.0.0.1', 'Device: Mac', user_id=402, status='SUCCESS'")
    log_output = ghi_nhat_ky(
        "UserLogin",
        "IP: 10.0.0.1", "Device: Mac",
        user_id=402, status="SUCCESS"
    )
    print(f"--- OUTPUT ---: {log_output}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)
```

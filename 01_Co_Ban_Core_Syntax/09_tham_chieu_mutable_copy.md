# 🏷️ BÀI 09: CƠ CHẾ THAM CHIẾU (REFERENCE), MUTABLE VS IMMUTABLE VÀ BẢN SAO COPY

> **Góc nhìn người học**: Trong nhiều ngôn ngữ như C/C++, người ta hay ví biến như một "chiếc hộp đựng giá trị". Nhưng trong Python, tư duy chuẩn xác nhất là: **Biến là chiếc nhãn dán (Name Tag)**, còn **Đối tượng là món đồ trong phòng**. Khi bạn viết `b = a`, bạn không hề tạo ra một món đồ mới, mà bạn vừa **dán thêm một chiếc nhãn tên `b` lên cùng món đồ mà nhãn `a` đang dán**! Hiểu được điều này, bạn sẽ tránh được 90% các lỗi "ma quái" khiến dữ liệu bị biến đổi khó hiểu!

---

## 1. Khái Niệm Là Gì & Tại Sao Cần Nắm Rõ Tham Chiếu?

Nếu không hiểu bản chất con trỏ tham chiếu trong Python:
- Bạn viết hàm nhận vào danh sách giỏ hàng, hàm tính toán xong thì danh sách giỏ hàng gốc của khách ở ngoài cũng bị xóa sạch mà bạn không hiểu tại sao.
- Bạn đặt giá trị mặc định cho tham số hàm là một danh sách rỗng `def them_hang(item, danh_sach=[])`. Lần thứ 2 gọi hàm, danh sách tự nhiên chứa luôn đồ của người gọi lần 1!
- Bạn tạo ma trận 2 chiều bằng cú pháp `[[0]*3]*3`, khi sửa 1 ô thì cả 3 hàng cùng bị đổi!

Tất cả những hiện tượng bí ẩn trên đều bắt nguồn từ một gốc rễ: **Cơ chế tham chiếu và sự khác nhau giữa Mutable (thay đổi được) và Immutable (bất biến)**.

---

## 2. Bảng Phân Loại & So Sánh Cốt Lõi

### Bảng phân loại Mutable vs Immutable:
| Kiểu dữ liệu | Bản chất | Ví dụ các kiểu | Khi sửa đổi nội dung |
| :--- | :--- | :--- | :--- |
| **Immutable** (Bất biến) | Không thể sửa ruột | `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `frozendict` *(Python 3.15+)*, `bytes` | Python bắt buộc tạo đối tượng mới ở địa chỉ RAM khác |
| **Mutable** (Đổi được) | Có thể sửa ruột tại chỗ | `list`, `dict`, `set`, `bytearray`, các đối tượng Class tùy biến | Đối tượng được sửa trực tiếp tại địa chỉ RAM cũ |

### So sánh `==` (Bằng giá trị) vs `is` (Chung địa chỉ ô nhớ):
| Phép so sánh | Ý nghĩa câu hỏi | Ví dụ | Kết quả |
| :--- | :--- | :--- | :--- |
| `a == b` | Hai món đồ này **trông có giống nhau** về mặt giá trị không? | `[1, 2] == [1, 2]` | `True` |
| `a is b` | `a` và `b` có phải là **cùng một món đồ duy nhất trong RAM** không (`id(a) == id(b)`)? | `[1, 2] is [1, 2]` | `False` (2 danh sách nằm ở 2 ô nhớ khác nhau) |
| `x is None` | Kiểm tra biến `x` có trỏ tới đối tượng duy nhất `None` không | `x is None` | Khuyên dùng thay vì `x == None` |

### Phân biệt Shallow Copy (Sao chép nông) vs Deep Copy (Sao chép sâu):
- **Shallow Copy (`copy.copy(ds)` hoặc `ds[:]`)**: Chỉ sao chép lớp vỏ ngoài cùng. Nếu bên trong chứa các danh sách con lồng nhau, các danh sách con này **vẫn dùng chung tham chiếu**!
- **Deep Copy (`copy.deepcopy(ds)`)**: Đào sâu vào từng ngóc ngách, nhân bản đệ quy toàn bộ mọi tầng đối tượng con, tạo ra một thực thể hoàn toàn độc lập 100%.

---

## 3. Ví Dụ Thực Tế Kèm Input & Output Chi Tiết

Mã nguồn thực thi độc lập nằm trong tệp `09_tham_chieu_mutable_copy.py`.

### 3.1. Bẫy tham số mặc định Mutable kinh điển
```python
# ❌ CÁCH VIẾT SAI NGUY HIỂM:
def them_vao_gio_sai(mon: str, gio: list = []):
    gio.append(mon)
    return gio

print(them_vao_gio_sai("phở")) # ['phở']
print(them_vao_gio_sai("bún")) # ['phở', 'bún'] -> BỊ LƯU DỒN DỮ LIỆU CŨ!

# ✅ CÁCH VIẾT CHUẨN CỦA DÂN CHUYÊN NGHIỆP:
def them_vao_gio_dung(mon: str, gio: list | None = None):
    if gio is None:
        gio = [] # Mỗi lần gọi sẽ tạo một list mới toanh
    gio.append(mon)
    return gio

print(them_vao_gio_dung("phở")) # ['phở']
print(them_vao_gio_dung("bún")) # ['bún'] -> Hoàn toàn độc lập!
```

### 3.2. Sự khác biệt giữa Copy nông và Deep Copy
```python
import copy

goc = [[1, 2], [3, 4]]

ban_sao_nong = copy.copy(goc)
ban_sao_sau = copy.deepcopy(goc)

# Sửa phần tử của danh sách con bên trong
goc[0].append(99)

print("Gốc     :", goc)           # [[1, 2, 99], [3, 4]]
print("Sao nông:", ban_sao_nong)  # [[1, 2, 99], [3, 4]] -> Bị sửa ké!
print("Sao sâu :", ban_sao_sau)   # [[1, 2], [3, 4]]      -> An toàn tuyệt đối!
```

### 3.3. Bẫy khởi tạo ma trận lồng nhau bằng phép nhân `*`
```python
# ❌ SAI: Tạo ra 3 hàng nhưng cả 3 hàng đều trỏ chung vào 1 list duy nhất!
ma_tran_loi = [[0] * 2] * 3
ma_tran_loi[0][0] = 1
print("Ma trận lỗi:", ma_tran_loi)
# Output: [[1, 0], [1, 0], [1, 0]] (Cả 3 hàng đều bị đổi thành 1!)

# ✅ ĐÚNG: Dùng List Comprehension để tạo từng hàng độc lập
ma_tran_dung = [[0] * 2 for _ in range(3)]
ma_tran_dung[0][0] = 1
print("Ma trận đúng:", ma_tran_dung)
# Output: [[1, 0], [0, 0], [0, 0]] (Chỉ duy nhất hàng đầu đổi!)
```

---

## 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Hàm vô tình làm biến dạng đối tượng đầu vào
```python
def xoa_phan_tu_cuoi(danh_sach: list):
    danh_sach.pop() # Sửa trực tiếp list ở ngoài hàm!

ds_hoc_sinh = ["An", "Bình", "Cường"]
xoa_phan_tu_cuoi(ds_hoc_sinh)
print(ds_hoc_sinh) # Chỉ còn ['An', 'Bình']!
```
- **Khắc phục**: Nếu muốn hàm có tính chất thuần khiết (Pure function - không sinh tác dụng phụ), hãy sao chép dữ liệu trước: `danh_sach = list(danh_sach)` hoặc tạo danh sách mới.

### ⚠️ Bẫy 2: Dùng `is` để so sánh số nguyên lớn hoặc chuỗi
```python
a = 1000
b = 1000
print(a is b) # Có thể trả về False tùy thuộc trình biên dịch và phiên bản Python!
print(a == b) # Luôn luôn True!
```
Python chỉ tối ưu (interning) bộ nhớ cho các số nguyên nhỏ từ `-5` đến `256`. Với các số nằm ngoài khoảng này, Python có thể tạo ra 2 đối tượng khác nhau. Do đó: **So sánh giá trị luôn dùng `==`, chỉ dùng `is` khi so sánh với `None`, `True`, `False`!**

---

## 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📝 Bài tập 1: Dự đoán kết quả in ra màn hình
Cho đoạn code sau, không chạy máy tính, hãy phân tích bằng mắt xem màn hình in ra gì:
```python
x = [10, 20, 30]
y = x
z = x[:]

x.append(40)
y[0] = 99
z.append(50)

print("x =", x)
print("y =", y)
print("z =", z)
```

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 1</summary>

**Phân tích:**
- `y = x`: `y` và `x` trỏ chung vào cùng 1 danh sách.
- `z = x[:]`: `z` là bản sao chép nông độc lập của `x` tại thời điểm đó (`[10, 20, 30]`).
- `x.append(40)` và `y[0] = 99`: Cả hai thao tác này đều sửa đổi danh sách chung của `x` và `y`. Lúc này danh sách trở thành `[99, 20, 30, 40]`.
- `z.append(50)`: Chỉ ảnh hưởng riêng tới `z`, thành `[10, 20, 30, 50]`.

**Kết quả in ra:**
```text
x = [99, 20, 30, 40]
y = [99, 20, 30, 40]
z = [10, 20, 30, 50]
```
</details>

---

### 📝 Bài tập 2: Viết hàm clone hồ sơ sinh viên an toàn
Một hồ sơ sinh viên có cấu trúc từ điển lồng nhau:
```python
sv_goc = {
    "id": "SV01",
    "ten": "Lê Văn Nam",
    "mon_hoc": ["Toán", "Lý", "Hóa"]
}
```
Hãy viết hàm `nhan_ban_sinh_vien(sv: dict) -> dict` sao cho khi sửa đổi danh sách môn học của sinh viên mới nhân bản, sinh viên gốc hoàn toàn không bị ảnh hưởng.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 2</summary>

```python
import copy

def nhan_ban_sinh_vien(sv: dict) -> dict:
    # Vì trong từ điển có chứa list 'mon_hoc' (đối tượng lồng nhau),
    # nếu dùng copy nông sv.copy() thì list 'mon_hoc' vẫn bị dùng chung!
    # Bắt buộc phải dùng deepcopy!
    return copy.deepcopy(sv)

# Kiểm chứng:
sv1 = {"id": "SV01", "ten": "Lê Văn Nam", "mon_hoc": ["Toán", "Lý"]}
sv2 = nhan_ban_sinh_vien(sv1)

sv2["id"] = "SV02"
sv2["mon_hoc"].append("Tin học")

print("SV1 môn học:", sv1["mon_hoc"]) # ['Toán', 'Lý'] (Không bị đổi!)
print("SV2 môn học:", sv2["mon_hoc"]) # ['Toán', 'Lý', 'Tin học']
```
</details>

---

### 📝 Bài tập 3: Khắc phục hàm nhận giỏ hàng lỗi
Dưới đây là một đoạn code trong hệ thống đặt hàng online bị lỗi khách hàng phản ánh "thỉnh thoảng thấy sản phẩm của người khác trong giỏ của mình":
```python
def tao_don_hang(ma_don: str, ds_san_pham: list = []):
    ds_san_pham.append(f"Mã quà tặng cho {ma_don}")
    return {"ma": ma_don, "items": ds_san_pham}
```
Hãy chỉ ra nguyên nhân và viết lại hàm trên theo đúng chuẩn an toàn bộ nhớ.

<details>
<summary>👉 Bấm vào đây để xem Lời giải chi tiết bài 3</summary>

**Nguyên nhân**: Tham số mặc định `ds_san_pham: list = []` chỉ được khởi tạo một lần duy nhất lúc Python biên dịch hàm. Tất cả các lời gọi hàm không truyền đối số `ds_san_pham` đều dùng chung đúng một danh sách này trong bộ nhớ RAM, dẫn đến việc tích lũy quà tặng của các đơn hàng trước!

**Cách sửa chuẩn:**
```python
def tao_don_hang(ma_don: str, ds_san_pham: list | None = None) -> dict:
    # Nếu người dùng không truyền vào, tạo mới một list rỗng riêng biệt
    if ds_san_pham is None:
        ds_san_pham = []
    else:
        # Nếu người dùng truyền vào, sao chép ra để không sửa list gốc bên ngoài
        ds_san_pham = list(ds_san_pham)

    ds_san_pham.append(f"Mã quà tặng cho {ma_don}")
    return {"ma": ma_don, "items": ds_san_pham}

don1 = tao_don_hang("DH01")
don2 = tao_don_hang("DH02")
print("Đơn 1:", don1["items"]) # ['Mã quà tặng cho DH01']
print("Đơn 2:", don2["items"]) # ['Mã quà tặng cho DH02'] -> Đã tách biệt hoàn toàn!
```
</details>


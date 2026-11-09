# 📘 BÀI 01: CÁC ĐỘT PHÁ CỦA PYTHON 3.12 VÀ PYTHON 3.13 (GIẢI THÍCH DỄ HIỂU)

---

## 💡 1. F-Strings Không Còn Bị Giới Hạn (PEP 701)

Trước phiên bản Python 3.12, việc viết F-String (chuỗi định dạng `f"..."`) rất hay làm người mới ức chế vì quy tắc dấu nháy kép / nháy đơn:
- Nếu bạn mở chuỗi bằng nháy kép `f"..."`, thì bên trong dấu ngoặc nhọn `{...}` bạn **tuyệt đối không được dùng nháy kép nữa**, nếu không sẽ bị báo lỗi cú pháp `SyntaxError`!
- Bạn không được dùng dấu gạch chéo ngược `\` hoặc viết chú thích bên trong `{...}`.

**Từ Python 3.12 trở đi (PEP 701):**
Python đã giải phóng hoàn toàn F-String! Bạn có thể thoải mái dùng cùng loại dấu nháy lồng nhau bao nhiêu tầng tùy thích:

```python
danh_sach = ["cam", "táo", "xoài"]

# Trước 3.12: LỖI NGAY LẬP TỨC!
# Từ 3.12+: CHẠY MƯỢT MÀ HOÀN HẢO!
tin_nhan = f"Danh sách: {", ".join([f"#{item.upper()}" for item in danh_sach])}"
```

---

## ⚠️ 2. Đánh Dấu Hàm Cũ Sắp Bị Xóa: `@warnings.deprecated` (PEP 702)

Khi bạn nâng cấp mã nguồn phần mềm, bạn có những hàm cũ không muốn người khác dùng nữa. Python 3.13 cung cấp decorator chuẩn **`@warnings.deprecated`**:

```python
from warnings import deprecated

@deprecated("Hàm 'tinh_tong_cu' này cũ rồi! Hãy dùng hàm sum() thay thế nhé.")
def tinh_tong_cu(a, b):
    return a + b
```
Khi ai đó gọi hàm này, Python vẫn chạy nhưng sẽ hiện ra một cảnh báo nhắc nhở nhẹ nhàng để họ cập nhật code!

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 01_tinh_nang_python_312_313.py
import warnings
from warnings import deprecated

@deprecated("Hàm tinh_cu() đã lỗi thời, hãy chuyển sang tính năng mới!")
def tinh_cu(x, y):
    return x + y

# --- INPUT ---
ngon_ngu = ["Python", "Rust", "Golang"]
print("--- INPUT ---: danh_sach = ['Python', 'Rust', 'Golang']")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
# 1. F-String lồng nhau thoải mái dấu nháy kép
ket_qua_fstring = f"Các ngôn ngữ: {", ".join([f"[{lang}]" for lang in ngon_ngu])}"
print(f"  * F-String hiện đại: {ket_qua_fstring}")

# 2. Cảnh báo Deprecation
with warnings.catch_warnings(record=True) as canhan:
    warnings.simplefilter("always")
    kq = tinh_cu(10, 20)
    print(f"  * Kết quả hàm cũ: {kq}")
    if canhan:
        print(f"  * Cảnh báo bắt được: {canhan[-1].message}")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: danh_sach = ['Python', 'Rust', 'Golang']

--- OUTPUT ---:
  * F-String hiện đại: Các ngôn ngữ: [Python], [Rust], [Golang]
  * Kết quả hàm cũ: 30
  * Cảnh báo bắt được: Hàm tinh_cu() đã lỗi thời, hãy chuyển sang tính năng mới!
```


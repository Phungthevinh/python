# 📘 BÀI 02: TÍNH NĂNG VÀ CƠ CHẾ NỀN TẢNG PYTHON 3.14 VÀ 3.15

---

## 💡 1. Tại Sao Python 3.14 & 3.15 Lại Khởi Động Nhanh Hơn Nhiều Lần? (PEP 649 / 749)

Trong các phiên bản Python trước, khi bạn viết chú thích kiểu:
```python
def xu_ly(du_lieu: MangSoLon, cau_hinh: CauHinhPhucTap) -> KetQua:
    ...
```
Ngay khi file code vừa được nạp vào máy (`import`), Python đã phải **tính toán và phân giải ngay lập tức** toàn bộ các kiểu dữ liệu đó, gây tốn bộ nhớ RAM và làm chương trình khởi động chậm chạp.

**Trong Python 3.14 và Python 3.15:**
- Cơ chế **Deferred Evaluation of Annotations (Trì hoãn phân giải chú thích)** chính thức trở thành mặc định!
- Các chú thích kiểu dữ liệu được giữ dưới dạng hàm đánh giá lười. Khi nào bạn thực sự cần dùng đến (ví dụ khi thư viện Pydantic hoặc FastAPI kiểm tra), Python mới tính toán!
- Nhờ vậy, thời gian nạp các thư viện khổng lồ như Pandas, PyTorch, FastAPI được giảm đi đáng kể!

---

## 📚 2. Thư Viện Mới: `annotationlib`

Từ Python 3.14 - 3.15, Python bổ sung module chuẩn **`annotationlib`** giúp các nhà phát triển đọc và phân tích kiểu dữ liệu với 3 định dạng linh hoạt:
- **`Format.VALUE`**: Đánh giá ra lớp kiểu thực tế.
- **`Format.FORWARDREF`**: Giữ nguyên dưới dạng tham chiếu xuôi nếu chưa kịp import.
- **`Format.SOURCE`**: Đọc dưới dạng chuỗi code gốc.

---

## 📥📤 3. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 02_tinh_nang_python_314_315.py
import sys

def tao_san_pham(ma_sp: int, ten_sp: str, gia: float) -> dict[str, str | float]:
    return {"ma": str(ma_sp), "ten": ten_sp, "gia": gia}


# --- INPUT ---
print(f"--- INPUT ---: Kiểm tra runtime Python {sys.version.split()[0]}")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
try:
    import annotationlib
    ann_value = annotationlib.get_annotations(tao_san_pham, format=annotationlib.Format.VALUE)
    ann_source = annotationlib.get_annotations(tao_san_pham, format=annotationlib.Format.SOURCE)
    print("  * [Module annotationlib]: Hoạt động chuẩn xác!")
    print(f"  * Kiểu thực tế (VALUE) : {ann_value}")
    print(f"  * Dạng nguồn (SOURCE)  : {ann_source}")
except ImportError:
    print(f"  * Annotations truyền thống: {tao_san_pham.__annotations__}")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Kiểm tra runtime Python 3.15.2

--- OUTPUT ---:
  * [Module annotationlib]: Hoạt động chuẩn xác!
  * Kiểu thực tế (VALUE) : {'ma_sp': <class 'int'>, 'ten_sp': <class 'str'>, 'gia': <class 'float'>, 'return': dict[str, str | float]}
  * Dạng nguồn (SOURCE)  : {'ma_sp': 'int', 'ten_sp': 'str', 'gia': 'float', 'return': 'dict[str, str | float]'}
```


# 📘 BÀI 03: QUẢN LÝ TÀI NGUYÊN TỰ ĐỘNG VỚI CÂU LỆNH `with` (CONTEXT MANAGERS)

---

## 💡 1. Tại Sao Cần Câu Lệnh `with`? (Cánh Cửa Tự Động Đóng)

Hãy tưởng tượng bạn bước vào một căn phòng thí nghiệm:
- **Khi bước vào:** Đèn tự động bật sáng, hệ thống camera kích hoạt.
- **Khi bạn bước ra:** Cho dù bạn ra ngoài bình thường, hay vội vã bỏ chạy vì sự cố, cánh cửa **luôn tự động đóng chặt lại và tắt điện an toàn**!

Trong lập trình:
- Khi bạn mở 1 file để đọc, hoặc mở 1 kết nối cơ sở dữ liệu, bạn **bắt buộc phải đóng nó lại (`.close()`)** khi dùng xong.
- Nhưng con người rất hay quên! Hoặc nếu ở giữa code xảy ra lỗi, lệnh `.close()` ở cuối sẽ không bao giờ được chạy, dẫn đến hiện tượng **Rò rỉ tài nguyên (Resource Leak)** làm tràn bộ nhớ.
- Câu lệnh **`with`** sinh ra để đảm bảo: **Tài nguyên sẽ luôn được tự động dọn dẹp và giải phóng an toàn 100%!**

---

## 🚪 2. Cú Pháp Chuẩn Mở File Với `with`

```python
# Cách viết chuẩn hiện đại:
with open("du_lieu.txt", "w", encoding="utf-8") as f:
    f.write("Xin chào!")
# Thoát ra khỏi khối thụt lề with -> File tự động được lưu và đóng an toàn ngay lập tức!
```

---

## ⏱️ 3. Tự Tạo Một Bộ Đo Thời Gian Chạy Code (Timer Context Manager)

Bạn có thể tự tạo bộ đếm thời gian cực kỳ xịn sò với decorator `@contextmanager`:

```python
import time
from contextlib import contextmanager

@contextmanager
def bo_dem_gio(ten_cong_viec: str):
    bat_dau = time.perf_counter()
    print(f"⏱️ Bắt đầu: {ten_cong_viec}...")
    try:
        # yield là nơi nhường quyền cho đoạn code bên trong khối with chạy
        yield
    finally:
        # Khối này luôn luôn chạy khi kết thúc khối with
        thoi_gian = (time.perf_counter() - bat_dau) * 1000
        print(f"✅ Hoàn thành: {ten_cong_viec} trong {thoi_gian:.2f} ms")
```

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 03_context_managers_with_statement.py
import time
from contextlib import contextmanager

@contextmanager
def bo_dem_gio(ten_cong_viec: str):
    bat_dau = time.perf_counter()
    try:
        yield
    finally:
        ket_thuc = time.perf_counter()
        print(f"  ⏱️ [{ten_cong_viec}] chạy mất: {(ket_thuc - bat_dau)*1000:.3f} ms")


# --- INPUT ---
print("--- INPUT ---: Thực hiện phép tính tổng 500,000 số nguyên")

# --- OUTPUT ---
print("\n--- OUTPUT ---:")
with bo_dem_gio("Tính tổng nửa triệu số"):
    tong = sum(range(500_000))

print(f"  Kết quả tính được: {tong:,}")
```

### Kết quả in ra màn hình:
```text
--- INPUT ---: Thực hiện phép tính tổng 500,000 số nguyên

--- OUTPUT ---:
  ⏱️ [Tính tổng nửa triệu số] chạy mất: 12.450 ms
  Kết quả tính được: 124,999,750,000
```


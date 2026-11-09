# 📘 BÀI 02: LÀM VIỆC VỚI TỆP TIN VÀ THƯ VIỆN PATHLIB HIỆN ĐẠI

---

## 💡 1. Tại Sao Cần Lưu File? (Dữ Liệu Không Bị Biến Mất Khi Tắt Máy)

Khi chương trình Python của bạn chạy, mọi biến (`x = 10`, `danh_sach = [...]`) đều được lưu tạm trên **RAM (Bộ nhớ tạm)**.  
Khi bạn tắt máy tính hoặc tắt chương trình, **toàn bộ dữ liệu đó sẽ biến mất hoàn toàn**!  
Để lưu giữ thông tin lâu dài (cho ngày mai mở lên vẫn còn), bạn cần **ghi dữ liệu vào ổ cứng** dưới dạng các tệp tin (File `.txt`, `.json`, `.csv`).

---

## 📁 2. Thư Viện Hiện Đại: `pathlib.Path`

Ngày xưa, lập trình viên phải đau đầu vì Windows dùng dấu gạch chéo ngược `\` (`C:\Users\Desktop`), còn macOS và Linux lại dùng dấu gạch xuôi `/` (`/home/user/desktop`).  
Thư viện **`pathlib.Path`** ra đời để giải quyết triệt để vấn đề này:
- Hoạt động mượt mà trên mọi hệ điều hành.
- Có sẵn các hàm đọc, ghi tệp cực kỳ ngắn gọn mà không cần mở file thủ công!

```python
from pathlib import Path

# Tạo đường dẫn tệp
tep = Path("nhat_ky.txt")

# Ghi văn bản vào file (Luôn nhớ encoding="utf-8" để không bị lỗi tiếng Việt):
tep.write_text("Hôm nay tôi bắt đầu học Python 3.15!", encoding="utf-8")

# Đọc nội dung file ra:
noi_dung = tep.read_text(encoding="utf-8")
print(noi_dung)
```

---

## 🗃️ 3. Định Dạng JSON: Ngôn Ngữ Trao Đổi Dữ Liệu Phổ Biến Nhất Thế Giới

**JSON (JavaScript Object Notation)** là chuẩn lưu trữ dữ liệu trông y hệt như một Dictionary trong Python. Mọi trang web, ứng dụng di động và API hiện nay đều dùng JSON!

```python
import json

du_lieu = {"ten": "Bảo Ngọc", "tuoi": 21, "khoa_hoc": "Python 3.15"}

# Chuyển Python Dict thành chuỗi JSON:
chuoi_json = json.dumps(du_lieu, ensure_ascii=False, indent=2)
print(chuoi_json)
```

---

## 📥📤 4. Ví Dụ Chạy Thử Hoàn Chỉnh

```python
# File: 02_lam_viec_voi_file_va_pathlib.py
import json
import tempfile
from pathlib import Path

# Tạo một tệp lưu trữ tạm thời trên máy tính của bạn
thu_muc_tam = Path(tempfile.gettempdir())
tep_json = thu_muc_tam / "danh_ba.json"

# --- INPUT (DỮ LIỆU CẦN LƯU) ---
danh_ba = [
    {"ten": "Anh Quân", "sdt": "0981112233"},
    {"ten": "Bảo Trâm", "sdt": "0914445566"}
]

print("--- INPUT ---: Ghi danh bạ vào ổ cứng:")
for nguoi in danh_ba:
    print(f"  * {nguoi['ten']:<12}: {nguoi['sdt']}")

# --- GHI VÀO Ổ CỨNG ---
tep_json.write_text(json.dumps(danh_ba, ensure_ascii=False, indent=2), encoding="utf-8")

# --- ĐỌC LẠI TỪ Ổ CỨNG ---
du_lieu_doc_lai = json.loads(tep_json.read_text(encoding="utf-8"))

# --- OUTPUT ---
print("\n--- OUTPUT ---: Đọc lại dữ liệu thành công từ file:")
print(f"  Vị trí tệp: {tep_json}")
print(f"  Số liên hệ đã đọc: {len(du_lieu_doc_lai)} người.")
```

### Kết quả trên màn hình:
```text
--- INPUT ---: Ghi danh bạ vào ổ cứng:
  * Anh Quân    : 0981112233
  * Bảo Trâm    : 0914445566

--- OUTPUT ---: Đọc lại dữ liệu thành công từ file:
  Vị trí tệp: C:\Users\...\danh_ba.json
  Số liên hệ đã đọc: 2 người.
```


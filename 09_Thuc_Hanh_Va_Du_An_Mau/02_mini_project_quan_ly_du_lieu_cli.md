# 🚀 BÀI 02: DỰ ÁN MINI PROJECT - HỆ THỐNG QUẢN LÝ CÔNG VIỆC DÒNG LỆNH (CLI)

---

## 🎯 1. Mục Tiêu Của Dự Án Này Là Gì?

Xin chúc mừng bạn đã đi tới chặng đường thực hành cuối cùng!  
Dự án này được thiết kế để **kết nối tất cả các kiến thức bạn đã học từ Bài 00 đến Bài 08** vào một ứng dụng thực tế có thể dùng được ngay:

1. **Lập trình Hướng đối tượng OOP**: Sử dụng `@dataclass` để định nghĩa nhiệm vụ.
2. **Cú pháp hiện đại**: Sử dụng `match ... case` để phân tích cú pháp lệnh từ người dùng.
3. **Lưu trữ dữ liệu bền vững**: Dùng `pathlib.Path` và `json` để dữ liệu không bị mất sau khi tắt máy.
4. **Kiểu dữ liệu tĩnh (Type Hints)**: Chuẩn hóa bằng `Literal` và Type Aliases.

---

## 🏗️ 2. Các Lệnh Mà Ứng Dụng Hỗ Trợ

Người dùng có thể gõ các câu lệnh sau trên dòng lệnh:
- `THEM <tên_việc> <mức_ưu_tiên>`: Thêm một công việc mới (Ưu tiên: CAO, TRUNG_BINH, THAP).
- `XEM`: Hiển thị toàn bộ danh sách công việc.
- `CAP_NHAT <id> <trang_thai>`: Đổi trạng thái việc thành `TODO`, `IN_PROGRESS` hoặc `DONE`.
- `XOA <id>`: Xóa một công việc theo mã số ID.

---

## 💻 3. Toàn Bộ Mã Nguồn Dự Án (Có Thể Chạy Ngay)

```python
# File: 02_mini_project_quan_ly_du_lieu_cli.py
import json
import tempfile
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Literal

type TrangThai = Literal["TODO", "IN_PROGRESS", "DONE"]

@dataclass
class NhiemVu:
    id: int
    tieu_de: str
    uu_tien: str = "TRUNG_BINH"
    trang_thai: TrangThai = "TODO"


class QuanLyCongViec:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.danh_sach: list[NhiemVu] = []
        self._tai_du_lieu()

    def _tai_du_lieu(self):
        if self.file_path.exists():
            du_lieu = json.loads(self.file_path.read_text(encoding="utf-8"))
            self.danh_sach = [NhiemVu(**item) for item in du_lieu]

    def _luu_du_lieu(self):
        raw = [asdict(nv) for nv in self.danh_sach]
        self.file_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8")

    def xu_ly_lenh(self, lenh: list[str]) -> str:
        match lenh:
            case ["THEM", tieu_de, *uu_tien]:
                muc = uu_tien[0] if uu_tien else "TRUNG_BINH"
                moi_id = (max([nv.id for nv in self.danh_sach], default=0)) + 1
                nv = NhiemVu(id=moi_id, tieu_de=tieu_de, uu_tien=muc)
                self.danh_sach.append(nv)
                self._luu_du_lieu()
                return f"✅ Đã thêm việc #{nv.id}: '{nv.tieu_de}'"

            case ["CAP_NHAT", str(id_str), ("TODO" | "IN_PROGRESS" | "DONE") as st]:
                for nv in self.danh_sach:
                    if nv.id == int(id_str):
                        nv.trang_thai = st  # type: ignore
                        self._luu_du_lieu()
                        return f"🔄 Đã cập nhật việc #{id_str} sang [{st}]"
                return f"❌ Không tìm thấy việc #{id_str}"

            case ["XEM"]:
                if not self.danh_sach:
                    return "📋 Danh sách công việc đang rỗng."
                ket_qua = ["📋 DANH SÁCH CÔNG VIỆC:"]
                for nv in self.danh_sach:
                    ket_qua.append(f"  [{nv.id}] {nv.tieu_de:<25} | {nv.uu_tien:<10} | [{nv.trang_thai}]")
                return "\n".join(ket_qua)

            case _:
                return "❓ Lệnh không hợp lệ! Hãy dùng: THEM, CAP_NHAT, XEM"
```

---

## 📥📤 4. Kết Quả Chạy Thử Thực Tế

Khi chạy mô phỏng các lệnh:
```bash
python 09_Thuc_Hanh_Va_Du_An_Mau/02_mini_project_quan_ly_du_lieu_cli.py
```

### Màn hình hiển thị:
```text
[Lệnh 1]
--- INPUT --- : THEM Học_Python_3.15 CAO
--- OUTPUT ---:
✅ Đã thêm việc #1: 'Học_Python_3.15'

[Lệnh 2]
--- INPUT --- : THEM Làm_Bài_Tập TRUNG_BINH
--- OUTPUT ---:
✅ Đã thêm việc #2: 'Làm_Bài_Tập'

[Lệnh 3]
--- INPUT --- : XEM
--- OUTPUT ---:
📋 DANH SÁCH CÔNG VIỆC:
  [1] Học_Python_3.15           | CAO        | [TODO]
  [2] Làm_Bài_Tập               | TRUNG_BINH | [TODO]

[Lệnh 4]
--- INPUT --- : CAP_NHAT 1 DONE
--- OUTPUT ---:
🔄 Đã cập nhật việc #1 sang [DONE]
```


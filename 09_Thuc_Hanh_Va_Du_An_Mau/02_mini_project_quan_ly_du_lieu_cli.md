# 🚀 BÀI 02: DỰ ÁN MINI PROJECT - HỆ THỐNG QUẢN LÝ CÔNG VIỆC DÒNG LỆNH (CLI)

---

## 🎯 1. Mục Tiêu Của Dự Án Này Là Gì?

Xin chúc mừng bạn đã đi tới bài thực hành Capstone Project!  
Dự án này được thiết kế để **kết nối tất cả các kiến thức bạn đã học từ Bài 00 đến Bài 08** vào một ứng dụng thực tế có thể dùng được ngay trên dòng lệnh (Command Line Interface - CLI):

> 🧠 **Ẩn dụ đời thực:** Hãy tưởng tượng ứng dụng này như một **bảng quản lý công việc Kanban bỏ túi** (giống như Trello hay Notion thu nhỏ). Bạn dán các thẻ công việc lên bảng, chuyển chúng sang cột "Đang làm" hoặc "Đã xong", và gỡ bỏ khi hoàn thành. Toàn bộ bảng được lưu vào một ngăn kéo (tệp JSON) để mỗi khi mở lại, mọi việc vẫn nguyên vẹn!

### Các trụ cột kiến thức áp dụng trong dự án:
1. **Lập trình Hướng đối tượng (OOP)**: Định nghĩa thực thể nhiệm vụ bằng `@dataclass` tinh gọn.
2. **Cú pháp hiện đại (Pattern Matching)**: Dùng `match ... case` với cú pháp phân rã danh sách (Sequence Unpacking) để định tuyến lệnh người dùng gõ vào.
3. **Lưu trữ dữ liệu bền vững**: Sử dụng thư viện `pathlib.Path` và `json` để ghi nhớ dữ liệu vĩnh viễn trên ổ cứng, hỗ trợ tiếng Việt có dấu (`utf-8`).
4. **Kiểu dữ liệu tĩnh (Type Annotations)**: Ràng buộc kiểu dữ liệu bằng `Literal` và Type Aliases để bắt lỗi sớm.

---

## 🏗️ 2. Các Lệnh Mà Ứng Dụng Hỗ Trợ

| Cú pháp lệnh | Ý nghĩa đời thực | Ví dụ sử dụng |
| :--- | :--- | :--- |
| `THEM <tên> [ưu_tiên]` | Thêm việc mới vào bảng (Ưu tiên: `CAO`, `TRUNG_BINH`, `THAP`) | `THEM Học_Python_3.15 CAO` |
| `XEM` | Hiển thị toàn bộ danh sách công việc dạng bảng | `XEM` |
| `CAP_NHAT <id> <trạng_thái>` | Đổi trạng thái việc thành `TODO`, `IN_PROGRESS`, `DONE` | `CAP_NHAT 1 DONE` |
| `XOA <id>` | Gỡ bỏ một công việc đã hoàn tất khỏi bảng | `XOA 2` |

---

## 📥📤 3. Mã Nguồn & Kết Quả Chạy Thử Thực Tế

Dưới đây là mã nguồn trong file [02_mini_project_quan_ly_du_lieu_cli.py](02_mini_project_quan_ly_du_lieu_cli.py):

```python
import json
import tempfile
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Literal

type TrangThaiNhiemVu = Literal["TODO", "IN_PROGRESS", "DONE"]
type MucUuTien = Literal["CAO", "TRUNG_BINH", "THAP"]

UU_TIEN_HOP_LE: set[str] = {"CAO", "TRUNG_BINH", "THAP"}


@dataclass
class NhiemVu:
    id: int
    tieu_de: str
    uu_tien: MucUuTien = "TRUNG_BINH"
    trang_thai: TrangThaiNhiemVu = "TODO"


class QuanLyCongViecCLI:
    def __init__(self, duong_dan_file: Path) -> None:
        self.duong_dan_file = duong_dan_file
        self.danh_sach: list[NhiemVu] = []
        self._tai_du_lieu()

    def _tai_du_lieu(self) -> None:
        if self.duong_dan_file.exists():
            try:
                du_lieu_raw = json.loads(self.duong_dan_file.read_text(encoding="utf-8"))
                self.danh_sach = [NhiemVu(**item) for item in du_lieu_raw]
            except (json.JSONDecodeError, TypeError, OSError):
                self.danh_sach = []
        else:
            self.danh_sach = []

    def _luu_du_lieu(self) -> None:
        raw = [asdict(nv) for nv in self.danh_sach]
        self.duong_dan_file.write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8")

    def thuc_thi_lenh(self, lenh: list[str]) -> str:
        """Sử dụng Structural Pattern Matching để định tuyến và thực thi lệnh CLI."""
        match lenh:
            case ["THEM", tieu_de, *uu_tien]:
                muc_uu_tien = uu_tien[0] if uu_tien else "TRUNG_BINH"
                if muc_uu_tien not in UU_TIEN_HOP_LE:
                    return f"❌ Mức ưu tiên không hợp lệ: '{muc_uu_tien}'. Chỉ nhận: CAO, TRUNG_BINH, THAP"
                moi_id = (max([nv.id for nv in self.danh_sach], default=0)) + 1
                nv_moi = NhiemVu(id=moi_id, tieu_de=tieu_de, uu_tien=muc_uu_tien)  # type: ignore[arg-type]
                self.danh_sach.append(nv_moi)
                self._luu_du_lieu()
                return f"✅ Đã thêm nhiệm vụ #{nv_moi.id}: '{nv_moi.tieu_de}' (Ưu tiên: {nv_moi.uu_tien})"

            case ["CAP_NHAT", str(id_str), ("TODO" | "IN_PROGRESS" | "DONE") as trang_thai_moi]:
                try:
                    nv_id = int(id_str)
                    for nv in self.danh_sach:
                        if nv.id == nv_id:
                            nv.trang_thai = trang_thai_moi  # type: ignore
                            self._luu_du_lieu()
                            return f"🔄 Đã cập nhật nhiệm vụ #{nv_id} -> {trang_thai_moi}"
                    return f"❌ Không tìm thấy nhiệm vụ #{nv_id}"
                except ValueError:
                    return "❌ ID nhiệm vụ phải là số nguyên!"

            case ["XOA", str(id_str)]:
                try:
                    nv_id = int(id_str)
                    ban_dau = len(self.danh_sach)
                    self.danh_sach = [nv for nv in self.danh_sach if nv.id != nv_id]
                    if len(self.danh_sach) < ban_dau:
                        self._luu_du_lieu()
                        return f"🗑️ Đã xóa thành công nhiệm vụ #{nv_id}"
                    return f"❌ Không tìm thấy nhiệm vụ #{nv_id} để xóa"
                except ValueError:
                    return "❌ ID nhiệm vụ phải là số nguyên!"

            case ["XEM"]:
                if not self.danh_sach:
                    return "📋 Danh sách nhiệm vụ hiện đang rỗng."
                dong_xem = ["📋 DANH SÁCH NHIỆM VỤ HIỆN CÓ:"]
                for nv in self.danh_sach:
                    dong_xem.append(f"  [{nv.id}] {nv.tieu_de:<30} | {nv.uu_tien:<10} | [{nv.trang_thai}]")
                return "\n".join(dong_xem)

            case _:
                return f"❓ Lệnh không hợp lệ: {' '.join(lenh)}. Cú pháp hỗ trợ: THEM, CAP_NHAT, XOA, XEM"
```

### Chạy file thực thi:
```bash
python 09_Thuc_Hanh_Va_Du_An_Mau/02_mini_project_quan_ly_du_lieu_cli.py
```

### Kết quả hiển thị:
```text
======================================================================
🚀 BÀI 09_02: MINI PROJECT - HỆ THỐNG QUẢN LÝ NHIỆM VỤ CLI
======================================================================

--- BẮT ĐẦU CHUỖI MÔ PHỎNG LỆNH CLI CÓ INPUT & OUTPUT ---

[Lệnh 1]
--- INPUT --- : THEM Học_Python_3.15_Nâng_Cao CAO
--- OUTPUT ---:
✅ Đã thêm nhiệm vụ #1: 'Học_Python_3.15_Nâng_Cao' (Ưu tiên: CAO)

[Lệnh 2]
--- INPUT --- : THEM Viết_Unit_Test_Pytest TRUNG_BINH
--- OUTPUT ---:
✅ Đã thêm nhiệm vụ #2: 'Viết_Unit_Test_Pytest' (Ưu tiên: TRUNG_BINH)

[Lệnh 3]
--- INPUT --- : THEM Đọc_Sách_Clean_Code THAP
--- OUTPUT ---:
✅ Đã thêm nhiệm vụ #3: 'Đọc_Sách_Clean_Code' (Ưu tiên: THAP)

[Lệnh 4]
--- INPUT --- : XEM
--- OUTPUT ---:
📋 DANH SÁCH NHIỆM VỤ HIỆN CÓ:
  [1] Học_Python_3.15_Nâng_Cao       | CAO        | [TODO]
  [2] Viết_Unit_Test_Pytest          | TRUNG_BINH | [TODO]
  [3] Đọc_Sách_Clean_Code            | THAP       | [TODO]

[Lệnh 5]
--- INPUT --- : CAP_NHAT 1 IN_PROGRESS
--- OUTPUT ---:
🔄 Đã cập nhật nhiệm vụ #1 -> IN_PROGRESS

[Lệnh 6]
--- INPUT --- : CAP_NHAT 2 DONE
--- OUTPUT ---:
🔄 Đã cập nhật nhiệm vụ #2 -> DONE

[Lệnh 7]
--- INPUT --- : XOA 3
--- OUTPUT ---:
🗑️ Đã xóa thành công nhiệm vụ #3

[Lệnh 8]
--- INPUT --- : XEM
--- OUTPUT ---:
📋 DANH SÁCH NHIỆM VỤ HIỆN CÓ:
  [1] Học_Python_3.15_Nâng_Cao       | CAO        | [IN_PROGRESS]
  [2] Viết_Unit_Test_Pytest          | TRUNG_BINH | [DONE]

======================================================================
✅ Hoàn tất dự án thực hành Capstone Project!
======================================================================
```

---

## ⚠️ 4. Cạm Bẫy & Lỗi Sai Người Mới Học Hay Gặp

### ⚠️ Bẫy 1: Quên `ensure_ascii=False` và `encoding="utf-8"` khiến tiếng Việt bị lỗi font
```python
# ❌ LỖI: Tiếng Việt bị biến thành ký tự Unicode loằng ngoằng \u0111\u00e3
json.dumps(data) 
# File json sẽ chứa: "\u0110\u1ecdc s\u00e1ch"

# ✅ CÁCH SỬA ĐÚNG:
json.dumps(data, ensure_ascii=False, indent=2)
# File json sẽ chứa chữ tiếng Việt đẹp mắt: "Đọc sách"
```

### ⚠️ Bẫy 2: So sánh chuỗi với số nguyên (`nv.id == id_str`)
Người dùng nhập lệnh từ bàn phím luôn là kiểu `str` (chuỗi `"1"`). Trong khi `nv.id` là kiểu `int` (`1`).  
Trong Python: `"1" == 1` luôn là `False`! Do đó phải luôn bọc trong `int(id_str)` và dùng `try ... except ValueError` để bắt lỗi khi người dùng vô tình gõ chữ cái.

### ⚠️ Bẫy 3: Gây `IndexError` khi người dùng nhập thiếu tham số
Nếu dùng kiểu cũ: `lenh[1]` khi người dùng chỉ gõ mỗi chữ `"THEM"`, chương trình sẽ sập ngay vì `IndexError`. Bằng cách dùng `match lenh:` với `case ["THEM", tieu_de, *uu_tien]:`, Python tự động kiểm tra số lượng phần tử một cách an toàn tuyệt đối!

---

## 📝 5. Bài Tập Tự Luyện Kèm Lời Giải Chi Tiết

### 📌 Bài tập 1: Thêm lệnh tìm kiếm nhiệm vụ theo từ khóa (`TIM <tu_khoa>`)
Hãy mở rộng hàm `thuc_thi_lenh` để hỗ trợ lệnh: `TIM <tu_khoa>`. Chương trình sẽ tìm và liệt kê tất cả các nhiệm vụ mà tiêu đề có chứa từ khóa đó (không phân biệt chữ hoa, chữ thường).

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
# Thêm nhánh này vào match lenh:
case ["TIM", tu_khoa]:
    ket_qua = [
        nv for nv in self.danh_sach 
        if tu_khoa.lower() in nv.tieu_de.lower()
    ]
    if not ket_qua:
        return f"🔍 Không tìm thấy nhiệm vụ nào chứa từ khóa: '{tu_khoa}'"
    
    dong_xem = [f"🔍 KẾT QUẢ TÌM KIẾM '{tu_khoa}':"]
    for nv in ket_qua:
        dong_xem.append(f"  [{nv.id}] {nv.tieu_de:<30} | {nv.uu_tien:<10} | [{nv.trang_thai}]")
    return "\n".join(dong_xem)
```
</details>

---

### 📌 Bài tập 2: Thêm lệnh thống kê tổng số lượng nhiệm vụ theo trạng thái (`THONG_KE`)
Hãy thêm lệnh `THONG_KE` để hiển thị:
- Tổng số việc: X
- Việc cần làm (TODO): A
- Việc đang làm (IN_PROGRESS): B
- Việc đã xong (DONE): C

<details>
<summary>👉 Bấm vào đây để xem lời giải chi tiết</summary>

```python
# Thêm `from collections import Counter` ở đầu file, sau đó thêm nhánh này vào match lenh:
case ["THONG_KE"]:
    dem = Counter(nv.trang_thai for nv in self.danh_sach)
    tong = len(self.danh_sach)
    return (
        f"📊 BÁO CÁO TIẾN ĐỘ:\n"
        f"  * Tổng số công việc : {tong}\n"
        f"  * Cần làm (TODO)     : {dem.get('TODO', 0)}\n"
        f"  * Đang làm (IN_PROG) : {dem.get('IN_PROGRESS', 0)}\n"
        f"  * Đã xong (DONE)     : {dem.get('DONE', 0)}"
    )
```
</details>

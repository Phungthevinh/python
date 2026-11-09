"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 04_Ngoai_Le_Va_Tep_Tin
Bài học: 02_lam_viec_voi_file_va_pathlib.py
Tags: #file_io #pathlib #json #csv #encoding #utf8
Cấp độ: Trung cấp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Sử dụng thư viện hướng đối tượng `pathlib.Path` thay thế cho module `os.path` cũ.
2. Đọc ghi tệp văn bản chuẩn mã hóa `encoding="utf-8"` chống lỗi font.
3. Đọc, ghi và phân tích dữ liệu có cấu trúc JSON và CSV.
4. Quản lý thư mục, tạo đường dẫn an toàn đa nền tảng (Windows/macOS/Linux).
"""

import json
import csv
import tempfile
from pathlib import Path


def demo_pathlib_va_text() -> None:
    """
    Minh họa Pathlib và đọc ghi file Text.
    """
    print("\n--- 1. PATHLIB VÀ GHI FILE TEXT ---")
    
    # Tạo thư mục tạm thời để thực hành
    thu_muc_tam = Path(tempfile.gettempdir()) / "khoa_hoc_python_demo"
    thu_muc_tam.mkdir(parents=True, exist_ok=True)
    tep_tin = thu_muc_tam / "ghi_chu.txt"

    noi_dung_ghi = "Xin chào Python 3.15!\nLập trình hướng tương lai."

    print("--- INPUT ---")
    print(f"Đường dẫn: {tep_tin}")
    print(f"Nội dung cần ghi:\n{noi_dung_ghi}")

    # Ghi file với pathlib
    tep_tin.write_text(noi_dung_ghi, encoding="utf-8")

    print("--- OUTPUT ---")
    noi_dung_doc = tep_tin.read_text(encoding="utf-8")
    print(f"Nội dung đọc lại từ đĩa:\n{noi_dung_doc}")
    print(f"Tên file (stem): {tep_tin.stem} | Đuôi mở rộng: {tep_tin.suffix}")


def demo_json_va_csv() -> None:
    """
    Minh họa xử lý JSON và CSV.
    """
    print("\n--- 2. LÀM VIỆC VỚI JSON VÀ CSV ---")
    
    du_lieu_nguoi_dung = [
        {"id": 1, "ten": "Hoàng", "vai_tro": "Developer", "diem": 95},
        {"id": 2, "ten": "Linh",  "vai_tro": "Designer",  "diem": 92},
    ]

    print("--- INPUT ---: Danh sách Python dicts")
    for u in du_lieu_nguoi_dung:
        print(f"  * {u}")

    print("--- OUTPUT ---")
    # 1. Chuyển sang JSON string định dạng đẹp
    json_string = json.dumps(du_lieu_nguoi_dung, ensure_ascii=False, indent=2)
    print(f"Chuỗi JSON được tuần tự hóa (Serialized):\n{json_string}")

    # 2. Đọc lại từ JSON (Deserialized)
    du_lieu_khoi_phuc = json.loads(json_string)
    print(f"Khôi phục thành công {len(du_lieu_khoi_phuc)} đối tượng từ JSON.")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 04_02: THAO TÁC FILE VỚI PATHLIB, JSON VÀ CSV")
    print("=" * 70)
    demo_pathlib_va_text()
    demo_json_va_csv()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


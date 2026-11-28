"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 09_Thuc_Hanh_Va_Du_An_Mau
Bài học: 02_mini_project_quan_ly_du_lieu_cli.py
Tags: #capstone_project #cli #dataclass #match_case #pathlib #json_storage
Cấp độ: Dự án Thực hành Tổng hợp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Xây dựng một ứng dụng dòng lệnh CLI hoàn chỉnh tích hợp toàn bộ kiến thức:
   - Hướng đối tượng OOP và `@dataclass`.
   - Structural Pattern Matching `match ... case`.
   - Lưu trữ dữ liệu lâu bền với `pathlib.Path` và `json`.
   - Xử lý ngoại lệ, Type Annotations và chuẩn PEP 8.
2. Chạy kịch bản mô phỏng tự động đầy đủ INPUT/OUTPUT với tệp lưu trữ tạm an toàn.
"""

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


def main() -> None:
    print("=" * 70)
    print("🚀 BÀI 09_02: MINI PROJECT - HỆ THỐNG QUẢN LÝ NHIỆM VỤ CLI")
    print("=" * 70)

    # Khởi tạo tệp lưu trữ tạm
    file_luu_tru = Path(tempfile.gettempdir()) / "nhiem_vu_db.json"
    if file_luu_tru.exists():
        file_luu_tru.unlink()  # Reset tệp sạch sẽ cho mỗi lần chạy demo

    app = QuanLyCongViecCLI(file_luu_tru)

    # Kịch bản mô phỏng tương tác CLI
    kich_ban_lenh = [
        ["THEM", "Học_Python_3.15_Nâng_Cao", "CAO"],
        ["THEM", "Viết_Unit_Test_Pytest", "TRUNG_BINH"],
        ["THEM", "Đọc_Sách_Clean_Code", "THAP"],
        ["XEM"],
        ["CAP_NHAT", "1", "IN_PROGRESS"],
        ["CAP_NHAT", "2", "DONE"],
        ["XOA", "3"],
        ["XEM"]
    ]

    print("\n--- BẮT ĐẦU CHUỖI MÔ PHỎNG LỆNH CLI CÓ INPUT & OUTPUT ---")
    for buoc, lenh in enumerate(kich_ban_lenh, start=1):
        print(f"\n[Lệnh {buoc}]")
        print(f"--- INPUT --- : {' '.join(lenh)}")
        phan_hoi = app.thuc_thi_lenh(lenh)
        print(f"--- OUTPUT ---:\n{phan_hoi}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất dự án thực hành Capstone Project!")
    print("=" * 70)


if __name__ == "__main__":
    main()


"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 12_Bao_Mat_Va_Cryptography
Bài học: 02_phong_chong_lo_hong_web_va_injection.py
Tags: #security #code_injection #eval_is_evil #ast_literal_eval #path_traversal
Cấp độ: Nâng cao đến Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu hiểm họa khôn lường của hàm `eval()` và `exec()` (Code Injection Vulnerability).
2. Thay thế an toàn bằng `ast.literal_eval()` để phân tích chuỗi dữ liệu mà không sợ bị hack.
3. Phòng chống tấn công duyệt thư mục (Path Traversal Attack) bằng `pathlib.Path.resolve()`.
"""

import ast
from pathlib import Path
import tempfile


# 1. PHÒNG CHỐNG CODE INJECTION (HÀM EVAL vs AST.LITERAL_EVAL)
def phan_tich_chuoi_an_toan(chuoi_nguoi_dung: str) -> dict | list | int | float | None:
    """
    Kẻ xấu có thể nhập chuỗi độc hại: "__import__('os').system('rmdir /s /q C:\\')"
    Nếu dùng eval(), máy tính của bạn sẽ bị xóa sạch ổ đĩa!
    Dùng ast.literal_eval() chỉ cho phép phân tích cú pháp dữ liệu thuần túy (list, dict, số).
    """
    try:
        return ast.literal_eval(chuoi_nguoi_dung)
    except (ValueError, SyntaxError) as e:
        print(f"  ❌ Phát hiện chuỗi không hợp lệ hoặc chứa mã độc: {e}")
        return None


# 2. PHÒNG CHỐNG PATH TRAVERSAL (TẤN CÔNG DUYỆT THƯ MỤC)
def doc_tep_tin_an_toan(thu_muc_goc: Path, ten_tep_yeu_cau: str) -> str:
    """
    Kẻ xấu có thể truyền: "../../Windows/System32/drivers/etc/hosts" hoặc "../../../mat_khau.txt"
    để đọc trộm các file bí mật bên ngoài thư mục cho phép.
    """
    # 1. Tạo đường dẫn tuyệt đối chuẩn hóa (Resolved path)
    duong_dan_dich = (thu_muc_goc / ten_tep_yeu_cau).resolve()

    # 2. Kiểm tra xem file có thực sự nằm BÊN TRONG thư mục gốc cho phép hay không
    try:
        # Trong Python 3.9+, dùng is_relative_to()
        if not duong_dan_dich.is_relative_to(thu_muc_goc.resolve()):
            return "🚨 CẢNH BÁO BẢO MẬT: Phát hiện tấn công Path Traversal! Từ chối truy cập."
    except AttributeError:
        # Fallback cho phiên bản cũ
        if str(thu_muc_goc.resolve()) not in str(duong_dan_dich):
            return "🚨 CẢNH BÁO BẢO MẬT: Phát hiện tấn công Path Traversal!"

    if duong_dan_dich.exists() and duong_dan_dich.is_file():
        return duong_dan_dich.read_text(encoding="utf-8")
    return f"Không tìm thấy tệp {ten_tep_yeu_cau}"


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 12_02: PHÒNG CHỐNG CÁC LỖ HỔNG BẢO MẬT PHỔ BIẾN TRONG PYTHON")
    print("=" * 70)

    # 1. Demo ast.literal_eval
    print("\n--- 1. PHÒNG CHỐNG CODE INJECTION (EVAL LÀ HIỂM HỌA) ---")
    chuoi_hop_le = "{'role': 'user', 'permissions': ['read']}"
    chuoi_doc_hai = "__import__('os').system('echo HACKED')"

    print(f"--- INPUT 1 ---: Chuỗi an toàn: {chuoi_hop_le}")
    res1 = phan_tich_chuoi_an_toan(chuoi_hop_le)
    print(f"--- OUTPUT 1 ---: Phân tích thành công: {res1} (Kiểu: {type(res1).__name__})")

    print(f"\n--- INPUT 2 ---: Chuỗi chứa mã độc: {chuoi_doc_hai}")
    print("--- OUTPUT 2 ---:")
    res2 = phan_tich_chuoi_an_toan(chuoi_doc_hai)
    print(f"  * Kết quả: {res2} (Mã độc bị vô hiệu hóa an toàn 100%!)")

    # 2. Demo Path Traversal
    print("\n--- 2. PHÒNG CHỐNG TẤN CÔNG DUYỆT THƯ MỤC (PATH TRAVERSAL) ---")
    thu_muc_app = Path(tempfile.gettempdir()) / "sandbox_demo"
    thu_muc_app.mkdir(parents=True, exist_ok=True)
    (thu_muc_app / "baocao.txt").write_text("Dữ liệu báo cáo công khai.", encoding="utf-8")

    ten_file_hop_le = "baocao.txt"
    ten_file_tan_cong = "../../Windows/win.ini"

    print(f"--- INPUT ---: Yêu cầu file '{ten_file_hop_le}' và '{ten_file_tan_cong}'")
    print("--- OUTPUT ---:")
    print(f"  * Đọc file hợp lệ: {doc_tep_tin_an_toan(thu_muc_app, ten_file_hop_le)}")
    print(f"  * Đọc file tấn công: {doc_tep_tin_an_toan(thu_muc_app, ten_file_tan_cong)}")

    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()


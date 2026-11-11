"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 00_Tong_Quan_Va_Moi_Truong
Bài học: 03_chay_chuong_trinh_dau_tien.py
Tags: #hello_world #sys_info #environment #input_output #standard_io #sep_end
Cấp độ: Cơ bản
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu cách một file mã nguồn Python được biên dịch sang bytecode và thực thi.
2. Nắm vững luồng xuất nhập dữ liệu cơ bản (Standard Input / Standard Output).
3. Làm chủ các tham số hữu ích của print: sep (phân cách) và end (kết thúc dòng).
4. Đọc hiểu thông tin môi trường hệ thống (Python Version, OS, Path).
5. Chuẩn hóa phong cách viết code có hàm main và cấu trúc if __name__ == '__main__'.
"""

import sys
import platform
import datetime


def kiem_tra_thong_tin_moi_truong() -> dict[str, str]:
    """
    Thu thập thông tin hệ thống và phiên bản Python đang vận hành.
    
    === BÀI TOÁN MINH HỌA ===
    INPUT: Hệ thống runtime hiện tại.
    OUTPUT: Dictionary chứa chi tiết phiên bản Python, OS và kiến trúc CPU.
    """
    thong_tin = {
        "Python Version": sys.version.split()[0],
        "Platform / OS": platform.system() + " " + platform.release(),
        "Architecture": platform.machine(),
        "Executable Path": sys.executable,
        "Current Time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return thong_tin


def xu_ly_chao_mung(ho_ten: str, nam_sinh: int) -> str:
    """
    Hàm mẫu xử lý dữ liệu đầu vào và trả về chuỗi chào mừng đã định dạng.
    
    === BÀI TOÁN MINH HỌA ===
    INPUT:
        - ho_ten: "Lê Bảo Ngọc" (str)
        - nam_sinh: 2003 (int)
    OUTPUT:
        - "Chào mừng Lê Bảo Ngọc (23 tuổi) đến với thế giới Python 3.15!" (str)
    """
    nam_hien_tai = datetime.datetime.now().year
    tuoi = nam_hien_tai - nam_sinh
    return f"Chào mừng {ho_ten} ({tuoi} tuổi) đến với thế giới Python {sys.version_info.major}.{sys.version_info.minor}!"


def demo_tuy_bien_print() -> None:
    """
    Minh họa các tham số nâng cao của hàm print(): sep và end.
    """
    print("\n[PHẦN 3: TÙY BIẾN HÀM PRINT VỚI SEP VÀ END]")
    
    print("--- INPUT ---")
    print("In các thành phần ngày tháng với sep='-' và tiến trình tải với end=''")
    
    print("--- OUTPUT ---")
    # Sử dụng sep để phân tách các đối số
    print("  * Ngày tháng năm (sep='-') : ", end="")
    print("2026", "11", "11", sep="-")

    # Sử dụng end để không xuống dòng
    print("  * Mô phỏng tải dữ liệu (end=''): ", end="")
    print("[10%]", end="...")
    print("[50%]", end="...")
    print("[100%] -> Hoàn tất!")


def main():
    print("=" * 70)
    print("🚀 BÀI 03: KHỞI ĐỘNG CHƯƠNG TRÌNH PYTHON ĐẦU TIÊN")
    print("=" * 70)

    # 1. Hiển thị thông số môi trường
    print("\n[PHẦN 1: THÔNG TIN HỆ THỐNG VÀ THÔNG DỊCH VIÊN PYTHON]")
    env_data = kiem_tra_thong_tin_moi_truong()
    for k, v in env_data.items():
        print(f"  * {k:<18}: {v}")

    # 2. Minh họa Input / Output chuẩn
    print("\n[PHẦN 2: MINH HỌA INPUT VÀ OUTPUT TRONG PYTHON]")
    
    # Kịch bản dữ liệu mẫu (Static simulation)
    test_name = "Lê Bảo Ngọc"
    test_birth_year = 2003

    print("\n--- INPUT (DỮ LIỆU ĐẦU VÀO) ---")
    print(f"  * Họ và tên : '{test_name}'")
    print(f"  * Năm sinh  : {test_birth_year}")

    ket_qua = xu_ly_chao_mung(test_name, test_birth_year)

    print("\n--- OUTPUT (KẾT QUẢ XUẤT RA) ---")
    print(f"  * Kết quả xử lý: {ket_qua}")

    # 3. Tùy biến hàm print
    demo_tuy_bien_print()

    # 4. Kịch bản minh họa tương tác tùy chọn
    print("\n[PHẦN 4: ĐỐI CHIẾU PHIÊN BẢN PYTHON 3.15]")
    major, minor, micro = sys.version_info.major, sys.version_info.minor, sys.version_info.micro
    print(f"  * Phiên bản bạn đang chạy: {major}.{minor}.{micro}")
    if (major, minor) >= (3, 15):
        print("  -> Bạn đang sử dụng đúng chuẩn Python 3.15 trở lên của khóa học!")
    else:
        print("  -> Khuyến nghị: Nâng cấp lên Python 3.15 để trải nghiệm trọn vẹn mọi tính năng.")

    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 03! Hãy tiếp tục với thư mục 01_Co_Ban_Core_Syntax.")
    print("=" * 70)


if __name__ == "__main__":
    main()

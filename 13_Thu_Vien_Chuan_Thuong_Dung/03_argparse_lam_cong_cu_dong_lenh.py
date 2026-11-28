"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 13_Thu_Vien_Chuan_Thuong_Dung
Bài học: 03_argparse_lam_cong_cu_dong_lenh.py
Tags: #argparse #cli #command_line #sys_argv #subparser #flag
Cấp độ: Chuyên nghiệp
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu cách xây dựng công cụ dòng lệnh (CLI tool) chuyên nghiệp như git, docker.
2. Dùng ArgumentParser xử lý tham số vị trí (Positional) và cờ tùy chọn (Optional).
3. Ép kiểu tham số (type=int), giới hạn lựa chọn (choices), cờ bật tắt (action='store_true').
4. Xây dựng phân nhánh lệnh con (Subparsers) như: app run, app backup.
"""

import argparse


def tao_trinh_phan_tich():
    """Khởi tạo cấu trúc các tham số CLI"""
    parser = argparse.ArgumentParser(
        prog="quan_ly_du_an",
        description="Công cụ CLI dòng lệnh mẫu chuẩn Python",
        epilog="Gõ 'quan_ly_du_an <lenh> --help' để xem hướng dẫn chi tiết từng lệnh."
    )

    # Khởi tạo nhánh lệnh con (Subparsers)
    subparsers = parser.add_subparsers(dest="lenh_con", help="Các lệnh chức năng")

    # --- LỆNH 1: 'chao' (Chào hỏi người dùng) ---
    parser_chao = subparsers.add_parser("chao", help="Gửi lời chào tới ai đó")
    # Tham số vị trí (Bắt buộc)
    parser_chao.add_argument("ten", type=str, help="Họ và tên người nhận")
    # Tham số tùy chọn có giá trị mặc định
    parser_chao.add_argument("-t", "--tuoi", type=int, default=18, help="Tuổi (mặc định: 18)")
    # Cờ bật tắt True/False
    parser_chao.add_argument("--trang-trong", action="store_true", help="Chào theo phong cách trang trọng")

    # --- LỆNH 2: 'xuat-file' (Xuất báo cáo) ---
    parser_xuat = subparsers.add_parser("xuat-file", help="Xuất báo cáo dữ liệu")
    parser_xuat.add_argument("duong_dan", type=str, help="Đường dẫn file đích")
    # Giới hạn các lựa chọn hợp lệ (Choices)
    parser_xuat.add_argument(
        "--dinh-dang",
        choices=["json", "csv", "xlsx"],
        default="json",
        help="Định dạng xuất file (json/csv/xlsx)"
    )

    return parser


def xu_ly_lenh(args: argparse.Namespace):
    """Hàm điều phối thực thi nghiệp vụ dựa vào tham số đã phân tích"""
    if args.lenh_con == "chao":
        if args.trang_trong:
            print(f"  👔 Kính gửi ông/bà {args.ten} ({args.tuoi} tuổi), chúc một ngày tốt lành!")
        else:
            print(f"  👋 Chào {args.ten}! Năm nay {args.tuoi} tuổi rồi hả?")

    elif args.lenh_con == "xuat-file":
        print(f"  💾 Đang xuất báo cáo ra file '{args.duong_dan}' với định dạng: {args.dinh_dang.upper()}...")

    else:
        print("  ⚠️ Không có lệnh nào được chọn! Mời dùng cờ --help để xem hướng dẫn.")


def main():
    print("=" * 70)
    print("BÀI 03: XÂY DỰNG CÔNG CỤ DÒNG LỆNH CHUYÊN NGHIỆP VỚI ARGPARSE")
    print("=" * 70)

    parser = tao_trinh_phan_tich()

    # GIẢ LẬP TRUYỀN THAM SỐ DÒNG LỆNH ĐỂ SCRIPT CHẠY ĐỘC LẬP TỰ ĐỘNG:
    print("\n[THỰC THI 1: Chạy lệnh 'chao' cơ bản]")
    args_1 = parser.parse_args(["chao", "Văn An"])
    xu_ly_lenh(args_1)

    print("\n[THỰC THI 2: Chạy lệnh 'chao' có cờ --tuoi và --trang-trong]")
    args_2 = parser.parse_args(["chao", "Nguyễn Văn An", "--tuoi", "28", "--trang-trong"])
    xu_ly_lenh(args_2)

    print("\n[THỰC THI 3: Chạy lệnh 'xuat-file' với --dinh-dang csv]")
    args_3 = parser.parse_args(["xuat-file", "bao_cao_doanh_thu.csv", "--dinh-dang", "csv"])
    xu_ly_lenh(args_3)

    print("\n[THỰC THI 4: Hiển thị bảng trợ giúp tự động sinh ra (--help)]")
    print("-" * 50)
    parser.print_help()

    print("\n" + "=" * 70)
    print("HOÀN TẤT BÀI 03 ARGPARSE!")
    print("=" * 70)


if __name__ == "__main__":
    main()


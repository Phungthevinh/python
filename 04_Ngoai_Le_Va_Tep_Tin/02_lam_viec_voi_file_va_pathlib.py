"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 04_Ngoai_Le_Va_Tep_Tin
Bài học: 02_lam_viec_voi_file_va_pathlib.py
Tags: #file_io #pathlib #path #glob #rglob #utf8 #filesystem
Cấp độ: Từ cơ bản đến Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Sử dụng thư viện hướng đối tượng `pathlib.Path` thay thế hoàn toàn cho module `os.path` cũ.
2. Ghép nối đường dẫn trực quan bằng toán tử `/` tương thích mọi hệ điều hành.
3. Bóc tách các thành phần đường dẫn: name, stem, suffix, parent, parts.
4. Đọc/Ghi nhanh tệp văn bản chuẩn mã hóa `encoding="utf-8"` trong 1 dòng lệnh.
5. Tạo thư mục đa cấp với `.mkdir(parents=True, exist_ok=True)`.
6. Tìm kiếm tệp mẫu bằng `.glob()` và tìm kiếm đệ quy toàn thư mục con bằng `.rglob()`.
7. Thu thập thông tin tệp bằng `.stat()` và dọn dẹp tệp an toàn bằng `.unlink(missing_ok=True)`.
==============================================================================
"""

import tempfile
from pathlib import Path


def demo_khoi_tao_va_thanh_phan_path() -> None:
    """Minh họa khởi tạo Path và bóc tách các thuộc tính."""
    print("\n--- 1. KHỞI TẠO ĐƯỜNG DẪN VÀ BÓC TÁCH THÀNH PHẦN ---")

    # Tạo một đường dẫn mẫu đa nền tảng
    duong_dan_mau = Path("D:/HocTap/Python/du_an/bao_cao.final.pdf")

    print(f"  * Đường dẫn gốc (Path object) : {duong_dan_mau}")
    print(f"  * Tên tệp đầy đủ (.name)      : {duong_dan_mau.name}")
    print(f"  * Tên tệp bỏ đuôi (.stem)     : {duong_dan_mau.stem}")
    print(f"  * Phần mở rộng (.suffix)      : {duong_dan_mau.suffix}")
    print(f"  * Tất cả các đuôi (.suffixes) : {duong_dan_mau.suffixes}")
    print(f"  * Thư mục cha (.parent)       : {duong_dan_mau.parent}")
    print(f"  * Thư mục ông nội (.parents[1]): {duong_dan_mau.parents[1]}")
    print(f"  * Các mảnh đường dẫn (.parts) : {duong_dan_mau.parts}")

    # Biến đổi đường dẫn
    print("\n--- 2. BIẾN ĐỔI ĐƯỜNG DẪN LINH HOẠT ---")
    doi_duoi = duong_dan_mau.with_suffix(".docx")
    doi_ten = duong_dan_mau.with_name("tong_ket_nam.xlsx")
    print(f"  * Đổi đuôi sang .docx (.with_suffix) : {doi_duoi}")
    print(f"  * Đổi tên file mới (.with_name)      : {doi_ten}")


def demo_thao_tac_tep_va_thu_muc() -> None:
    """Minh họa tạo thư mục, ghi đọc file và tìm kiếm glob."""
    print("\n--- 3. THAO TÁC THƯ MỤC, ĐỌC GHI TỆP VÀ TÌM KIẾM GLOB ---")

    # Sử dụng thư mục tạm để chạy thử nghiệm an toàn không lưu rác
    with tempfile.TemporaryDirectory() as thu_muc_tam_str:
        goc = Path(thu_muc_tam_str)
        print(f"  * Thư mục nháp thử nghiệm: {goc}")

        # 1. Tạo cấu trúc thư mục con đa tầng: goc/baocao/thang_11
        thu_muc_con = goc / "baocao" / "thang_11"
        thu_muc_con.mkdir(parents=True, exist_ok=True)
        print(f"  * Đã tạo thư mục đa tầng: {thu_muc_con} | is_dir() = {thu_muc_con.is_dir()}")

        # 2. Ghi các tệp văn bản mẫu vào các thư mục
        tep_1 = thu_muc_con / "doanh_thu.txt"
        tep_1.write_text("Doanh thu tháng 11: 150,000,000 VND\nTrạng thái: Đạt chỉ tiêu!", encoding="utf-8")

        tep_2 = thu_muc_con / "chi_phi.txt"
        tep_2.write_text("Chi phí vận hành: 45,000,000 VND", encoding="utf-8")

        tep_3 = goc / "ghi_chu_chung.md"
        tep_3.write_text("# Sổ tay dự án\nHọc tập Python 3.15 chuẩn mực.", encoding="utf-8")

        # 3. Đọc lại nội dung tệp
        print("\n--- Đọc nội dung tệp doanh_thu.txt ---")
        noi_dung = tep_1.read_text(encoding="utf-8")
        print(noi_dung)

        # 4. Kiểm tra thông tin kích thước tệp (.stat())
        thong_tin = tep_1.stat()
        print(f"  * Dung lượng tệp: {thong_tin.st_size} bytes")

        # 4.1 Sao chép và di chuyển tệp trực tiếp với Path.copy() / Path.move() (Python 3.14+)
        thu_muc_backup = goc / "backup"
        thu_muc_backup.mkdir(exist_ok=True)
        tep_sao = tep_1.copy(thu_muc_backup / "doanh_thu_backup.txt")
        print(f"  * Copy bằng Path.copy() (3.14+): {tep_sao.name} | exists() = {tep_sao.exists()}")
        tep_dich = tep_sao.move(thu_muc_backup / "doanh_thu_archive.txt")
        print(f"  * Move bằng Path.move() (3.14+): {tep_dich.name} | exists() = {tep_dich.exists()}")

        # 5. Tìm kiếm tệp với .glob() (cấp thư mục hiện tại)
        print("\n--- Tìm kiếm với .glob('*.txt') trong thư mục thang_11 ---")
        for f in thu_muc_con.glob("*.txt"):
            print(f"  [Tìm thấy]: {f.name} (kích thước: {f.stat().st_size} bytes)")

        # 6. Tìm kiếm đệ quy toàn bộ thư mục con với .rglob()
        print("\n--- Tìm kiếm đệ quy .rglob('*.txt') từ thư mục gốc ---")
        for f in goc.rglob("*.txt"):
            print(f"  [Đệ quy tìm thấy]: {f.relative_to(goc)}")

        # 7. Xóa tệp an toàn với .unlink(missing_ok=True)
        tep_1.unlink(missing_ok=True)
        print(f"  * Đã xóa {tep_1.name}. Kiểm tra tồn tại: {tep_1.exists()}")


def main() -> None:
    print("=" * 75)
    print("📘 BÀI HỌC: LÀM VIỆC VỚI TỆP TIN VÀ THƯ VIỆN PATHLIB HIỆN ĐẠI")
    print("=" * 75)

    demo_khoi_tao_va_thanh_phan_path()
    demo_thao_tac_tep_va_thu_muc()

    print("\n" + "=" * 75)
    print("✅ BÀI HỌC HOÀN THÀNH: Bạn đã làm chủ 100% Pathlib trong Python!")
    print("=" * 75)


if __name__ == "__main__":
    main()

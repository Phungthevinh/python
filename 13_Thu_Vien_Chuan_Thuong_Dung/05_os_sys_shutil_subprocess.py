"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 13_Thu_Vien_Chuan_Thuong_Dung
Bài học: 05_os_sys_shutil_subprocess.py
Tags: #os #sys #shutil #subprocess #tempfile #environ #argv
Cấp độ: Cơ bản - Trung bình
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Đọc biến môi trường (os.environ) và thông tin hệ thống (sys, platform).
2. Copy / move / xóa thư mục bằng shutil - chỉ thao tác trong thư mục TẠM an toàn.
3. Chạy chương trình khác bằng subprocess.run an toàn (không shell=True).
4. Dùng capture_output, check, timeout và bắt lỗi đúng cách.
"""

import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def phan_os_sys() -> None:
    print("\n[PHẦN 1: OS VÀ SYS - HỎI MÁY 'BẠN LÀ AI?']")
    # os.environ giống một cuốn sổ ghi cấu hình do hệ điều hành giữ
    ten_bien = "BIEN_KHONG_TON_TAI_XYZ"
    print(f"  * os.environ.get('{ten_bien}')            : {os.environ.get(ten_bien)}")
    print(f"  * os.environ.get(..., 'mặc định')   : {os.environ.get(ten_bien, 'mặc định')}")
    os.environ["BAI_HOC"] = "05"  # chỉ có hiệu lực trong tiến trình này
    print(f"  * Sau khi gán os.environ['BAI_HOC']  : {os.environ['BAI_HOC']}")
    print(f"  * os.name                            : {os.name}")
    print(f"  * os.sep (dấu ngăn cách đường dẫn)   : {os.sep!r}")
    print(f"  * sys.argv (tên file + tham số)      : {[Path(sys.argv[0]).name] + sys.argv[1:]}")
    print(f"  * Số tham số truyền thêm             : {len(sys.argv) - 1}")
    print(f"  * platform.system()                  : {platform.system()}")
    print(f"  * Python >= 3.10 ?                   : {sys.version_info >= (3, 10)}")


def phan_shutil() -> None:
    print("\n[PHẦN 2: SHUTIL - COPY / MOVE / XÓA TRONG THƯ MỤC TẠM]")
    # TemporaryDirectory tự dọn sạch khi thoát khối with -> không lo xóa nhầm file thật
    with tempfile.TemporaryDirectory() as tmp:
        goc = Path(tmp) / "goc"
        goc.mkdir()
        (goc / "ghi_chu.txt").write_text("Xin chào shutil!", encoding="utf-8")
        print(f"  * Tạo thư mục tạm, file: {[p.name for p in goc.iterdir()]}")

        ban_sao = Path(tmp) / "ban_sao.txt"
        shutil.copy(goc / "ghi_chu.txt", ban_sao)
        print(f"  * shutil.copy        -> ban_sao.txt tồn tại: {ban_sao.exists()}")

        thu_muc_dich = Path(tmp) / "dich"
        shutil.copytree(goc, thu_muc_dich)
        print(f"  * shutil.copytree    -> dich chứa: {[p.name for p in thu_muc_dich.iterdir()]}")

        da_chuyen = Path(tmp) / "da_chuyen.txt"
        shutil.move(str(ban_sao), str(da_chuyen))
        print(f"  * shutil.move        -> ban_sao còn: {ban_sao.exists()}, da_chuyen có: {da_chuyen.exists()}")
        print(f"  * Nội dung da_chuyen : {da_chuyen.read_text(encoding='utf-8')}")

        shutil.rmtree(thu_muc_dich)
        print(f"  * shutil.rmtree      -> dich còn tồn tại: {thu_muc_dich.exists()}")
    print(f"  * Ra khỏi khối with -> thư mục tạm đã bị dọn: {not Path(tmp).exists()}")
    print(f"  * shutil.which('python') tìm thấy: {shutil.which('python') is not None}")


def phan_subprocess() -> None:
    print("\n[PHẦN 3: SUBPROCESS - NHỜ CHƯƠNG TRÌNH KHÁC LÀM VIỆC]")
    # Dùng chính Python đang chạy (sys.executable) để chắc chắn lệnh tồn tại.
    # Truyền lệnh dạng DANH SÁCH, không shell=True -> chống chèn lệnh độc hại.
    kq = subprocess.run(
        [sys.executable, "-c", "print('Xin chào từ tiến trình con')"],
        capture_output=True, text=True, encoding="utf-8", check=True, timeout=10,
    )
    print(f"  * returncode : {kq.returncode}")
    print(f"  * stdout     : {kq.stdout.strip()}")
    print(f"  * stderr     : {kq.stderr!r}")

    # Lệnh thất bại + check=True -> ném CalledProcessError
    try:
        subprocess.run(
            [sys.executable, "-c", "import sys; sys.exit(3)"],
            capture_output=True, text=True, check=True, timeout=10,
        )
    except subprocess.CalledProcessError as loi:
        print(f"  * check=True gặp lỗi: returncode = {loi.returncode}")

    # Không check -> tự đọc returncode
    kq2 = subprocess.run([sys.executable, "-c", "import sys; sys.exit(2)"], capture_output=True)
    print(f"  * Không check, returncode = {kq2.returncode}")

    # Quá thời gian -> TimeoutExpired
    try:
        subprocess.run([sys.executable, "-c", "import time; time.sleep(5)"], timeout=0.5)
    except subprocess.TimeoutExpired:
        print("  * timeout=0.5 giây: tiến trình ngủ 5 giây bị ngắt -> TimeoutExpired")

    # Không tìm thấy chương trình -> FileNotFoundError
    try:
        subprocess.run(["lenh_khong_ton_tai_xyz"], capture_output=True)
    except FileNotFoundError:
        print("  * Gọi lệnh không tồn tại -> FileNotFoundError")

    # Đầu vào người dùng độc hại vẫn an toàn vì chỉ là MỘT đối số
    nhap_vao = "abc; echo HACKED"
    kq3 = subprocess.run(
        [sys.executable, "-c", "import sys; print(sys.argv[1])", nhap_vao],
        capture_output=True, text=True, encoding="utf-8",
    )
    print(f"  * Đối số lạ được in nguyên văn (không bị chạy): {kq3.stdout.strip()}")


def phan_safe_file_operations() -> None:
    print("\n[PHẦN 4: THAO TÁC TỆP AN TOÀN (SAFE FILE OPERATIONS & ATOMIC WRITE)]")
    with tempfile.TemporaryDirectory() as tmp:
        tep_dich = Path(tmp) / "du_lieu_quan_trong.json"
        tep_dich.write_text('{"phien_ban": 1, "trang_thai": "goc"}', encoding="utf-8")
        print(f"  * Dữ liệu ban đầu: {tep_dich.read_text(encoding='utf-8')}")

        # Ghi nguyên tử (Atomic Write): Ghi ra file tạm rồi dùng os.replace để tráo đổi tức thì trong 1 thao tác cấp OS
        tep_tam = Path(tmp) / "du_lieu_quan_trong.tmp"
        du_lieu_moi = '{"phien_ban": 2, "trang_thai": "cap_nhat_an_toan"}'
        tep_tam.write_text(du_lieu_moi, encoding="utf-8")
        os.replace(tep_tam, tep_dich)  # Nguyên tử (Atomic) - không bao giờ để lại file hỏng nếu sập nguồn!

        print(f"  * Dữ liệu sau Atomic Write: {tep_dich.read_text(encoding='utf-8')}")

        # Kiểm tra dung lượng đĩa khả dụng trước khi ghi file lớn
        dung_luong = shutil.disk_usage(tmp)
        trong_gb = dung_luong.free / (1024 ** 3)
        print(f"  * Dung lượng ổ đĩa còn trống: {trong_gb:.1f} GB")


def main() -> None:
    print("=" * 70)
    print("🚀 BÀI 05: OS, SYS, SHUTIL, SUBPROCESS")
    print("=" * 70)
    phan_os_sys()
    phan_shutil()
    phan_subprocess()
    phan_safe_file_operations()
    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 05!")
    print("=" * 70)


if __name__ == "__main__":
    main()

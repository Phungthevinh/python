"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 13_Thu_Vien_Chuan_Thuong_Dung
Bài học: 04_math_random_statistics.py
Tags: #math #random #seed #secrets #statistics #decimal #fractions #round
Cấp độ: Cơ bản - Trung bình
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Dùng math cho căn bậc hai, làm tròn lên/xuống, lũy thừa, số pi.
2. Dùng random + seed để có kết quả ngẫu nhiên LẶP LẠI được; dùng secrets cho mật khẩu.
3. Dùng statistics để tính trung bình, trung vị, mode, độ lệch chuẩn.
4. Hiểu vì sao 0.1 + 0.2 != 0.3 và cách sửa bằng decimal / fractions.
5. Biết round() trong Python làm tròn "kiểu ngân hàng" (về số chẵn gần nhất).
"""

import math
import random
import secrets
import statistics
import string
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction


def phan_math() -> None:
    print("\n[PHẦN 1: MATH - MÁY TÍNH BỎ TÚI CỦA PYTHON]")
    # INPUT: các số cụ thể  ->  OUTPUT: kết quả của từng hàm
    print(f"  * math.sqrt(16)      = {math.sqrt(16)}")
    print(f"  * math.ceil(7.2)     = {math.ceil(7.2)}   (làm tròn LÊN)")
    print(f"  * math.floor(7.8)    = {math.floor(7.8)}   (làm tròn XUỐNG)")
    print(f"  * math.pow(2, 10)    = {math.pow(2, 10)}")
    print(f"  * math.pi            = {math.pi}")
    print(f"  * math.gcd(12, 18)   = {math.gcd(12, 18)}   (ước chung lớn nhất)")
    print(f"  * math.factorial(5)  = {math.factorial(5)}")
    # Ví dụ thực tế: 23 người cần ngồi xe 4 chỗ -> cần mấy xe?
    so_xe = math.ceil(23 / 4)
    print(f"  * 23 người, mỗi xe 4 chỗ -> cần {so_xe} xe")
    # Diện tích hình tròn bán kính 5
    dien_tich = math.pi * 5 ** 2
    print(f"  * Diện tích hình tròn r=5: {dien_tich:.2f}")


def phan_random() -> None:
    print("\n[PHẦN 2: RANDOM + SEED - NGẪU NHIÊN CÓ THỂ LẶP LẠI]")
    random.seed(42)  # "gieo hạt" cố định -> mỗi lần chạy ra cùng một kết quả
    print(f"  * random.randint(1, 6)  : {random.randint(1, 6)}")
    print(f"  * random.randint(1, 6)  : {random.randint(1, 6)}")
    print(f"  * random.random()       : {random.random():.4f}")
    ds = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(f"  * random.choice(ds)     : {random.choice(ds)}")
    print(f"  * random.sample(ds, 2)  : {random.sample(ds, 2)}")
    bai = [1, 2, 3, 4, 5]
    random.shuffle(bai)
    print(f"  * shuffle([1..5])       : {bai}")

    # Chứng minh seed: gieo lại cùng hạt thì ra lại y chang
    random.seed(7)
    lan_1 = [random.randint(1, 100) for _ in range(3)]
    random.seed(7)
    lan_2 = [random.randint(1, 100) for _ in range(3)]
    print(f"  * seed(7) lần 1: {lan_1} | lần 2: {lan_2} | giống nhau: {lan_1 == lan_2}")


def phan_secrets() -> None:
    print("\n[PHẦN 3: SECRETS - NGẪU NHIÊN CHO BẢO MẬT]")
    # secrets KHÔNG nhận seed, mỗi lần chạy khác nhau -> ta chỉ in ĐỘ DÀI, không in giá trị
    kho_ky_tu = string.ascii_letters + string.digits
    mat_khau = "".join(secrets.choice(kho_ky_tu) for _ in range(12))
    token = secrets.token_hex(8)
    print(f"  * Mật khẩu ngẫu nhiên dài {len(mat_khau)} ký tự (giá trị luôn khác nhau)")
    print(f"  * token_hex(8) dài {len(token)} ký tự hex")
    print("  * random.seed() đoán được -> KHÔNG dùng cho mật khẩu; hãy dùng secrets")


def phan_statistics() -> None:
    print("\n[PHẦN 4: STATISTICS - THỐNG KÊ ĐIỂM THI]")
    diem = [7, 8, 8, 9, 10, 6, 8, 5]
    print(f"  * Dữ liệu điểm: {diem}")
    print(f"  * Trung bình (mean)   : {statistics.mean(diem)}")
    print(f"  * Trung vị (median)   : {statistics.median(diem)}")
    print(f"  * Xuất hiện nhiều nhất (mode): {statistics.mode(diem)}")
    print(f"  * Độ lệch chuẩn mẫu (stdev)  : {statistics.stdev(diem):.4f}")
    print(f"  * Độ lệch chuẩn tổng thể (pstdev): {statistics.pstdev(diem):.4f}")
    try:
        statistics.mean([])
    except statistics.StatisticsError as loi:
        print(f"  * mean([]) báo lỗi StatisticsError: {loi}")


def phan_so_thuc() -> None:
    print("\n[PHẦN 5: LỖI SỐ THỰC 0.1 + 0.2 VÀ CÁCH SỬA]")
    print(f"  * 0.1 + 0.2            = {0.1 + 0.2}")
    print(f"  * 0.1 + 0.2 == 0.3     : {0.1 + 0.2 == 0.3}")
    print(f"  * math.isclose(...)    : {math.isclose(0.1 + 0.2, 0.3)}")
    tong_dec = Decimal("0.1") + Decimal("0.2")
    print(f"  * Decimal('0.1')+Decimal('0.2') = {tong_dec}  (== 0.3: {tong_dec == Decimal('0.3')})")
    tong_frac = Fraction(1, 10) + Fraction(2, 10)
    print(f"  * Fraction(1,10)+Fraction(2,10) = {tong_frac}  (== 3/10: {tong_frac == Fraction(3, 10)})")
    print(f"  * Fraction(1,3) + Fraction(1,6) = {Fraction(1, 3) + Fraction(1, 6)}")
    # Cạm bẫy: Decimal(0.1) lấy từ số thực đã sai sẵn
    print(f"  * Decimal(0.1) (SAI cách) = {Decimal(0.1)}")


def phan_round() -> None:
    print("\n[PHẦN 6: ROUND - LÀM TRÒN KIỂU NGÂN HÀNG]")
    for so in (0.5, 1.5, 2.5, 3.5):
        print(f"  * round({so}) = {round(so)}")
    print(f"  * round(2.675, 2) = {round(2.675, 2)}  (không phải 2.68 vì 2.675 lưu trong máy hơi nhỏ hơn)")
    cach_truong_hoc = Decimal("2.5").quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    print(f"  * Làm tròn kiểu trường học 2.5 -> {cach_truong_hoc} (dùng Decimal + ROUND_HALF_UP)")
    cach_truong_hoc_2 = Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    print(f"  * Làm tròn kiểu trường học 2.675 -> {cach_truong_hoc_2}")


def main() -> None:
    print("=" * 70)
    print("🚀 BÀI 04: MATH, RANDOM, STATISTICS, DECIMAL, FRACTIONS")
    print("=" * 70)
    phan_math()
    phan_random()
    phan_secrets()
    phan_statistics()
    phan_so_thuc()
    phan_round()
    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 04!")
    print("=" * 70)


if __name__ == "__main__":
    main()

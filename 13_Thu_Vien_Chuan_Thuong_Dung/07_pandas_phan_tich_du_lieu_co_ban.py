"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 13_Thu_Vien_Chuan_Thuong_Dung
Bài học: 07_pandas_phan_tich_du_lieu_co_ban.py
Tags: #pandas #dataframe #series #csv #groupby #collections #statistics
Cấp độ: Cơ bản - Trung bình
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu DataFrame (bảng) và Series (một cột) của pandas.
2. Đọc CSV, lọc dòng, groupby, thống kê cơ bản.
3. File chạy được dù CHƯA cài pandas: nếu thiếu sẽ in hướng dẫn rồi chạy
   phiên bản thay thế bằng thư viện chuẩn (csv, collections, statistics).
4. Biết bước tiếp theo: numpy, matplotlib.
"""

import csv
import io
import statistics
from collections import defaultdict

# Dữ liệu bán hàng mẫu (giả lập nội dung một file CSV)
DU_LIEU_CSV = """ten,nhom,so_luong,don_gia
Bánh mì,Ăn sáng,10,15000
Phở,Ăn sáng,5,45000
Cà phê,Đồ uống,20,25000
Trà sữa,Đồ uống,8,35000
Cơm tấm,Ăn trưa,12,40000
Bún chả,Ăn trưa,6,50000
"""

try:
    import pandas as pd
    CO_PANDAS = True
except ImportError:
    CO_PANDAS = False


def ban_pandas() -> None:
    print("\n[PHIÊN BẢN PANDAS]")
    df = pd.read_csv(io.StringIO(DU_LIEU_CSV))
    print("  * df.head(3):")
    print(df.head(3).to_string())
    print(f"  * df.shape = {df.shape}")
    df["thanh_tien"] = df["so_luong"] * df["don_gia"]
    print("  * Lọc thanh_tien > 300000:")
    print(df[df["thanh_tien"] > 300000][["ten", "thanh_tien"]].to_string())
    print("  * groupby('nhom')['thanh_tien'].sum():")
    print(df.groupby("nhom")["thanh_tien"].sum().to_string())
    print(f"  * Trung bình thanh_tien: {df['thanh_tien'].mean():.1f}")
    print(f"  * Trung vị thanh_tien  : {df['thanh_tien'].median():.1f}")
    print("  * df['don_gia'].describe():")
    print(df["don_gia"].describe().to_string())


def ban_thu_vien_chuan() -> None:
    print("\n[PHIÊN BẢN THAY THẾ BẰNG THƯ VIỆN CHUẨN]")
    hang = list(csv.DictReader(io.StringIO(DU_LIEU_CSV)))
    for h in hang:
        h["so_luong"] = int(h["so_luong"])
        h["don_gia"] = int(h["don_gia"])
        h["thanh_tien"] = h["so_luong"] * h["don_gia"]
    print("  * 3 dòng đầu:")
    for h in hang[:3]:
        print(f"      {h['ten']:<8} {h['nhom']:<8} {h['so_luong']:>3} {h['don_gia']:>6}")
    print(f"  * Số dòng, số cột = ({len(hang)}, {len(hang[0]) - 1})")
    print("  * Lọc thanh_tien > 300000:")
    for h in hang:
        if h["thanh_tien"] > 300000:
            print(f"      {h['ten']:<8} {h['thanh_tien']:>8}")
    tong = defaultdict(int)  # giống groupby + sum
    for h in hang:
        tong[h["nhom"]] += h["thanh_tien"]
    print("  * Tổng thanh_tien theo nhóm:")
    for nhom in sorted(tong):
        print(f"      {nhom:<8} {tong[nhom]:>8}")
    tt = [h["thanh_tien"] for h in hang]
    print(f"  * Trung bình thanh_tien: {statistics.mean(tt):.1f}")
    print(f"  * Trung vị thanh_tien  : {statistics.median(tt):.1f}")


def main() -> None:
    print("=" * 70)
    print("🚀 BÀI 07: PANDAS PHÂN TÍCH DỮ LIỆU CƠ BẢN")
    print("=" * 70)
    if CO_PANDAS:
        print(f"\n✅ Đã cài pandas, phiên bản {pd.__version__}")
        ban_pandas()
    else:
        print("\n⚠️ Chưa cài pandas. Hãy mở terminal và gõ:  pip install pandas")
        print("   Trong lúc chờ, chạy bản thay thế bằng thư viện chuẩn:")
        ban_thu_vien_chuan()
    print("\n[BƯỚC TIẾP THEO]")
    print("  * numpy: tính toán mảng số nhanh | matplotlib: vẽ biểu đồ")
    print("  * Cài đặt: pip install numpy matplotlib")
    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 07!")
    print("=" * 70)


if __name__ == "__main__":
    main()

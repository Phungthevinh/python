"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 13_Thu_Vien_Chuan_Thuong_Dung
Bài học: 01_datetime_va_zoneinfo.py
Tags: #datetime #timedelta #strftime #strptime #zoneinfo #timezone
Cấp độ: Cơ bản - Trung bình
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Làm quen date / time / datetime / timedelta.
2. Chuyển qua lại giữa chữ và ngày giờ: strftime / strptime.
3. Dùng múi giờ (zoneinfo) và hiểu bẫy "naive" vs "aware".
4. Tính tuổi, đếm ngược, so sánh ngày.

LƯU Ý: Để output luôn giống nhau, file này dùng NGÀY CỐ ĐỊNH thay vì now().
"""

from datetime import date, time, datetime, timedelta, timezone

# ---- Chuẩn bị múi giờ Việt Nam ----
# Trên Windows, zoneinfo thường cần gói ngoài "tzdata" (pip install tzdata).
# Nếu thiếu, ta bắt lỗi ZoneInfoNotFoundError và dùng UTC+7 cố định thay thế.
try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
    try:
        VN_TZ = ZoneInfo("Asia/Ho_Chi_Minh")
        NGUON_TZ = "zoneinfo Asia/Ho_Chi_Minh"
    except ZoneInfoNotFoundError:
        VN_TZ = timezone(timedelta(hours=7))
        NGUON_TZ = "fallback timezone(timedelta(hours=7))"
except ImportError:  # phòng hờ Python quá cũ
    VN_TZ = timezone(timedelta(hours=7))
    NGUON_TZ = "fallback timezone(timedelta(hours=7))"


def tinh_tuoi(ngay_sinh: date, hom_nay: date) -> int:
    """
    Tính tuổi tròn năm.

    === BÀI TOÁN MINH HỌA ===
    INPUT: ngay_sinh = 2003-09-15, hom_nay = 2026-01-10
    OUTPUT: 22 (chưa tới sinh nhật năm 2026 nên chưa được cộng thêm 1)
    """
    tuoi = hom_nay.year - ngay_sinh.year
    # (tháng, ngày) hiện tại nhỏ hơn (tháng, ngày) sinh => chưa sinh nhật
    if (hom_nay.month, hom_nay.day) < (ngay_sinh.month, ngay_sinh.day):
        tuoi -= 1
    return tuoi


def main():
    print("=" * 70)
    print("🚀 BÀI 01: DATETIME VÀ ZONEINFO")
    print("=" * 70)

    # ---------- PHẦN 1: Các "viên gạch" ----------
    print("\n[PHẦN 1: DATE, TIME, DATETIME]")
    d = date(2026, 1, 10)
    t = time(14, 30, 45)
    dt = datetime(2026, 1, 10, 14, 30, 45)
    print(f"  * date     : {d}")
    print(f"  * time     : {t}")
    print(f"  * datetime : {dt}")
    print(f"  * Năm/Tháng/Ngày: {dt.year}/{dt.month}/{dt.day}")
    print(f"  * Giờ:Phút:Giây : {dt.hour}:{dt.minute}:{dt.second}")
    print(f"  * Thứ trong tuần (0=Thứ Hai): {dt.weekday()}")

    # ---------- PHẦN 2: timedelta ----------
    print("\n[PHẦN 2: TIMEDELTA - KHOẢNG THỜI GIAN]")
    sau_ba_ngay = dt + timedelta(days=3)
    truoc_hai_gio = dt - timedelta(hours=2)
    print(f"  * Sau 3 ngày   : {sau_ba_ngay}")
    print(f"  * Trước 2 giờ  : {truoc_hai_gio}")
    khoang = date(2026, 12, 25) - date(2026, 1, 10)
    print(f"  * 10/01 -> 25/12 cách nhau: {khoang.days} ngày")
    print(f"  * Kiểu của phép trừ hai ngày: {type(khoang).__name__}")
    print(f"  * 90 phút = {timedelta(minutes=90)}")

    # ---------- PHẦN 3: strftime / strptime ----------
    print("\n[PHẦN 3: STRFTIME (ngày -> chữ) VÀ STRPTIME (chữ -> ngày)]")
    print(f"  * strftime '%d/%m/%Y %H:%M:%S' : {dt.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"  * strftime '%Y-%m-%d'          : {dt.strftime('%Y-%m-%d')}")
    print(f"  * isoformat()                  : {dt.isoformat()}")
    chu = "25/12/2026 08:15"
    dt2 = datetime.strptime(chu, "%d/%m/%Y %H:%M")
    print(f"  * strptime('{chu}') -> {dt2!r}")
    print(f"  * fromisoformat('2026-03-08') -> {date.fromisoformat('2026-03-08')}")
    try:
        datetime.strptime("2026-12-25", "%d/%m/%Y")
    except ValueError as loi:
        print(f"  * Sai khuôn -> ValueError: {loi}")

    # ---------- PHẦN 4: Tuổi, đếm ngược, so sánh ----------
    print("\n[PHẦN 4: TÍNH TUỔI, ĐẾM NGƯỢC, SO SÁNH]")
    hom_nay = date(2026, 1, 10)
    ngay_sinh = date(2003, 9, 15)
    print(f"  * Sinh {ngay_sinh}, hôm nay {hom_nay} -> {tinh_tuoi(ngay_sinh, hom_nay)} tuổi")
    tet = date(2026, 2, 17)
    print(f"  * Còn {(tet - hom_nay).days} ngày nữa đến Tết 17/02/2026")
    print(f"  * hom_nay < tet ? {hom_nay < tet}")
    ds = [date(2026, 5, 1), date(2026, 1, 1), date(2026, 3, 8)]
    print(f"  * sorted(): {[x.isoformat() for x in sorted(ds)]}")
    print(f"  * max()   : {max(ds)}")

    # ---------- PHẦN 5: Múi giờ ----------
    print("\n[PHẦN 5: MÚI GIỜ (AWARE DATETIME)]")
    print(f"  * Nguồn múi giờ đang dùng: {NGUON_TZ}")
    luc_vn = datetime(2026, 1, 10, 20, 0, tzinfo=VN_TZ)
    print(f"  * 20:00 giờ Việt Nam : {luc_vn.isoformat()}")
    luc_utc = luc_vn.astimezone(timezone.utc)
    print(f"  * Đổi sang UTC       : {luc_utc.isoformat()}")
    print(f"  * utcoffset()        : {luc_vn.utcoffset()}")
    # Đổi sang New York chỉ khi có dữ liệu múi giờ
    try:
        ny = luc_vn.astimezone(ZoneInfo("America/New_York"))
        print(f"  * Đổi sang New York  : {ny.strftime('%Y-%m-%d %H:%M %Z')}")
    except Exception:
        print("  * (Máy chưa có tzdata nên bỏ qua New York)")

    # ---------- PHẦN 6: Timestamp ----------
    print("\n[PHẦN 6: TIMESTAMP - SỐ GIÂY KỂ TỪ 01/01/1970 UTC]")
    moc = datetime(1970, 1, 1, 0, 0, 1, tzinfo=timezone.utc)
    print(f"  * 1970-01-01 00:00:01 UTC -> timestamp = {moc.timestamp()}")
    ts = 1767225600  # đúng bằng 2026-01-01 00:00:00 UTC
    print(f"  * fromtimestamp({ts}, UTC) = {datetime.fromtimestamp(ts, tz=timezone.utc)}")
    print(f"  * Cùng mốc đó ở Việt Nam   = {datetime.fromtimestamp(ts, tz=VN_TZ).strftime('%d/%m/%Y %H:%M')}")

    # ---------- PHẦN 7: Bẫy naive vs aware ----------
    print("\n[PHẦN 7: BẪY NAIVE VS AWARE]")
    naive = datetime(2026, 1, 10, 20, 0)
    aware = datetime(2026, 1, 10, 20, 0, tzinfo=VN_TZ)
    print(f"  * naive.tzinfo = {naive.tzinfo} | aware.tzinfo có giá trị: {aware.tzinfo is not None}")
    try:
        _ = naive < aware
    except TypeError as loi:
        print(f"  * So sánh naive với aware -> TypeError: {loi}")
    print(f"  * Sửa: gắn múi giờ cho naive -> {naive.replace(tzinfo=VN_TZ) == aware}")

    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 01!")
    print("=" * 70)


if __name__ == "__main__":
    main()

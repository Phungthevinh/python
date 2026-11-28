"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 04_Ngoai_Le_Va_Tep_Tin
Bài học: 04_json_va_csv.py
Tags: #json #csv #dumps #loads #DictReader #DictWriter #utf8 #tempfile
Cấp độ: Cơ bản - Trung bình
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Biết đổi dữ liệu Python <-> chuỗi/tệp JSON (dumps/loads/dump/load).
2. Lưu tiếng Việt có dấu đúng cách (ensure_ascii=False, encoding='utf-8').
3. Đọc/ghi CSV bằng reader/writer và DictReader/DictWriter.
4. Hiểu vì sao phải mở file CSV với newline='' và khi nào dùng 'utf-8-sig'.
5. Dùng tempfile để chạy độc lập, không để rác lại trong máy bạn.
"""

import csv
import json
import tempfile
from pathlib import Path


def phan_1_json_chuoi() -> None:
    """dumps (Python -> chuỗi JSON) và loads (chuỗi JSON -> Python)."""
    print("\n[PHẦN 1: JSON DẠNG CHUỖI - dumps / loads]")
    hoc_vien = {"ten": "Lê Bảo Ngọc", "tuoi": 23, "da_tot_nghiep": False, "diem": [8.5, 9.0], "ghi_chu": None}

    print("--- INPUT ---")
    print(hoc_vien)

    print("--- OUTPUT ---")
    # Mặc định: tiếng Việt bị đổi thành mã \uXXXX
    print("Mặc định          :", json.dumps(hoc_vien))
    # ensure_ascii=False: giữ nguyên chữ có dấu
    print("ensure_ascii=False:", json.dumps(hoc_vien, ensure_ascii=False))
    # indent=2: xuống dòng, thụt lề cho dễ đọc
    print("indent=2:")
    print(json.dumps(hoc_vien, ensure_ascii=False, indent=2))

    chuoi = '{"ten": "Trần An", "tuoi": 30, "co_xe": true, "vo": null}'
    du_lieu = json.loads(chuoi)
    print("loads ->", du_lieu, "| kiểu:", type(du_lieu).__name__)
    print("true -> ", du_lieu["co_xe"], "| null ->", du_lieu["vo"])


def phan_2_json_tep(thu_muc: Path) -> None:
    """dump (ghi ra file) và load (đọc từ file)."""
    print("\n[PHẦN 2: JSON DẠNG TỆP - dump / load]")
    duong_dan = thu_muc / "hoc_vien.json"
    ds = [
        {"ma": 1, "ten": "Nguyễn Văn An", "thanh_pho": "Hà Nội"},
        {"ma": 2, "ten": "Phạm Thị Bình", "thanh_pho": "Đà Nẵng"},
    ]
    with open(duong_dan, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=2)

    print("--- Nội dung file vừa ghi ---")
    print(duong_dan.read_text(encoding="utf-8"))

    with open(duong_dan, "r", encoding="utf-8") as f:
        doc_lai = json.load(f)
    print("--- Đọc lại ---")
    print("Giống dữ liệu gốc không?", doc_lai == ds)
    print("Tên người thứ 2:", doc_lai[1]["ten"])

    # Cạm bẫy: tuple biến thành list, key số biến thành chuỗi
    print("--- Cạm bẫy kiểu dữ liệu ---")
    print(json.loads(json.dumps({"toa_do": (1, 2), 5: "năm"}, ensure_ascii=False)))

    # Cạm bẫy: JSON không biết set
    try:
        json.dumps({"tags": {"a", "b"}})
    except TypeError as loi:
        print("TypeError:", loi)

    # Cạm bẫy: JSON sai cú pháp (dấu nháy đơn)
    try:
        json.loads("{'ten': 'An'}")
    except json.JSONDecodeError as loi:
        print("JSONDecodeError:", loi)


def phan_3_csv_co_ban(thu_muc: Path) -> Path:
    """csv.writer / csv.reader: mỗi dòng là một list."""
    print("\n[PHẦN 3: CSV CƠ BẢN - writer / reader]")
    duong_dan = thu_muc / "diem.csv"
    dong = [
        ["ten", "mon", "diem"],
        ["Lê Bảo Ngọc", "Toán", 9],
        ["Trần, An", "Văn", 7.5],  # có dấu phẩy trong dữ liệu -> writer tự bọc dấu nháy
    ]
    with open(duong_dan, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(dong)

    print("--- Nội dung thô của file ---")
    print(duong_dan.read_text(encoding="utf-8"), end="")

    print("--- Đọc bằng reader ---")
    with open(duong_dan, "r", newline="", encoding="utf-8") as f:
        for so_dong, hang in enumerate(csv.reader(f), start=1):
            print(f"Dòng {so_dong}: {hang}")
    print("(Chú ý: mọi giá trị đọc về đều là CHUỖI, kể cả điểm số)")
    return duong_dan


def phan_4_csv_dict(thu_muc: Path) -> None:
    """DictWriter / DictReader: mỗi dòng là một dict theo tên cột."""
    print("\n[PHẦN 4: CSV THEO TÊN CỘT - DictWriter / DictReader]")
    duong_dan = thu_muc / "san_pham.csv"
    cot = ["ma", "ten", "gia"]
    san_pham = [
        {"ma": "SP01", "ten": "Cà phê sữa", "gia": 25000},
        {"ma": "SP02", "ten": "Trà đào", "gia": 30000},
    ]
    with open(duong_dan, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cot)
        w.writeheader()
        w.writerows(san_pham)

    # utf-8-sig thêm 3 byte đánh dấu (BOM) để Excel đọc đúng tiếng Việt
    dau_file = duong_dan.read_bytes()[:3]
    print("3 byte đầu của file (BOM):", dau_file)

    print("--- Đọc bằng DictReader ---")
    tong = 0
    with open(duong_dan, "r", newline="", encoding="utf-8-sig") as f:
        for hang in csv.DictReader(f):
            print(dict(hang))
            tong += int(hang["gia"])  # phải tự ép kiểu
    print("Tổng giá sau khi ép int:", tong)


def phan_5_dung_chung() -> None:
    """Kết hợp: đọc CSV rồi xuất JSON."""
    print("\n[PHẦN 5: CHUYỂN CSV -> JSON]")
    noi_dung = "ten,tuoi\nHoa,20\nMinh,25\n"
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "nguoi.csv"
        p.write_text(noi_dung, encoding="utf-8", newline="")
        with open(p, newline="", encoding="utf-8") as f:
            ket_qua = [{"ten": h["ten"], "tuoi": int(h["tuoi"])} for h in csv.DictReader(f)]
    print(json.dumps(ket_qua, ensure_ascii=False))


def phan_6_nang_cao(thu_muc: Path) -> None:
    """Xử lý datetime trong JSON và dấu phân cách CSV tùy biến (;)."""
    print("\n[PHẦN 6: KỸ THUẬT NÂNG CAO - DATETIME TRONG JSON & DELIMITER TUỲ BIẾN CSV]")
    from datetime import datetime

    # 1. Tuần tự hóa datetime và set với default=str
    du_lieu_nang_cao = {
        "khoa_hoc": "Lập trình Python Toàn diện",
        "thoi_gian_tao": datetime(2026, 11, 20, 19, 30),
        "ky_nang": {"Pathlib", "JSON", "CSV"}
    }
    json_str = json.dumps(du_lieu_nang_cao, default=str, ensure_ascii=False, indent=2)
    print("--- JSON với kiểu datetime & set (default=str) ---")
    print(json_str)

    # 2. CSV với dấu phân cách chấm phẩy ';' và tự nhận diện với csv.Sniffer
    tep_csv_vn = thu_muc / "bang_gia_vn.csv"
    with open(tep_csv_vn, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["Mã SP", "Tên Hàng", "Đơn Giá"])
        w.writerow(["CF01", "Cà Phê Sữa Đá", "28,000"])
        w.writerow(["TR02", "Trà Sen Vàng", "45,000"])

    print("\n--- Đọc CSV dấu chấm phẩy với csv.Sniffer tự động dò tìm ---")
    with open(tep_csv_vn, "r", newline="", encoding="utf-8-sig") as f:
        sample = f.read(1024)
        f.seek(0)
        dialect = csv.Sniffer().sniff(sample)
        print(f"  * Dấu phân cách do Sniffer phát hiện: '{dialect.delimiter}'")
        reader = csv.reader(f, dialect)
        for dong in reader:
            print(f"     -> {dong}")


def main() -> None:
    print("=" * 70)
    print("📦 BÀI 04: LÀM VIỆC VỚI JSON VÀ CSV")
    print("=" * 70)

    phan_1_json_chuoi()
    # TemporaryDirectory tự xóa toàn bộ khi thoát khối with
    with tempfile.TemporaryDirectory() as tmp:
        thu_muc = Path(tmp)
        phan_2_json_tep(thu_muc)
        phan_3_csv_co_ban(thu_muc)
        phan_4_csv_dict(thu_muc)
        phan_5_dung_chung()
        phan_6_nang_cao(thu_muc)

    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 04 (thư mục tạm đã được dọn sạch)")
    print("=" * 70)


if __name__ == "__main__":
    main()

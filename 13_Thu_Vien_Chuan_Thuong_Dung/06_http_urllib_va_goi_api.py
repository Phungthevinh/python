"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 13_Thu_Vien_Chuan_Thuong_Dung
Bài học: 06_http_urllib_va_goi_api.py
Tags: #http #urllib #api #json #status_code #http_server #offline
Cấp độ: Cơ bản - Trung bình
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Hiểu HTTP method (GET/POST/DELETE), status code (200/201/404...) và JSON API.
2. Gọi API bằng urllib.request, ghép địa chỉ bằng urllib.parse.
3. Chạy HOÀN TOÀN OFFLINE: tự dựng một API giả bằng http.server ở 127.0.0.1
   (cổng do hệ điều hành tự chọn) chạy trong một luồng (thread) riêng.
4. Biết bước tiếp theo: requests / httpx / Flask / FastAPI (xem file .md).
"""

import json
import threading
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

# "Cơ sở dữ liệu" giả nằm trong bộ nhớ của API giả
CONG_VIEC = {
    1: {"id": 1, "tieu_de": "Học urllib", "xong": True},
    2: {"id": 2, "tieu_de": "Gọi API đầu tiên", "xong": False},
}


class ApiGia(BaseHTTPRequestHandler):
    """Một 'quán ăn' nhỏ: nhận yêu cầu (request) và trả món (response) dạng JSON."""

    def _tra_json(self, ma: int, du_lieu) -> None:
        noi_dung = json.dumps(du_lieu, ensure_ascii=False).encode("utf-8")
        self.send_response(ma)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(noi_dung)))
        self.end_headers()
        self.wfile.write(noi_dung)

    def do_GET(self) -> None:
        duong_dan = urllib.parse.urlparse(self.path)
        if duong_dan.path == "/api/cong-viec":
            tham_so = urllib.parse.parse_qs(duong_dan.query)
            ds = list(CONG_VIEC.values())
            if "xong" in tham_so:  # lọc theo ?xong=true / false
                can_xong = tham_so["xong"][0] == "true"
                ds = [c for c in ds if c["xong"] == can_xong]
            self._tra_json(200, ds)
        elif duong_dan.path.startswith("/api/cong-viec/"):
            ma_so = duong_dan.path.rsplit("/", 1)[1]
            if ma_so.isdigit() and int(ma_so) in CONG_VIEC:
                self._tra_json(200, CONG_VIEC[int(ma_so)])
            else:
                self._tra_json(404, {"loi": "Không tìm thấy công việc"})
        else:
            self._tra_json(404, {"loi": "Địa chỉ không tồn tại"})

    def do_POST(self) -> None:
        do_dai = int(self.headers.get("Content-Length", 0))
        try:
            du_lieu = json.loads(self.rfile.read(do_dai).decode("utf-8"))
            tieu_de = du_lieu["tieu_de"]
        except (ValueError, KeyError):
            self._tra_json(400, {"loi": "Thiếu 'tieu_de' hoặc JSON sai"})
            return
        ma_moi = max(CONG_VIEC) + 1
        CONG_VIEC[ma_moi] = {"id": ma_moi, "tieu_de": tieu_de, "xong": False}
        self._tra_json(201, CONG_VIEC[ma_moi])

    def do_DELETE(self) -> None:
        ma_so = self.path.rsplit("/", 1)[1]
        if ma_so.isdigit() and int(ma_so) in CONG_VIEC:
            del CONG_VIEC[int(ma_so)]
            self._tra_json(200, {"da_xoa": int(ma_so)})
        else:
            self._tra_json(404, {"loi": "Không tìm thấy công việc"})

    def log_message(self, *args) -> None:  # tắt log ồn ào của server
        pass


def goi_api(phuong_thuc: str, url: str, du_lieu: dict | None = None):
    """Gửi request, trả về (status_code, dữ liệu JSON đã giải mã)."""
    body = None
    headers = {"Accept": "application/json"}
    if du_lieu is not None:
        body = json.dumps(du_lieu).encode("utf-8")
        headers["Content-Type"] = "application/json"
    yeu_cau = urllib.request.Request(url, data=body, headers=headers, method=phuong_thuc)
    try:
        with urllib.request.urlopen(yeu_cau, timeout=5) as phan_hoi:
            return phan_hoi.status, json.loads(phan_hoi.read().decode("utf-8"))
    except urllib.error.HTTPError as loi:  # 4xx / 5xx rơi vào đây
        with loi:
            return loi.code, json.loads(loi.read().decode("utf-8"))


def main() -> None:
    print("=" * 70)
    print("🚀 BÀI 06: HTTP, URLLIB VÀ GỌI API (CHẠY OFFLINE)")
    print("=" * 70)

    # Cổng 0 = "hệ điều hành ơi, chọn giúp cổng nào đang rảnh"
    may_chu = HTTPServer(("127.0.0.1", 0), ApiGia)
    cong = may_chu.server_address[1]
    luong = threading.Thread(target=may_chu.serve_forever, daemon=True)
    luong.start()
    goc = f"http://127.0.0.1:{cong}"
    print("\n[PHẦN 1: DỰNG API GIẢ]")
    print(f"  * API giả đã chạy ở 127.0.0.1 (cổng tự chọn, hợp lệ: {1024 <= cong <= 65535})")

    try:
        print("\n[PHẦN 2: urllib.parse - GHÉP VÀ TÁCH ĐỊA CHỈ]")
        query = urllib.parse.urlencode({"q": "xin chào", "trang": 2})
        print(f"  * urlencode        : {query}")
        tach = urllib.parse.urlparse("https://api.vidu.vn:8080/v1/users?id=5&ten=An#top")
        print(f"  * scheme / netloc  : {tach.scheme} / {tach.netloc}")
        print(f"  * path / query     : {tach.path} / {tach.query}")
        print(f"  * parse_qs         : {urllib.parse.parse_qs(tach.query)}")
        print(f"  * quote('a b/ü')   : {urllib.parse.quote('a b/ü')}")

        print("\n[PHẦN 3: GET - LẤY DỮ LIỆU]")
        ma, kq = goi_api("GET", f"{goc}/api/cong-viec")
        print(f"  * GET /api/cong-viec      -> {ma}, có {len(kq)} việc")
        for c in kq:
            dau = "x" if c["xong"] else " "
            print(f"      [{dau}] #{c['id']} {c['tieu_de']}")
        ma, kq = goi_api("GET", f"{goc}/api/cong-viec?xong=false")
        print(f"  * GET ...?xong=false      -> {ma}, {[c['tieu_de'] for c in kq]}")
        ma, kq = goi_api("GET", f"{goc}/api/cong-viec/1")
        print(f"  * GET /api/cong-viec/1    -> {ma}, {kq}")

        print("\n[PHẦN 4: POST - TẠO MỚI]")
        ma, kq = goi_api("POST", f"{goc}/api/cong-viec", {"tieu_de": "Đọc về requests"})
        print(f"  * POST hợp lệ             -> {ma}, {kq}")
        ma, kq = goi_api("POST", f"{goc}/api/cong-viec", {"sai_khoa": 1})
        print(f"  * POST thiếu tieu_de      -> {ma}, {kq}")

        print("\n[PHẦN 5: DELETE VÀ LỖI 404]")
        ma, kq = goi_api("DELETE", f"{goc}/api/cong-viec/3")
        print(f"  * DELETE /api/cong-viec/3 -> {ma}, {kq}")
        ma, kq = goi_api("GET", f"{goc}/api/cong-viec/99")
        print(f"  * GET /api/cong-viec/99   -> {ma}, {kq}")

        print("\n[PHẦN 6: KHÔNG KẾT NỐI ĐƯỢC -> URLError]")
        try:
            urllib.request.urlopen("http://127.0.0.1:1/", timeout=2)
        except urllib.error.URLError as loi:
            print(f"  * Lỗi bắt được: {type(loi).__name__} (server không tồn tại)")
    finally:
        may_chu.shutdown()
        may_chu.server_close()

    print("\n[PHẦN 7: BƯỚC TIẾP THEO]")
    print("  * Thực tế hãy dùng requests/httpx để gọi API, Flask/FastAPI để TẠO API.")
    print("  * Cài đặt: pip install requests httpx flask fastapi uvicorn")

    print("\n" + "=" * 70)
    print("✅ HOÀN TẤT BÀI HỌC 06!")
    print("=" * 70)


if __name__ == "__main__":
    main()

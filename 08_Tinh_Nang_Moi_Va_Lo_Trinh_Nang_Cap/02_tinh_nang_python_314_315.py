"""
==============================================================================
HỌC PHẦN PYTHON TOÀN DIỆN - CHUẨN PYTHON 3.15+
Mô-đun: 08_Tinh_Nang_Moi_Va_Lo_Trinh_Nang_Cap
Bài học: 02_tinh_nang_python_314_315.py
Tags: #python314 #python315 #annotationlib #pep649 #pep749 #pep750 #tstrings
      #pep784 #zstd #pep810 #lazy_import #pep814 #frozendict #pep661 #pep798 #pep799
Cấp độ: Chuyên sâu
==============================================================================

MỤC TIÊU BÀI HỌC:
1. Dùng `annotationlib` (PEP 649/749) đúng chuẩn: VALUE, FORWARDREF, STRING.
2. Thực hành Template Strings `t"..."` (PEP 750) chống XSS/injection.
3. Nén/giải nén dữ liệu với `compression.zstd` (PEP 784 - Python 3.14).
4. Thực hành các tính năng chính thức Python 3.15: `lazy import` (PEP 810),
   `frozendict` (PEP 814), `sentinel` (PEP 661), unpacking comprehension (PEP 798).
5. Kiểm tra thông số runtime Python 3.15: UTF-8 Mode (PEP 686),
   `profiling.sampling` / Tachyon (PEP 799), `InterpreterPoolExecutor` (PEP 734), GIL.
"""

import annotationlib
import concurrent.futures
import html
import sys
from compression import zstd
from string.templatelib import Template

# PEP 810 (Python 3.15): Explicit Lazy Import — chỉ nạp module `statistics` khi gọi tới
lazy import statistics


# Hàm mẫu minh họa Type Annotations
def xu_ly_giao_dich(tai_khoan_id: int, so_tien: float) -> dict[str, str | float]:
    return {"status": "SUCCESS", "id": str(tai_khoan_id), "amount": so_tien}


def render_html_an_toan(tpl: Template) -> str:
    """Xử lý PEP 750 t-string: tự động escape mọi giá trị nội suy để chống XSS."""
    phan_tu: list[str] = []
    for item in tpl:
        if isinstance(item, str):
            phan_tu.append(item)
        else:
            phan_tu.append(html.escape(str(item.value)))
    return "".join(phan_tu)


def demo_annotationlib_314() -> None:
    """Minh họa module annotationlib (PEP 649 / 749 - Python 3.14+)."""
    print("\n--- 1. ANNOTATIONLIB (PEP 649 / 749 - PYTHON 3.14+) ---")
    print("--- INPUT ---: Hàm xu_ly_giao_dich(tai_khoan_id: int, so_tien: float)")
    print("--- OUTPUT ---:")

    # Lưu ý: Định dạng chuỗi chính thức là Format.STRING (KHÔNG phải Format.SOURCE!)
    val_ann = annotationlib.get_annotations(
        xu_ly_giao_dich, format=annotationlib.Format.VALUE
    )
    fwd_ann = annotationlib.get_annotations(
        xu_ly_giao_dich, format=annotationlib.Format.FORWARDREF
    )
    str_ann = annotationlib.get_annotations(
        xu_ly_giao_dich, format=annotationlib.Format.STRING
    )

    print(f"  * Format.VALUE     : {val_ann}")
    print(f"  * Format.FORWARDREF: {fwd_ann}")
    print(f"  * Format.STRING    : {str_ann}")


def demo_tstrings_va_zstd_314() -> None:
    """Minh họa Template Strings (PEP 750) và compression.zstd (PEP 784)."""
    print("\n--- 2. TEMPLATE STRINGS (PEP 750) & ZSTANDARD (PEP 784 - PYTHON 3.14+) ---")
    user_input = "<script>alert('XSS')</script>"
    tpl = t"<p>Xin chào {user_input}!</p>"
    print(f"--- INPUT ---: user_input = {user_input!r}")
    print("--- OUTPUT ---:")
    print(f"  * Đối tượng Template : strings={tpl.strings}, values={tpl.values}")
    print(f"  * HTML sau khi escape: {render_html_an_toan(tpl)}")

    du_lieu_goc = b"Python 3.14+ tich hop san compression.zstd! " * 40
    du_lieu_nen = zstd.compress(du_lieu_goc)
    giai_nen = zstd.decompress(du_lieu_nen)
    assert giai_nen == du_lieu_goc
    ty_le = len(du_lieu_nen) / len(du_lieu_goc) * 100
    print(
        f"  * Nén Zstandard      : {len(du_lieu_goc):,} bytes -> {len(du_lieu_nen):,} bytes "
        f"({ty_le:.1f}% dung lượng gốc, giải nén khớp 100%)"
    )


def demo_tinh_nang_python_315() -> None:
    """Minh họa các tính năng chính thức của Python 3.15."""
    print("\n--- 3. CÁC TÍNH NĂNG CHÍNH THỨC PYTHON 3.15 ---")
    print("--- INPUT ---: lazy import, frozendict, sentinel, unpacking comprehension")
    print("--- OUTPUT ---:")

    # 1. PEP 810: Explicit Lazy Import
    truoc_khi_dung = "statistics" in sys.modules
    trung_binh = statistics.mean([8.5, 9.0, 9.5])
    sau_khi_dung = "statistics" in sys.modules
    print(
        f"  * PEP 810 (lazy import): Trong sys.modules trước={truoc_khi_dung}, "
        f"sau={sau_khi_dung} | mean={trung_binh}"
    )

    # 2. PEP 814: Built-in frozendict (bất biến, hashable)
    cau_hinh = frozendict({"env": "prod", "workers": 4})
    bo_nho_dem = {cau_hinh: "Kết quả đã cache"}
    print(
        f"  * PEP 814 (frozendict) : {cau_hinh} -> Tra cứu cache: {bo_nho_dem[cau_hinh]!r}"
    )

    # 3. PEP 661: Built-in sentinel
    CHUA_NHAP = sentinel("CHUA_NHAP")

    def lay_gia_tri(x: object = CHUA_NHAP) -> str:
        return "Người dùng không truyền tham số" if x is CHUA_NHAP else f"Nhận được: {x!r}"

    print(
        f"  * PEP 661 (sentinel)   : Mặc định -> {lay_gia_tri()} | Truyền None -> {lay_gia_tri(None)}"
    )

    # 4. PEP 798: Unpacking ngay trong comprehension
    cac_nhom = [[1, 2], [3, 4], [5]]
    trai_phang = [*nhom for nhom in cac_nhom]
    print(f"  * PEP 798 (unpack comp): {cac_nhom} -> {trai_phang}")


def demo_runtime_flags_315() -> None:
    """Kiểm tra các thông số & module nền tảng của Python 3.15."""
    print("\n--- 4. THÔNG SỐ RUNTIME CỦA PYTHON 3.15 ---")
    try:
        import profiling.sampling  # noqa: F401
        co_tachyon = True
    except ImportError:
        co_tachyon = False

    print(f"  * Phiên bản               : {sys.version.split()[0]}")
    print(f"  * UTF-8 Mode (PEP 686)    : {sys.flags.utf8_mode} (1 = mặc định UTF-8 toàn cục)")
    print(f"  * Tachyon (PEP 799)       : {'Sẵn sàng (profiling.sampling)' if co_tachyon else 'Chưa có'}")
    print(
        f"  * InterpreterPoolExecutor : {hasattr(concurrent.futures, 'InterpreterPoolExecutor')} (PEP 734)"
    )
    print(f"  * Optimize flag (-O)      : {sys.flags.optimize}")
    if hasattr(sys, "_is_gil_enabled"):
        print(f"  * Khóa GIL                : Enabled = {sys._is_gil_enabled()}")


def main() -> None:
    print("=" * 70)
    print("📘 BÀI 08_02: TÍNH NĂNG CHÍNH THỨC PYTHON 3.14 & PYTHON 3.15")
    print("=" * 70)
    demo_annotationlib_314()
    demo_tstrings_va_zstd_314()
    demo_tinh_nang_python_315()
    demo_runtime_flags_315()
    print("\n" + "=" * 70)
    print("✅ Hoàn tất bài học!")
    print("=" * 70)


if __name__ == "__main__":
    main()

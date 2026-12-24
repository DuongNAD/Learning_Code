"""Hình đề bài Module 0 và các hình dựng sẵn (ly, nhãn, trục số...) dùng chung với de_bai_m1.py.

Chạy lại: PYTHONUTF8=1 python de_bai_m0.py  (vẽ hình và chèn vào notebooks/bai-0-2.ipynb)

Số trong hình cố ý khác số của ô chấm: hình cho thấy việc cần làm, không cho sẵn đáp án.
"""
from ve_de_bai import MAU, MUC, NHAT, VIEN, S, _f, _Khoi, _o, _rong, bang, chen, chu, day, gia, ve

VI_DU = ("Ví dụ: có gì", "Cần ra gì")
CAU = "**Việc cần làm** (hình là một ví dụ khác số; bạn làm với số và tên ghi trong ô code):"


def ly(n, ten="", duoi=""):
    """n cái ly nước, có thể ghi một dòng chữ dưới mỗi ly."""
    def v(d, x, y):
        for i in range(n):
            a = x + i * 56
            d.line([((a + 30) * S, y * S), ((a + 24) * S, (y + 14) * S)], fill="#dc2626", width=3 * S)
            d.polygon([(p * S, q * S) for p, q in [(a + 6, y + 14), (a + 42, y + 14), (a + 36, y + 62), (a + 12, y + 62)]],
                      fill="#fdba74", outline=MUC, width=2 * S)
            if duoi:
                d.text(((a + 24) * S, (y + 76) * S), duoi, font=_f(14), fill=MUC, anchor="mm")
    return _Khoi(n * 56, 64 + (22 if duoi else 0), v, ten)


def nhan_dan(ten, gt, mau="vang"):
    """Một cái nhãn (tên) buộc vào một hộp (giá trị): hình ảnh của biến."""
    wt = _rong(ten, _f(20, True, True)) + 34
    wg = max(64, _rong(gt, _f(24, True)) + 32)

    def v(d, x, y):
        d.polygon([(p * S, q * S) for p, q in [(x, y + 26), (x + 14, y + 6), (x + wt, y + 6), (x + wt, y + 46), (x + 14, y + 46)]],
                  fill=MAU["lam"], outline="#1d4ed8", width=2 * S)
        d.text(((x + (wt + 12) / 2) * S, (y + 26) * S), ten, font=_f(20, True, True), fill=MUC, anchor="mm")
        d.line([((x + wt) * S, (y + 26) * S), ((x + wt + 34) * S, (y + 26) * S)], fill=VIEN, width=3 * S)
        _o(d, x + wt + 34, y, wg, 52, gt, MAU[mau], True, co=24)
    return _Khoi(wt + 34 + wg, 52, v)


def chay(code):
    """Chạy code thật, trả về chữ hiện ra màn hình."""
    import contextlib
    import io
    ra = io.StringIO()
    with contextlib.redirect_stdout(ra):
        exec(code, {})
    return ra.getvalue().rstrip("\n")


DON = [("D01", 2, 30000), ("D02", 1, 25000), ("D03", 1, 30000), ("D04", 2, 35000), ("D05", 1, 25000)]


def ve_het():
    tien_dau = DON[0][1] * DON[0][2]
    ve("tn-0-1a", [bang(["Mã đơn", "Số ly", "Giá một ly"], [list(r) for r in DON], "bảng đơn")],
       "tính tiền từng đơn, rồi cộng cả năm",
       [bang(["Mã đơn", "Tiền"], [[DON[0][0], tien_dau]] + [[r[0], "?"] for r in DON[1:]], "ghi vào vở",
             to_o={(0, 1): "xanh", (1, 1): "vang", (2, 1): "vang", (3, 1): "vang", (4, 1): "vang"}),
        gia("Tổng = ?")])
    ve("tn-0-1b", [chu('"Mình tưởng file CSV\n là một tấm ảnh."', "một lần nghĩ sai")],
       "viết lại thành ba dòng",
       [bang(["Dòng", "Ghi vào trang Sổ lỗi"],
             [["Mình nghĩ gì", "CSV là một tấm ảnh"], ["Thật ra là gì", "CSV là tệp chữ chứa bảng"],
              ["Quy tắc rút ra", "Mở CSV ra sẽ thấy chữ"]], to_cot={0: "lam"})], nhan=("Ví dụ: có gì", "Cần ra gì"))
    ve("tn-0-2a", [gia("Chào buổi sáng!", "một câu chào", to="trang")],
       "đặt tên loi_chao cho câu chào, rồi cho câu đó hiện lên",
       [nhan_dan("loi_chao", "Chào buổi sáng!"), chu(chay('print("Chào buổi sáng!")'), "màn hình")], nhan=VI_DU)
    ve("tn-0-2b", [chu('mon = "Trà đào', "dòng code bị hỏng")],
       "tìm chỗ thiếu và sửa cho máy chạy được",
       [nhan_dan("mon", "Trà đào", "xanh"), chu("(chạy xong, không còn chữ đỏ)", "màn hình")], nhan=VI_DU)


def chen_het():
    chen("bai-0-2", "# Đặt tên loi_chao", "tn-0-2a", "Một câu chào được gắn tên loi_chao rồi hiện lên màn hình", CAU)
    chen("bai-0-2", "# cau_sua =", "tn-0-2b", "Dòng code thiếu một dấu được sửa để máy giữ được dòng chữ", CAU)


if __name__ == "__main__":
    ve_het()
    chen_het()

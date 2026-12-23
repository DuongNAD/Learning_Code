"""Ví dụ thêm cho Module 3: pandas, giải thích chậm.

Chạy từ trong thư mục code:  python m3b_examples.py
Mọi bảng trong file này là dữ liệu mô phỏng.
"""
import pandas as pd


# Bài 3.1: đọc file, lọc, ô trống
def doc_don_hang():
    df = pd.read_csv("data/don_hang.csv")
    print(df.shape)
    print(df.head(3)[["ma_don", "san_pham", "so_luong", "don_gia"]])
    return df


def mo_ta():
    df = pd.read_csv("data/don_hang.csv")
    print(df.describe())


def loc_hai_buoc():
    df = pd.read_csv("data/don_hang.csv")
    mat_na = df["danh_muc"] == "Thời trang"
    print(mat_na.head(6))
    thoi_trang = df[mat_na]
    print(thoi_trang[["ma_don", "san_pham"]])


def loc_va_iloc():
    df = pd.read_csv("data/don_hang.csv")
    nhieu = df[df["so_luong"] >= 8]
    print(nhieu.loc[8, "san_pham"])
    print(nhieu.iloc[2, 3])


def bo_hay_dien():
    gia = pd.Series([10, 20, None, 30])
    print(gia.mean())
    print(gia.dropna().mean())
    print(gia.fillna(0).mean())


def trung_binh_bo_trong(ds):
    """Mô phỏng mean() bỏ qua ô trống bằng Python thuần."""
    tong = 0
    dem = 0
    for x in ds:
        if x is not None:
            tong = tong + x
            dem = dem + 1
    return tong / dem


# Bài 3.2: groupby trên 6 hàng nhìn thấy hết
def bang_6_hang():
    return pd.DataFrame({
        "quan": ["A", "B", "A", "C", "B", "A"],
        "tien": [30, 20, 50, 40, 25, 10],
    })


def tong_theo_quan():
    ban = bang_6_hang()
    tong = ban.groupby("quan")["tien"].sum()
    print(tong.sort_values(ascending=False))


def gop_nhom(dong):
    """Mô phỏng groupby + sum bằng dict."""
    tong = {}
    for quan, tien in dong:
        tong[quan] = tong.get(quan, 0) + tien
    return tong


# Bài 3.2: merge trên hai bảng nhỏ
def hai_bang_nho():
    don = pd.DataFrame({"ma_don": ["D1", "D2", "D3"],
                        "ma_kh": ["K1", "K2", "K9"]})
    khach = pd.DataFrame({"ma_kh": ["K1", "K2", "K3"],
                          "ten": ["An", "Bình", "Chi"]})
    return don, khach


def ghep_inner():
    don, khach = hai_bang_nho()
    gop = don.merge(khach, on="ma_kh", how="inner")
    print(gop)
    print(len(don), len(gop))


def ghep_left():
    don, khach = hai_bang_nho()
    gop = don.merge(khach, on="ma_kh", how="left")
    print(gop)
    print(len(don), len(gop))


def khoa_trung():
    don, khach = hai_bang_nho()
    khach2 = pd.DataFrame({"ma_kh": ["K1", "K1", "K2"],
                           "ten": ["An", "An (ghi lại)", "Bình"]})
    gop = don.merge(khach2, on="ma_kh", how="left")
    print(gop)
    print(len(don), len(gop))


def them_cot_thu():
    nho = pd.DataFrame({"mon": ["trà", "bánh"],
                        "so_ly": [2, 3], "gia": [30, 15]})
    ban_sao = nho.copy()
    ban_sao["tien"] = ban_sao["so_ly"] * ban_sao["gia"]
    print(ban_sao)
    print(list(nho.columns))


# Bài 3.3: cột mới, ngày tháng, nhiều phép tính
def doc_ban_hang():
    return pd.read_csv("data/ban_hang.csv")


def xem_ban_hang():
    df = doc_ban_hang()
    print(df.shape)
    print(df[["ngay", "san_pham", "so_luong", "don_gia"]].head(3))


def them_cot_khong_copy(bang):
    bang["tien"] = bang["so_luong"] * bang["don_gia"]
    return bang


def them_cot_co_copy(bang):
    moi = bang.copy()
    moi["tien"] = moi["so_luong"] * moi["don_gia"]
    return moi


def thu_copy():
    goc = doc_ban_hang()
    them_cot_co_copy(goc)
    print("tien" in goc.columns)
    them_cot_khong_copy(goc)
    print("tien" in goc.columns)


def ghep_dieu_kien():
    df = them_cot_co_copy(doc_ban_hang())
    la_sach = df["danh_muc"] == "Sách"
    lon = df["so_luong"] >= 10
    print(la_sach.sum(), lon.sum())
    print((la_sach & lon).sum())
    print(len(df[(df["danh_muc"] == "Sách") & (df["so_luong"] >= 10)]))


def dem_danh_muc():
    df = doc_ban_hang()
    print(df["danh_muc"].value_counts())


def chu_va_ngay():
    df = doc_ban_hang()
    print(df["ngay"].iloc[0], type(df["ngay"].iloc[0]))
    df["ngay"] = pd.to_datetime(df["ngay"])
    print(df["ngay"].iloc[0])


def lay_thang():
    df = doc_ban_hang()
    df["ngay"] = pd.to_datetime(df["ngay"])
    df["thang"] = df["ngay"].dt.month
    print(df[["ngay", "thang"]].iloc[[0, 100, 655]])


def dem_theo_thang(cac_ngay):
    """Mô phỏng: đếm đơn theo tháng từ ngày dạng chữ."""
    dem = {}
    for ngay in cac_ngay:
        thang = int(ngay[5:7])
        dem[thang] = dem.get(thang, 0) + 1
    return dem


def bang_co_thang():
    df = them_cot_co_copy(doc_ban_hang())
    df["thang"] = pd.to_datetime(df["ngay"]).dt.month
    return df


def nhieu_phep_tinh():
    df = bang_co_thang()
    bang = df.groupby("thang")["tien"].agg(["count", "sum", "mean"])
    print(bang.round(1).tail(6))


def thang_nhat():
    df = bang_co_thang()
    bang = df.groupby("thang")["tien"].sum()
    print(bang.sort_values(ascending=False).head(3))


def danh_muc_thang_12():
    df = bang_co_thang()
    t12 = df[df["thang"] == 12]
    ket_qua = t12.groupby("danh_muc")["tien"].sum()
    print(ket_qua.sort_values(ascending=False))


def so_voi_trung_binh():
    df = bang_co_thang()
    t12 = df[df["thang"] == 12].groupby("danh_muc")["tien"].sum()
    tb = df.groupby("danh_muc")["tien"].sum() / 12
    print((t12 - tb).sort_values(ascending=False).round(0))


if __name__ == "__main__":
    for ham in [doc_don_hang, mo_ta, loc_hai_buoc, loc_va_iloc, bo_hay_dien,
                tong_theo_quan, ghep_inner, ghep_left, khoa_trung,
                them_cot_thu, xem_ban_hang, thu_copy, ghep_dieu_kien,
                dem_danh_muc, chu_va_ngay, lay_thang, nhieu_phep_tinh,
                thang_nhat, danh_muc_thang_12, so_voi_trung_binh]:
        print("=====", ham.__name__)
        ham()

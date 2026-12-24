"""Ví dụ Bài 4.1 và 4.2: mô phỏng việc máy làm khi vẽ cột.

Chỉ dùng Python thuần để bạn xem được từng bước.
Chạy: python m4b_examples.py
"""


def dem_vao_khoang(gia_tri, so_khoang, thap, cao):
    """Đếm số giá trị rơi vào mỗi khoảng, như histogram."""
    rong = (cao - thap) / so_khoang
    dem = []
    for i in range(so_khoang):
        dem.append(0)
    for x in gia_tri:
        vi_tri = int((x - thap) // rong)
        if vi_tri == so_khoang:
            vi_tri = so_khoang - 1
        dem[vi_tri] = dem[vi_tri] + 1
    return dem


def chieu_cao_cot(gia_tri, day_truc, dinh_truc, cao_hinh):
    """Mỗi cột cao bao nhiêu điểm ảnh trên hình?"""
    ket_qua = []
    for x in gia_tri:
        phan = (x - day_truc) / (dinh_truc - day_truc)
        ket_qua.append(round(phan * cao_hinh))
    return ket_qua


if __name__ == "__main__":
    print(dem_vao_khoang([5, 12, 18, 20, 27, 30], 3, 0, 30))
    so_don = [141, 140, 129]
    print(chieu_cao_cot(so_don, 0, 142, 340))
    print(chieu_cao_cot(so_don, 125, 142, 340))

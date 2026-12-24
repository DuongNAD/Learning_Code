def lay_diem_dau(ds):
    return ds[0]


def bao_cao(ten, ds):
    diem = lay_diem_dau(ds)
    return f"{ten}: {diem}"


print(bao_cao("Lan", [8, 9]))
print(bao_cao("Minh", []))

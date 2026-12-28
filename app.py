CHU_SO = "0123456789ABCDEF"
CAC_HE = (2, 8, 10, 16)


def ve_thap_phan(chuoi, he_nguon):
    chuoi = chuoi.strip()
    if not chuoi:
        raise ValueError("Hãy nhập một số.")

    gia_tri = 0
    cac_buoc = []
    for ky_tu in chuoi:
        so = CHU_SO.find(ky_tu.upper())
        if not ky_tu.isascii() or so < 0 or so >= he_nguon:
            raise ValueError(
                f"Chữ số {ky_tu!r} không hợp lệ trong hệ {he_nguon}."
            )
        moi = gia_tri * he_nguon + so
        cac_buoc.append(f"{gia_tri} × {he_nguon} + {so} = {moi}")
        gia_tri = moi
    return gia_tri, cac_buoc


def tu_thap_phan(gia_tri, he_dich):
    if gia_tri == 0:
        return "0", ["Giá trị bằng 0 nên kết quả là 0."]

    ket_qua = ""
    cac_buoc = []
    while gia_tri > 0:
        thuong, du = divmod(gia_tri, he_dich)
        ky_tu = CHU_SO[du]
        ket_qua = ky_tu + ket_qua
        cac_buoc.append(f"{gia_tri} ÷ {he_dich} = {thuong}, dư {ky_tu}")
        gia_tri = thuong
    return ket_qua, cac_buoc
 

CHU_SO_CUOI_MSSV = 4
PHI_DONG_GOI = 1000 * (CHU_SO_CUOI_MSSV + 1)

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    item = _tim_mon(ma_mon)
    if item is None or so_luong <= 0:
        return False

    so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
    if so_luong_moi > item["con_lai"]:
        return False

def xem_gio_hang():
    if not gio_hang:
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is not None:
            thanh_tien = item["gia"] * so_luong
            tong_tien += thanh_tien
            print(f"- {item['ten']}: số lượng = {so_luong}, thành tiền = {thanh_tien}")
    return tong_tien

def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is not None:
            tong_tien_mon += item["gia"] * so_luong

    tong_phai_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < tong_phai_tra:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is not None:
            item["con_lai"] -= so_luong

    gio_hang.clear()
    return tien_khach_dua - tong_phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
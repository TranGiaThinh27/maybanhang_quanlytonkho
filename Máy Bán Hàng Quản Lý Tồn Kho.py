
danh_sach = {
    1: {"name": "Sting", "giá": 10000, "còn lại": 10},
    2: {"name": "Cà phê", "giá": 20000, "còn lại": 20},
    3: {"name": "Coca",   "giá": 10000, "còn lại": 15},
    4: {"name": "Pepsi",  "giá": 10000, "còn lại": 5},
    5: {"name": "Revive", "giá": 20000, "còn lại": 4},
}

tiencuatao = 100000

def hien_thi_menu():
    print("\n===== MENU =====\n")
    print(f"Số dư hiện tại: {tiencuatao} VND")
    for pid, info in danh_sach.items():
        print(f"{pid}. {info['name']} : {info['giá']} VND (Còn {info['còn lại']})")
    print("0. Thoát")

while True:
    try:
        hien_thi_menu()
        n = int(input("Chọn sản phẩm (ID): "))

        if n == 0:
            print("Cảm ơn bạn đã mua hàng!")
            break

        if n not in danh_sach:
            print("Sản phẩm không tồn tại!")
            continue

        so_luong = int(input("Nhập số lượng: "))
        if so_luong <= 0:
            print("Số lượng phải lớn hơn 0!")
            continue

        sanpham = danh_sach[n]
        tong_tien = sanpham["giá"] * so_luong

        if sanpham["còn lại"] < so_luong:
            print("Không đủ hàng trong kho!")
            continue

        if tiencuatao < tong_tien:
            print("Bạn không đủ tiền để mua số lượng này!")
            continue

        # Thuc hien giao dich
        sanpham["còn lại"] -= so_luong
        tiencuatao -= tong_tien

        print(f"Bạn đã mua {so_luong} {sanpham['name']}")
        print(f"Tổng tiền: {tong_tien} VND")
        print(f"Số dư còn lại: {tiencuatao} VND")

    except ValueError:
        print("Vui lòng nhập số hợp lệ!")  
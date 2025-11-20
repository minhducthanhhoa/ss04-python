products = []   

def them_san_pham():
    print("\n--- Thêm sản phẩm ---")
    ma = input("Nhập mã sản phẩm: ")

    for p in products:
        if p[0] == ma:
            print("Mã sản phẩm đã tồn tại!")
            return

    ten = input("Nhập tên sản phẩm: ")
    so_luong = int(input("Nhập số lượng: "))
    gia = float(input("Nhập giá: "))

    san_pham = (ma, ten, so_luong, gia)
    products.append(san_pham)
    print("Thêm thành công!")


def hien_thi_san_pham():
    print("\n--- Danh sách sản phẩm ---")
    if not products:
        print("Danh sách trống!")
        return

    for p in products:
        print(f"Mã: {p[0]} | Tên: {p[1]} | Số lượng: {p[2]} | Giá: {p[3]}")


def tim_kiem_san_pham():
    print("\n--- Tìm kiếm sản phẩm ---")
    ma = input("Nhập mã cần tìm: ")

    for p in products:
        if p[0] == ma:
            print(f"Tìm thấy Mã: {p[0]}, Tên: {p[1]}, Số lượng: {p[2]}, Giá: {p[3]}")
            return

    print("Không tìm thấy sản phẩm!")


def cap_nhat_san_pham():
    print("\n--- Cập nhật sản phẩm ---")
    ma = input("Nhập mã sản phẩm cần cập nhật: ")

    for i, p in enumerate(products):
        if p[0] == ma:
            ten = input("Nhập tên mới: ")
            so_luong = int(input("Nhập số lượng mới: "))
            gia = float(input("Nhập giá mới: "))

            products[i] = (ma, ten, so_luong, gia)
            print("Cập nhật thành công!")
            return

    print("Không tìm thấy sản phẩm!")


def xoa_san_pham():
    print("\n--- Xóa sản phẩm ---")
    ma = input("Nhập mã cần xóa: ")

    for p in products:
        if p[0] == ma:
            products.remove(p)
            print("Xóa thành công!")
            return

    print("Không tìm thấy sản phẩm để xóa!")

while True:
    print("\n====== MENU QUẢN LÝ SẢN PHẨM ======")
    print("1. Thêm sản phẩm mới")
    print("2. Hiển thị danh sách sản phẩm")
    print("3. Tìm kiếm sản phẩm theo mã")
    print("4. Cập nhật thông tin sản phẩm")
    print("5. Xóa sản phẩm theo mã")
    print("0. Thoát")
    print("===================================")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        them_san_pham()
    elif choice == "2":
        hien_thi_san_pham()
    elif choice == "3":
        tim_kiem_san_pham()
    elif choice == "4":
        cap_nhat_san_pham()
    elif choice == "5":
        xoa_san_pham()
    elif choice == "0":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

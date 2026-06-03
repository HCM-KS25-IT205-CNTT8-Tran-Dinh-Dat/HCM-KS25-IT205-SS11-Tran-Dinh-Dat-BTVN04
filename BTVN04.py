# ==========================
# DANH SÁCH SẢN PHẨM BAN ĐẦU
# ==========================

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]


# ==========================
# HÀM TÌM SẢN PHẨM
# ==========================

def find_product(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


# ==========================
# HIỂN THỊ DANH SÁCH
# ==========================

def show_products():
    if len(product_list) == 0:
        print("\nDanh sách sản phẩm hiện đang trống.")
        return

    print("\nDanh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):

        quantity = product["quantity"]

        if quantity == 0:
            status = "Hết hàng"
        elif quantity <= 5:
            status = "Sắp hết hàng"
        else:
            status = "Còn hàng"

        print(
            f"{index}. Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Tồn kho: {product['quantity']} | "
            f"Đã bán: {product['sold']} | "
            f"Trạng thái: {status}"
        )


# ==========================
# BÁN SẢN PHẨM
# ==========================

def sell_product():
    product_id = input(
        "Nhập mã sản phẩm khách muốn mua: "
    ).strip().upper()

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm cần bán")
        return

    try:
        buy_quantity = int(
            input("Nhập số lượng khách mua: ")
        )

        if buy_quantity <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            return

    except ValueError:
        print("Số lượng mua/Nhập kho không hợp lệ")
        return

    if buy_quantity > product["quantity"]:
        print("Số lượng trong kho không đủ để bán")
        return

    product["quantity"] -= buy_quantity
    product["sold"] += buy_quantity

    total_money = buy_quantity * product["price"]

    print("Bán hàng thành công")
    print(f"Số tiền khách cần thanh toán: {total_money}")


# ==========================
# NHẬP KHO
# ==========================

def import_product():
    product_id = input(
        "Nhập mã sản phẩm cần nhập thêm: "
    ).strip().upper()

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm cần nhập kho")
        return

    try:
        import_quantity = int(
            input("Nhập số lượng nhập thêm: ")
        )

        if import_quantity <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            return

    except ValueError:
        print("Số lượng mua/Nhập kho không hợp lệ")
        return

    product["quantity"] += import_quantity

    print("Nhập kho thành công")


# ==========================
# BÁO CÁO DOANH THU
# ==========================

def revenue_report():

    total_revenue = 0
    total_sold = 0

    best_seller = product_list[0]

    for product in product_list:
        total_sold += product["sold"]

    if total_sold == 0:
        print("Chưa có doanh thu phát sinh.")
        return

    print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

    for index, product in enumerate(product_list, start=1):

        revenue = product["price"] * product["sold"]
        total_revenue += revenue

        print(
            f"{index}. {product['product_name']} | "
            f"Đã bán: {product['sold']} | "
            f"Doanh thu: {revenue}"
        )

        if product["sold"] > best_seller["sold"]:
            best_seller = product

    print(f"\nTổng doanh thu: {total_revenue}")
    print(
        f"Sản phẩm bán chạy nhất: "
        f"{best_seller['product_name']}"
    )


# ==========================
# MENU CHÍNH
# ==========================

while True:

    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        show_products()

    elif choice == "2":
        sell_product()

    elif choice == "3":
        import_product()

    elif choice == "4":
        revenue_report()

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
# =========================
# HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ
# =========================


def show_menu():
    print("\n======= MENU QUẢN LÝ ĐƠN HÀNG =======")
    print("1. Xem danh sách đơn hàng")
    print("2. Tạo mới đơn hàng")
    print("3. Cập nhật trạng thái thanh toán")
    print("4. Tính doanh thu & chiết khấu")
    print("5. Thoát chương trình")
    print("====================================")


def show_orders(orders_list):
    if len(orders_list) == 0:
        print("\n[ERR] Danh sách đơn hàng đang trống")
        return

    print("\n{:<10} {:<25} {:>15} {:<10}".format(
        "Mã HD",
        "Tên đại lý",
        "Giá trị",
        "Trạng thái"
    ))

    print("-" * 65)

    for order in orders_list:
        print("{:<10} {:<25} {:>15,} {:<10}".format(
            order["id"],
            order["name"],
            order["price"],
            order["status"]
        ))


def check_duplicate_id(orders_list, order_id):
    for order in orders_list:
        if order["id"] == order_id:
            return True

    return False


def input_order_id():
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()

        if order_id == "":
            print("[ERR] Mã đơn hàng không được để trống")
        else:
            return order_id


def input_agency_name():
    while True:
        agency_name = input("Nhập tên đại lý: ").strip()

        if agency_name == "":
            print("[ERR] Tên đại lý không được để trống")
        else:
            return agency_name


def input_order_price():
    while True:
        try:
            order_price = int(input("Nhập giá trị đơn hàng: "))

            if order_price <= 0:
                print("[ERR] Giá trị đơn hàng phải lớn hơn 0")
            else:
                return order_price

        except:
            print("[ERR] Giá trị đơn hàng phải là số nguyên")


def add_order(orders_list):
    print("\n===== THÊM MỚI ĐƠN HÀNG =====")

    order_id = input_order_id()

    if check_duplicate_id(orders_list, order_id):
        print("\nERR-01: Mã đơn hàng đã tồn tại")
        return

    agency_name = input_agency_name()
    order_price = input_order_price()

    new_order = {
        "id": order_id,
        "name": agency_name,
        "price": order_price,
        "status": "Unpaid"
    }

    orders_list.append(new_order)

    print("\nThêm đơn hàng thành công")


def update_order_status(orders_list):
    print("\n===== CẬP NHẬT TRẠNG THÁI =====")

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders_list:

        if order["id"] == order_id:

            if order["status"] == "Paid":
                print("\nERR-04: Đơn hàng đã thanh toán trước đó")
                return

            order["status"] = "Paid"

            print("\nCập nhật trạng thái thanh toán thành công")
            return

    print("\nERR-03: Không tìm thấy mã đơn hàng")


def calculate_revenue(orders_list):
    total_revenue = 0

    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    discount_percent = 0

    if total_revenue >= 100000000:
        discount_percent = 5

    discount_money = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_money


def show_revenue_report(orders_list):
    total_revenue, discount_percent, discount_money = calculate_revenue(orders_list)

    print("\n===== BÁO CÁO DOANH THU =====")
    print(f"Tổng doanh thu thực tế: {total_revenue:,} VND")
    print(f"Phần trăm chiết khấu: {discount_percent}%")
    print(f"Tiền chiết khấu: {discount_money:,.0f} VND")


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:

        show_menu()

        try:
            choice = int(input("Mời bạn chọn chức năng: "))

            match choice:

                case 1:
                    show_orders(orders)

                case 2:
                    add_order(orders)

                case 3:
                    update_order_status(orders)

                case 4:
                    show_revenue_report(orders)

                case 5:
                    print("\nCảm ơn bạn đã sử dụng hệ thống")
                    break

                case _:
                    print("\n[ERR] Vui lòng chọn từ 1 đến 5")

        except:
            print("\n[ERR] Dữ liệu nhập vào không hợp lệ")


main()
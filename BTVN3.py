"""
Input
Lựa chọn menu , mã sản phẩm , tên sản phẩm, giá sản phẩm, số lượng sản phẩm 

Output
Danh sách sản phẩm; thông báo thêm, cập nhật, xóa thành công; thông báo lỗi khi dữ liệu không hợp lệ

Giải pháp
Dùng list chứa các dictionary để lưu sản phẩm
Chuẩn hóa mã sản phẩm bằng strip() và upper()
Kiểm tra mã sản phẩm trùng trước khi thêm
Kiểm tra giá và số lượng là số nguyên dương bằng isdigit()
Sử dụng match-case để xử lý menu

Thuật toán
B1: Hiển thị menu
B2: Nhập lựa chọn
B3: Dùng match-case xử lý từng chức năng
B4: Lặp lại đến khi chọn 5
"""

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
""")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")

        case 2:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()

            is_duplicate = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
                    break

            if is_duplicate:
                print("Mã sản phẩm bị trùng")
                continue

            product_name = input("Nhập tên sản phẩm: ").strip()
            price = input("Nhập giá sản phẩm: ").strip()
            quantity = input("Nhập số lượng sản phẩm: ").strip()

            if not price.isdigit() or not quantity.isdigit() or int(price) == 0 or int(quantity) == 0:
                print("Giá hoặc số lượng không hợp lệ")
                continue

            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": int(price),
                "quantity": int(quantity)
            }
            product_list.append(new_product)
            print("Thêm sản phẩm thành công")

        case 3:
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
                continue

            product_name = input("Nhập tên sản phẩm mới: ").strip()
            price = input("Nhập giá mới: ").strip()
            quantity = input("Nhập số lượng mới: ").strip()

            if not price.isdigit() or not quantity.isdigit() or int(price) == 0 or int(quantity) == 0:
                print("Giá hoặc số lượng không hợp lệ")
                continue

            found_product["product_name"] = product_name
            found_product["price"] = int(price)
            found_product["quantity"] = int(quantity)
            print("Cập nhật sản phẩm thành công")

        case 4:
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

            found_index = -1
            for index, product in enumerate(product_list):
                if product["product_id"] == product_id:
                    found_index = index
                    break

            if found_index == -1:
                print("Không tìm thấy mã sản phẩm cần xoá!")
                continue

            product_list.pop(found_index)
            print("Xóa sản phẩm thành công")

        case 5:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
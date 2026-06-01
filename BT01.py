""" 
    Input: cho dữ liệu giỏ hàng: list[]
    từng sản phẩm có thuộc tính: id, tên, số lượng, đơn giá
    Output: kết quả
    1. Xem chi tiết giỏ hàng
        + Xem thông tin từng sản phẩm trong giỏ hàng
    2. Thêm sản phẩm vào giỏ hàng
        + Nhập mã sản phẩm:
            TH1: mã sản phẩm đã tồn tại: nhập số lượng để cộng dồn(validate người dùng nhập k đúng số, số âm)
            TH2: mã sản phẩm không tồn tại: cho nhập tên, số lượng, giá,(kiểm tra số lượng, giá: thoả mãn điều kiện không âm)
    3. Cập nhật số lượng sản phẩm
        + Nhập mã sản phẩm:
            Nếu đã tồn tại thì nhập số lượng mới: validate dữ liệu rồi cập nhật
            Nếu k tồn tại thì thông báo
    4. Xoá sản phẩm trong giỏ hàng
        + Nhập mã sản phẩm cần xoá:
            Kiểm tra mã sản phẩm có tồn tại hay không
                TH1: Nếu có thì xoá: theo index hoặc giá trị
                TH2: Nếu không có thì in thông báo mã sản phẩm k tồn tại
    5. Thoát chương trình
 """

cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:

    print("\n" + "=" * 60)
    print("              HỆ THỐNG QUẢN LÝ GIỎ HÀNG")
    print("=" * 60)

    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    print("=" * 60)

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit() or int(choice) not in range(1, 6):
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    if choice == 1:

        print("\n--- CHI TIẾT GIỎ HÀNG ---")
        print("-" * 95)
        print(
            f"{'STT':<5}| {'Mã SP':<10}| {'Tên Sản Phẩm':<25}| {'SL':<5}| {'Đơn Giá':<15}| {'Thành Tiền'}"
        )
        print("-" * 95)

        total_quantity = 0
        total_money = 0

        stt = 1

        for item in cart_items:

            thanh_tien = item["number"] * item["price"]

            print(
                f"{stt:<5}| "
                f"{item['id']:<10}| "
                f"{item['name']:<25}| "
                f"{item['number']:<5}| "
                f"{item['price']:,}đ".ljust(70)
                + f"| {thanh_tien:,}đ"
            )

            total_quantity += item["number"]
            total_money += thanh_tien
            stt += 1

        print("-" * 95)

        print(f"\nTổng số lượng sản phẩm trong giỏ: {total_quantity}")
        print(f"TỔNG TIỀN THANH TOÁN: {total_money:,}đ")

    elif choice == 2:

        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")

        quantity = input("Nhập số lượng: ")
        price = input("Nhập đơn giá: ")

        if not quantity.isdigit() or not price.isdigit():
            print("Số lượng và đơn giá phải là số!")
            continue

        quantity = int(quantity)
        price = int(price)

        if quantity <= 0 or price < 0:
            print("Số lượng hoặc đơn giá không hợp lệ!")
            continue

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                item["number"] += quantity
                found = True
                print("\nĐã cộng dồn số lượng sản phẩm.")
                break

        if not found:
            cart_items.append({
                "id": product_id,
                "name": product_name,
                "number": quantity,
                "price": price
            })

            print("Thêm sản phẩm thành công")

    elif choice == 3:

        product_id = input("Nhập mã sản phẩm cần cập nhật: ")

        found = False

        for item in cart_items:

            if item["id"] == product_id:

                found = True

                new_quantity = input("Nhập số lượng mới: ")

                if not new_quantity.isdigit():
                    print("Số lượng phải là số!")
                    break

                new_quantity = int(new_quantity)

                if new_quantity <= 0:
                    print("Số lượng không hợp lệ!")
                else:
                    item["number"] = new_quantity
                    print("Cập nhật thành công!")

                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 4:

        product_id = input("Nhập mã sản phẩm cần xóa: ")

        found = False

        for item in cart_items:

            if item["id"] == product_id:

                cart_items.remove(item)
                found = True

                print("Xóa sản phẩm thành công!")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 5:

        print("Cảm ơn bạn đã sử dụng chương trình!")
        break
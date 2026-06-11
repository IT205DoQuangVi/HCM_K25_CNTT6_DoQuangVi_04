# dữ lịu mẫu hóa đơn
bills = [
    {
        "id": "HD001",
        "name": "Bàn phím cơ Corsair",
        "price": 1800000,
        "quantity": 2,
        "discount": 200000,
        "total": 3400000,
        "bill_type": "Vừa" 
    }
]


#validatr
def validate_input(prompt, input_type="string"):
    while True:
        user_input = input(prompt).strip()

        if not user_input:
            print("Dữ liệu không được để trống, nhập lại!")
            continue

        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, nhập lại!")
                continue

        elif input_type == "id":
            return user_input.upper()

        elif input_type == "name":
            return user_input.title()

        return user_input


#menu
def menu():
    print("=" * 80)
    print("1.Hiển thị danh sách hóa đơn")
    print("2.Lập hóa đơn mới")
    print("3.Cập nhật thông tin hóa đơn")
    print("4.Hủy hóa đơn lỗi (Xóa hóa đơn khỏi hệ thống)")
    print("5.Tìm kiếm hóa đơn(Theo tên hoặc HD)")
    print("6.Thống kê phân loại doanh thu(Cao cấp - Lớn - Vừa - Nhỏ)")
    print("0.Thoát chương trình")
    print("=" * 60)


#thêm hóa đơn
def add_bill(bills):
    print("\n===== LẬP HÓA ĐƠN MỚI =====")

    while True:
        bill_id = validate_input("Nhập mã hóa đơn: ", "id")

        is_duplicate = False

        for bill in bills:
            if bill_id.lower() == bill.get('id').lower():
                print("Đã tồn tại hóa đơn với HD đó trong cửa hàng!")
                is_duplicate = True
                break

        if is_duplicate:
            continue

        break

    name = validate_input("Nhập tên sản phẩm: ", "name")
    price = validate_input("Nhập đơn giá: ", "int")
    quantity = validate_input("Nhập số lượng: ", "int")
    discount = validate_input("Nhập voucher giảm giá: ", "int")

    total = price * quantity - discount

    if total < 0:
        total = 0

    bill_type = classify_bill(total)

    new_bill = {
        "id": bill_id,
        "name": name,
        "price": price,
        "quantity": quantity,
        "discount": discount,
        "total": total,
        "bill_type": bill_type
    }

    bills.append(new_bill)

    print("Lập hóa đơn thành công!")


#in hóa đơn
def show_bill(bills):
    if not bills:
        print("Chưa có hóa đơn nào!")
        return

    print(f"==================== Danh sách hóa đơn ====================")

    print(f'{"Mã HD":<8} | {"Sản phẩm":<25} | {"Đơn giá":<15} | {"Số lượng":<5} | {"Giảm giá(Voucher)":<15} | {"Tổng tiền":<15} | {"Phân loại":<15}')

    for bill in bills:
        print(f"{bill.get('id'):<8} | {bill.get('name'):<25} | {bill.get('price'):<15} | {bill.get('quantity'):<8} | {bill.get('discount'):<17} | {bill.get('total'):<15} | {bill.get('bill_type'):<15}")


#hàm tự động phân loại < 1000000 : Nhỏ / 1000000 - 5000000 : vừa / 5000000 - 15000000 : Lớn / > 15000000 : Cao cấp
#hàm này tự động chạy bên trong thêm mới / cập nhật / rà soát lại toàn bộ?
def classify_bill(total):
    if total < 1000000:
        return "Nhỏ"
    elif total <= 5000000:
        return "Vừa"
    elif total <= 15000000:
        return "Lớn"
    else:
        return "Cao cấp"


# cập nhật
def update_bill(bills):
    if not bills:
        print("Chưa có hóa đơn nào!")
        return

    bill_id = validate_input("Nhập mã hóa đơn cần cập nhật: ", "id")

    for bill in bills:
        if bill_id.lower() == bill.get("id").lower():

            print("Đã tìm thấy hóa đơn!")

            bill["name"] = validate_input("Nhập tên sản phẩm mới: ", "name")
            bill["price"] = validate_input("Nhập đơn giá mới: ", "int")
            bill["quantity"] = validate_input("Nhập số lượng mới: ", "int")
            bill["discount"] = validate_input("Nhập voucher mới: ", "int")

            bill["total"] = bill["price"] * bill["quantity"] - bill["discount"]

            if bill["total"] < 0:
                bill["total"] = 0

            bill["bill_type"] = classify_bill(bill["total"])

            print("Cập nhật hóa đơn thành công!")
            return

    print("Không có hóa đơn đó trong danh sách!")

# xóa hóa đơn
def delete_bill(bills):
    if not bills:
        print("Chưa có hóa đơn nào!")
        return

    bill_id = validate_input("Nhập mã hóa đơn cần xóa: ", "id")

    for bill in bills:
        if bill_id.lower() == bill.get("id").lower():
            bills.remove(bill)
            print("Xóa hóa đơn thành công!")
            return
    print("Không tìm thấy mã hóa đơn!")


#tìm hóa đon
def find_bill() :
    find = input("Nhập tên hoặc HD mà bạn muốn tìm: ")
    for bill in bills :
        if (find.lower() == bill.get('id').lower or find.lower() in bill.get('name').lower()) :
            print("Đã tìm thấy hóa đơn theo HD bạn nhập!")
            print(f'{"Mã HD":<8} | {"Sản phẩm":<25} | {"Đơn giá":<15} | {"Số lượng":<5} | {"Giảm giá(Voucher)":<15} | {"Tổng tiền":<15} | {"Phân loại":<15}')
            print(f"{bill.get('id'):<8} | {bill.get('name'):<25} | {bill.get('price'):<15} | {bill.get('quantity'):<8} | {bill.get('discount'):<17} | {bill.get('total'):<15} | {bill.get('bill_type'):<15}")
        print("Không tìm thấy hoa đơn theo HD bạn vừa nhập!")



#Hiển thị số lượng hóa đơn theo từng loai:
def statistic_bill_type(bills):
    small = 0
    medium = 0
    large = 0
    premium = 0

    for bill in bills:
        if bill["bill_type"] == "Nhỏ":
            small += 1
        elif bill["bill_type"] == "Vừa":
            medium += 1
        elif bill["bill_type"] == "Lớn":
            large += 1
        elif bill["bill_type"] == "Cao cấp":
            premium += 1

    print("\n===== THỐNG KÊ PHÂN LOẠI HÓA ĐƠN =====")
    print(f"Hóa đơn Nhỏ     : {small}")
    print(f"Hóa đơn Vừa     : {medium}")
    print(f"Hóa đơn Lớn     : {large}")
    print(f"Hóa đơn Cao cấp : {premium}")


#main
def main():
    while True:
        menu()
        choice = input("Mời nhập lựa chọn: ")

        match choice:
            case "1":
                show_bill(bills)
            case "2":
                add_bill(bills)
            case "3":
                update_bill(bills)
            case "4":
                delete_bill(bills)
            case "5":
                find_bill()
            case "6":
                statistic_bill_type(bills)
            case "0":
                print("Đã thoát, tạm biệt!")
                return
            case _:
                print("Nhập sai, vui lòng nhập lại lựa chọn 0-6")


main()
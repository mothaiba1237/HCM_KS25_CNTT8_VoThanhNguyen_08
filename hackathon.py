list_manager = [
]

def add_bike():
    id = input("Nhập mã xe: ")
    license_plate = input("Nhập biển số xe: ")
    Theoretical_standard = int(input("Nhập định mức lý thuyết: "))
    total_km = int(input("Nhập số km đã di chuyển: "))
    total_fuel_consumption =int(input("Nhập tổng số nhiên liệu tiêu thụ thực tế: "))

    theoretical_consumption = (total_km * Theoretical_standard) / 100
    consumption_difference_index = total_fuel_consumption - theoretical_consumption

    if consumption_difference_index < 0:
        operating_performance_status = "Tiết kiệm"
    elif consumption_difference_index >= 0 and consumption_difference_index < 2:
        operating_performance_status = "Tiêu chuẩn"
    elif consumption_difference_index >= 2 and consumption_difference_index < 8:
        operating_performance_status = "Tiêu hao cao"
    else:
        operating_performance_status = "Quá tải/Thất thoát"

    list_manager.append(
        {
            id : "id",
            license_plate : "license_plate",
            Theoretical_standard: "Theoretical_standard",
            total_km: "total_km",
            total_fuel_consumption: "total_fuel_consumption",
            consumption_difference_index: "consumption_difference_index",
            operating_performance_status: "operating_performance_status"
        }
    )
    print("Thêm thành công!")

def display_bike():
    header = "| Mã xe | Biển số (Tài xế) | Định mức | Số km chạy | Nhiên liêu tiêu thụ | Chênh lệch | Trạng thái hiệu suất |"
    print(header)
    print("_" * len(header))

    for i in list_manager:
        print(f"| {i['id']} | {i['license_plate']} | {i['Theoretical_standard']} | {i['total_km']} | {i['total_fuel_consumption']} | {i['consumption_difference_index']} | {i['operating_performance_status']} |")
    print("_" * len(header))


def delete_bike():
    delete_id = input("Nhập mã xe cần xóa: ")
    for i in list_manager:
        if delete_id == i["id"]:
            delete = input("Bạn có chắc muốn xóa phương tiện này khỏi đội xe không?(Y/N): ")
            if delete == "Y":
                list_manager.remove(i)
                print("Xóa thành công!")
        else:
            print("không tìm thấy mã xe!")
            break
while True:
    print("""
=================MENU=================
1. Hiển thị danh sách đội xe
2. Bổ sung xe mới vào đội
3. Cập nhật nhật ký hành trình
4. Xóa xe khỏi đội quản lý
5. Tìm kiếm phương tiện
6. Thống kê hiệu suất hạm đội
7. Phân loại hiệu suất tự động
8. Thoát chương trình
======================================
""")
    choice = input("mời bạn chọn chức năng (1-8): ")

    match choice:
        case "1":
            display_bike()
        case "2":
            add_bike()
        case "4":
            delete_bike()
        case "8":
            print("Thoát chương trình")
            break
        case _:
            print("Phải chọn chức năng (1-8)!")
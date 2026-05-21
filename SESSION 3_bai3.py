
for employee_number in range(1, 4):

    print("\n--- Đang xử lý nhân viên số", employee_number, "---")

    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")
    if employee_id.strip() == "" or employee_name.strip() == "":

        print("\nCẢNH BÁO: Dữ liệu không hợp lệ. Không thể tạo hồ sơ!")

    else:
        print("Mã nhân viên :", employee_id)
        print("Họ tên       :", employee_name)
        print("Phòng ban    :", department)

print("\nĐã hoàn tất onboarding cho 3 nhân viên!")
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice:
        case "4":
            print("Thoát chương trình")
            break

        case "1":
            print("\n--- CHUỖI DỮ LIỆU GỐC ---")
            print(raw_data)

        case "2":
            print("\n--- BÁO CÁO NHÂN SỰ ĐÃ CHUẨN HÓA ---")
            print("Mã ID\t\t| Họ và Tên\t\t| Số Điện Thoại\t| Phòng Ban")
            print("-" * 65)

            employee_list = raw_data.split("|")
            for employee_raw in employee_list:
                employee_parts = employee_raw.split(";")

                emp_id = employee_parts[0].strip().upper()
                emp_name = employee_parts[1].strip().title()
                emp_dept = employee_parts[3].strip().upper()

                raw_phone = employee_parts[2].strip()
                clean_phone = raw_phone.replace("-", "")

                if clean_phone.isdigit():
                    censored_phone = "******" + clean_phone[6:]
                else:
                    censored_phone = "Invalid Format"

                print(f"{emp_id}\t\t| {emp_name}\t\t| {censored_phone}\t| {emp_dept}")

        case "3":
            print("\n--- TÌM KIẾM NHÂN VIÊN ---")
            search_id = input("Nhập mã nhân viên cần tìm: ")
            clean_search_id = search_id.strip().upper()

            is_found = False

            employee_list = raw_data.split("|")
            for employee_raw in employee_list:
                employee_parts = employee_raw.split(";")
                emp_id = employee_parts[0].strip().upper()

                if emp_id == clean_search_id:
                    emp_name = employee_parts[1].strip().title()
                    emp_dept = employee_parts[3].strip().upper()

                    raw_phone = employee_parts[2].strip()
                    clean_phone = raw_phone.replace("-", "")

                    if clean_phone.isdigit():
                        censored_phone = "******" + clean_phone[6:]
                    else:
                        censored_phone = "Invalid Format"

                    print(f"\n[KẾT QUẢ TÌM THẤY]")
                    print("Mã nhân viên:", emp_id)
                    print("Họ tên:", emp_name)
                    print("Số điện thoại:", censored_phone)
                    print("Phòng ban:", emp_dept)

                    is_found = True
                    break

            if is_found == False:
                print("Không tìm thấy nhân viên")

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

employees = []
next_id = 101

while True:
    print("\n--- MENU ---")
    print("1. Thêm nhân viên")
    print("2. Hiển thị danh sách")
    print("3. Tìm kiếm theo ID")
    print("4. Xóa nhân viên")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        name = input("Nhập tên nhân viên: ").strip()
        while not name:
            name = input("Tên không được để trống, nhập lại: ").strip()

        while True:
            try:
                salary = float(input("Nhập lương: "))
                if salary > 0:
                    break
                else:
                    print("Lương phải là số dương (>0). Nhập lại!")
            except ValueError:
                print("Giá trị không hợp lệ. Nhập lại!")

        employee = {'id': next_id, 'name': name, 'salary': salary}
        employees.append(employee)
        print(f"Thêm nhân viên thành công! ID: {next_id}")
        next_id += 1

    elif choice == "2":
        if not employees:
            print("Chưa có dữ liệu nhân sự!")
        else:
            print("{:<5} {:<20} {:<10}".format("ID", "Tên", "Lương"))
            print("-" * 40)
            for emp in employees:
                print("{:<5} {:<20} {:<10.2f}".format(emp['id'], emp['name'], emp['salary']))

    elif choice == "3":
        try:
            emp_id = int(input("Nhập ID cần tìm: "))
            found = False
            for emp in employees:
                if emp['id'] == emp_id:
                    print(emp)
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy nhân viên có ID {emp_id}!")
        except ValueError:
            print("ID phải là số nnguyên!")
    elif choice == "4":
        try:
            emp_id = int(input("Nhập ID cần xóa: "))
            found = False
            for emp in employees:
                if emp['id'] == emp_id:
                    employees.remove(emp)
                    print(f"Đã xóa nhân viên ID {emp_id} thành công!")
                    found = True
                    break
            if not found:
                print("Không tìm thấy nhân viên để xóa!")
        except ValueError:
            print("ID phải là số nguyên!")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")



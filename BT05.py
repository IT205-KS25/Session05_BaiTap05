while True:
    print("----------------------- MENU -----------------------")
    print("     1. Nhập dữ liệu và xem báo cáo thông kê")
    print("     2. Xem hướng dẫn sử dụng")
    print("     3. Thoát chương trình")
    print("----------------------------------------------------")

    user_choose_str = input("Nhập lựa chọn của bạn: ")
    user_choose_int = int(user_choose_str)

    match user_choose_int:
        case 1: 
            max_student = 0
            top_branch = 0
            low_class_exist = ""
            
            branch_count = int(input("Nhập số lượng chi nhánh: "))
            

            for branch in range(1, branch_count+1):
                total_students = 0
                
                class_count = int(input(f"Nhập số lượng lớp học của chi nhánh {branch}: "))

                print(f"\n-------- CHI NHÁNH {branch} --------")

                for classroom in range(1, class_count+1):
                    while True:
                        student_amount = int(input(f"Nhập số học viên lớp {classroom}: "))
                        if student_amount < 0:
                            print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                            continue
                        else:
                            break
                    total_students += student_amount
                    
                    if max_student < total_students:
                        max_student = total_students
                        top_branch = branch

                    if student_amount < 10:
                        low_class_exist += f"     Chi nhánh {branch} - Lớp {classroom}\n"
                print("-"*30)  
                print(f"Chi nhánh {branch} có tổng {total_students} học viên\n\n")
            print("-------------------------------------- THỐNG KÊ --------------------------------------")
            print(f"    Chi nhánh có tổng số học viên cao nhất: {top_branch} - {max_student} học viên")
            if low_class_exist == "":
                print("    Không có lớp nào dưới 10 học viên ")
            else:
                print("    Danh Sách Lớp Dưới 10 Học Viên:")
                print(low_class_exist)
            print("--------------------------------------------------------------------------------------\n\n")
        
        case 2:
            print("\nHƯỚNG DẪN:")
            print(" 1. Nhập số chi nhánh")
            print(" 2. Nhập số lớp học")
            print(" 3. Nhập số học viên từng lớp\n")
        case 3:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ. Hãy chọn lại !")
            continue
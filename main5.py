print("=================================================================")
print("          KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI                ")
print("=================================================================\n")

# VÒNG LẶP NGOÀI: Giúp quản lý nhập liên tục nhiều nhân viên
while True:
    print("[Nhập thông tin nhân viên]")
    
    # --- VALIDATION 1: Employee ID ---
    while True:
        employee_id = input("1. Enter Employee ID: ").strip()
        if not employee_id:
            print("   [!] LỖI: Mã nhân viên không được để trống. Vui lòng nhập lại!\n")
            continue
        break

    # --- VALIDATION 2: Full Name ---
    while True:
        full_name = input("2. Enter Full Name: ").strip()
        if not full_name:
            print("   [!] LỖI: Họ và tên không được để trống. Vui lòng nhập lại!\n")
            continue
        break

    # --- VALIDATION 3: Current Salary ---
    while True:
        salary_str = input("3. Enter current Salary in VND (Number > 0): ").strip()
        if not salary_str:
            print("   [!] LỖI: Lương không được để trống. Vui lòng nhập lại!\n")
            continue
        current_salary = float(salary_str)
        if current_salary <= 0:
            print("   [!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!\n")
            continue
        break

    # --- VALIDATION 4: Performance Score (KPI) ---
    while True:
        score_str = input("4. Enter Performance Score (1.0 to 5.0): ").strip()
        if not score_str:
            print("   [!] LỖI: Điểm KPI không được để trống. Vui lòng nhập lại!\n")
            continue
        performance_score = float(score_str)
        if performance_score < 1.0 or performance_score > 5.0:
            print("   [!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!\n")
            continue
        break

    # --- VALIDATION 5: Experience Years ---
    while True:
        exp_str = input("5. Enter Year of Experience (Integer >= 0): ").strip()
        if not exp_str:
            print("   [!] LỖI: Số năm kinh nghiệm không được để trống!\n")
            continue
        experience_years = int(exp_str)
        if experience_years < 0:
            print("   [!] LỖI: Số năm kinh nghiệm không thể âm. Vui lòng nhập lại!\n")
            continue
        break


    # --- HIỂN THỊ KẾT QUẢ 1: E-PROFILE CẬP NHẬT ---
    print("\n-------------------------------------------------")
    print("                E-PROFILE CẬP NHẬT                ")
    print("-------------------------------------------------")
    print(f" - ID: {employee_id}")
    print(f" - Name: {full_name}")
    print(f" - Salary: {current_salary:,.0f} VND") # Định dạng dấu phẩy hàng nghìn
    print(f" - KPI Score: {performance_score} / 5.0")
    print(f" - Experience: {experience_years} years")
    print("=================================================")


    # --- HIỂN THỊ KẾT QUẢ 2: IT SYSTEM LOG ---
    print("                   IT SYSTEM LOG                 ")
    print("-------------------------------------------------")
    # Sử dụng hàm type() để in ra kiểu dữ liệu của biến theo đúng yêu cầu đề bài
    print(f"employee_id       | {type(employee_id)}")
    print(f"employee_name     | {type(full_name)}")
    print(f"current_salary    | {type(current_salary)}")
    print(f"performance_score | {type(performance_score)}")
    print(f"experience_years  | {type(experience_years)}")
    print("-------------------------------------------------\n")


    # --- ĐIỀU HƯỚNG VÒNG LẶP NGOÀI ---
    choice = input("Do you want to enter another employee? (y/n): ").strip().lower()
    print()
    if choice != 'y':
        print("Đang tắt Kiosk... Tạm biệt!")
        break
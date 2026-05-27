branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo",
]

daily_revenues = [1550000, 2800000, 920000, 4500000, 1100000]

target_achieved = [True, True, False, True, False]

while True:
    choice = int(input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình

Nhập lựa chọn của bạn (1-4): 
"""))

    match choice:
        case 1:
            print("\n---- BÁO CÁO DOANH THU TỔNG HỢP ----")
            print(f"{'Tên Cơ Sở':30} | {'Doanh Thu':12} | Trạng Thái")
            print("-" * 65)

            total = 0

            for i in range(len(branch_names)):
                branch = branch_names[i]
                revenue = daily_revenues[i]
                status = target_achieved[i]
                if status == True:
                    result = "Đạt"
                else:
                    result = "Không Đạt"

                print(f"{branch:30} | {revenue:<12} | {result}")

                total += revenue

            print("-" * 65)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total} VND\n")

        case 2:
            max_revenue = max(daily_revenues)
            max_index = daily_revenues.index(max_revenue)

            min_revenue = min(daily_revenues)
            min_index = daily_revenues.index(min_revenue)

            print("\n==== THỐNG KÊ CƠ SỞ NỔI BẬT ====")

            print(
                f"Cơ sở có doanh thu CAO NHẤT: "
                f"{branch_names[max_index]} "
                f"({max_revenue} VND)"
            )

            print(
                f"Cơ sở có doanh thu THẤP NHẤT: "
                f"{branch_names[min_index]} "
                f"({min_revenue} VND)\n"
            )

        case 3:
            failed_branches = []

            for i in range(len(branch_names)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])

            print("\n==== DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ====")

            if failed_branches == []:
                print("Không có cơ sở nào không đạt chỉ tiêu.\n")
            else:
                print(failed_branches)
                print()

        case 4:
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!\n")

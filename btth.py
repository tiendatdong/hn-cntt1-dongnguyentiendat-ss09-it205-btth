branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]  # VNĐ
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    try:
        choose = int(input("Nhập lựa chọn của bạn (1-4): "))
    except ValueError:
        print("Lỗi, lựa chọn không hợp lệ!")
        continue
    if choose == 1:
        print("\nBÁO CÁO DOANH THU TỔNG HỢP")
        print("Tên chi nhánh | Doanh thu (VNĐ) | Trạng thái")
        print("---------------------------------------------")
        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"
            print(branch_names[i], "|", daily_revenues[i], "|", status)
        print("---------------------------------------------")
        print("Tổng doanh thu toàn hệ thống:", sum(daily_revenues), "VNĐ")
    elif choose == 2:
        max_rev = max(daily_revenues)
        min_rev = min(daily_revenues)
        max_index = daily_revenues.index(max_rev)
        min_index = daily_revenues.index(min_rev)
        print("\nChi nhánh có doanh thu CAO NHẤT:")
        print(branch_names[max_index], "-", max_rev, "VNĐ")
        print("Chi nhánh có doanh thu THẤP NHẤT:")
        print(branch_names[min_index], "-", min_rev, "VNĐ")
    elif choose == 3:
        failed_branches = []
        for i in range(len(branch_names)):
            if not target_achieved[i]:
                failed_branches.append(branch_names[i])
        print("\nDanh sách cơ sở kém (Không đạt chỉ tiêu):")
        print(failed_branches)
    elif choose == 4:
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
#
# Bài toán: Hệ thống giải mã dữ liệu kho hàng
#
# Input:
# - raw_batch: chuỗi dữ liệu lô hàng có sẵn trong mã nguồn, kiểu string
# - choice: lựa chọn chức năng của người dùng, kiểu string
# - serial_find: 2 số cuối serial người dùng muốn tìm, kiểu string
#
# Output:
# - Chức năng 1: In ra chuỗi dữ liệu gốc
# - Chức năng 2: In báo cáo kiểm kê gồm:
#   MÃ SP | XUẤT XỨ | NĂM SX | SERIAL | TRẠNG THÁI
# - Chức năng 3: In sản phẩm có đuôi serial phù hợp hoặc thông báo không tìm thấy
# - Chức năng 4: In thông báo thoát chương trình
#
# Đề xuất giải pháp:
# - Dùng split(";") để tách từng mã sản phẩm trong lô hàng
# - Dùng strip() để xóa khoảng trắng thừa
# - Dùng upper() để chuẩn hóa mã sản phẩm về chữ hoa
# - Dùng split("-") để tách mã sản phẩm thành 4 phần:
#   loại sản phẩm, quốc gia, năm sản xuất, serial
# - Dùng isdigit() để kiểm tra serial có toàn số hay không
# - Nếu serial toàn số thì trạng thái là Pass
# - Nếu serial có chữ thì trạng thái là Lỗi Serial - Reject
# - Dùng vòng lặp while True để hiển thị menu liên tục
# - Dùng if elif else để xử lý từng chức năng
#
# Edge cases:
# - Serial sai định dạng: dùng isdigit() để kiểm tra
# - Người dùng nhập dư khoảng trắng khi tra cứu: dùng strip()
# - Người dùng nhập sai menu hoặc nhập chữ: không ép int ngay, kiểm tra bằng chuỗi
#
# Thiết kế thuật toán:
# Bước 1: Khai báo raw_batch
# Bước 2: Dùng while True để tạo menu
# Bước 3: Nhập lựa chọn từ người dùng
# Bước 4: Nếu chọn 1 thì in dữ liệu gốc
# Bước 5: Nếu chọn 2 thì tách dữ liệu, chuẩn hóa, kiểm tra serial và in báo cáo
# Bước 6: Nếu chọn 3 thì nhập 2 số cuối serial, sau đó duyệt từng sản phẩm để tìm
# Bước 7: Nếu chọn 4 thì in thông báo và break
# Bước 8: Nếu nhập sai thì báo lỗi và quay lại menu


# (2) TRIỂN KHAI CODE

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    print("===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == "1":
        print(raw_batch)

    elif choice == "2":
        product_list = raw_batch.split(";")
        valid_product = 0
        total_product = len(product_list)

        print("===== BÁO CÁO KIỂM KÊ KHO HÀNG =====")
        print(f"{'MÃ SP':^10} | {'XUẤT XỨ':^10} | {'NĂM SX':^10} | {'SERIAL':^10} | {'TRẠNG THÁI':^20}")

        for product in range(1, len(product_list) + 1):
            product_code = product_list[product - 1].strip().upper()
            product_part = product_code.split("-")

            if len(product_part) != 4:
                print("Mã sản phẩm sai cấu trúc")
                continue

            product_type = product_part[0]
            country_code = product_part[1]
            year_product = "20" + product_part[2]
            serial_product = product_part[3]

            if serial_product.isdigit():
                status = "Pass"
                valid_product += 1
            else:
                status = "Lỗi Serial - Reject"

            print(f"{product_type:^10} | {country_code:^10} | {year_product:^10} | {serial_product:^10} | {status:^20}")

        print(f"Đã giải mã thành công {valid_product} sản phẩm hợp lệ / Tổng số {total_product} sản phẩm.")

    elif choice == "3":
        serial_find = input("Nhập 2 số cuối của Serial cần tìm: ").strip()
        product_list = raw_batch.split(";")
        is_found = False

        for product_find in range(1, len(product_list) + 1):
            product_code = product_list[product_find - 1].strip().upper()
            product_part = product_code.split("-")

            if len(product_part) != 4:
                continue

            product_type = product_part[0]
            country_code = product_part[1]
            year_product = "20" + product_part[2]
            serial_product = product_part[3]

            if serial_product[-2:] == serial_find:
                is_found = True

                if serial_product.isdigit():
                    status = "Pass"
                else:
                    status = "Lỗi Serial - Reject"

                print("===== THÔNG TIN SẢN PHẨM TÌM THẤY =====")
                print(f"Mã sản phẩm: {product_type}")
                print(f"Xuất xứ: {country_code}")
                print(f"Năm sản xuất: {year_product}")
                print(f"Serial: {serial_product}")
                print(f"Trạng thái: {status}")

        if is_found == False:
            print("Không tìm thấy sản phẩm phù hợp")

    elif choice == "4":
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break

    else:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")

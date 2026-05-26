# 1. PHÂN TÍCH INPUT / OUTPUT
# INPUT:
# - ma_nhan_vien: kiểu string
# - ho_ten: kiểu string
# - phong_ban: kiểu string

# OUTPUT:
# - In ra Phiếu Hồ sơ Nhân sự điện tử nếu dữ liệu hợp lệ
# - Hiển thị cảnh báo lỗi nếu:
#   + Mã nhân viên bị rỗng
#   + Họ tên bị rỗng
#   + Chỉ chứa khoảng trắng

# 2. GIẢI PHÁP
# - Dùng vòng lặp for chạy đúng 3 lần
# - Mỗi lần:
#   + Nhập mã nhân viên
#   + Nhập họ tên
#   + Nhập phòng ban
# - Dùng hàm strip() để loại bỏ khoảng trắng
# - Kiểm tra:
#   + Nếu mã nhân viên hoặc họ tên rỗng
#       => báo lỗi và không in phiếu
#   + Ngược lại
#       => in phiếu hồ sơ điện tử

# 3. PSEUDOCODE
# FOR từ 1 đến 3:
#     nhập mã nhân viên
#     nhập họ tên
#     nhập phòng ban
#     nếu mã nhân viên rỗng hoặc họ tên rỗng:
#     in cảnh báo lỗi
#     ngược lại:
#     in phiếu hồ sơ
#     in thông báo hoàn thành

# 4. TRIỂN KHAI CODE 
print(" HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ TECHCORP ")

# Vòng lặp nhập đúng 3 nhân viên
for i in range(1, 4):

    print(f"\n----- NHẬP THÔNG TIN NHÂN VIÊN {i} -----")

    # Nhập dữ liệu
    ma_nhan_vien = input("Nhập mã nhân viên: ").strip()
    ho_ten = input("Nhập họ và tên: ").strip()
    phong_ban = input("Nhập phòng ban: ").strip()

    # Kiểm tra dữ liệu hợp lệ
    if ma_nhan_vien == "" or ho_ten == "":
        print("\nCẢNH BÁO:")
        print("Mã nhân viên hoặc Họ tên không hợp lệ!")
        print("Không thể tạo hồ sơ nhân sự.\n")

    else:
        # In phiếu hồ sơ điện tử
        print("     PHIẾU HỒ SƠ NHÂN SỰ")
        print(f"Mã nhân viên : {ma_nhan_vien}")
        print(f"Họ và tên    : {ho_ten}")
        print(f"Phòng ban    : {phong_ban}")
        print("Hồ sơ đã được tạo thành công!\n")

# Kết thúc chương trình
print(" ĐÃ HOÀN TẤT NHẬP HỒ SƠ CHO 3 NHÂN VIÊN ")

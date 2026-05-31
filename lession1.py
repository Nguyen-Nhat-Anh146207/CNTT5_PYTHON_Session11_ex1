# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Tạo tuple mới sau khi cập nhật giá bán
product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)

# Tuple product_info ban đầu có 4 phần tử 
# Phần tử "SP001" đang nằm ở index 0 
# Vì sao dòng sau lấy sai mã sản phẩm vì truyền sai index phải truyền index =0
# Phần tử "Áo polo nam" đang nằm ở index 1
# Vì sao dòng sau lấy sai tên sản phẩm vì truyền sai index phải truyền index =1
# Vì sao dòng sau gây lỗi?
# product_length = product_info.length() 
# Vì tuple trong Python không có phương thức length()
# Muốn đếm số phần tử trong tuple, cần dùng hàm len()
# Vì sao dòng sau không hợp lệ?
# product_info[3] = 279000
# Vì tuple là kiểu dữ liệu immutable 
# Tuple có cho phép sửa trực tiếp phần tử không: không vì tuple là bất biến

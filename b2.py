# (1) Phân tích lỗi
# 1. new_prescription = old_prescription không tạo list mới mà chỉ tạo thêm một tham chiếu đến cùng vùng nhớ, nên append() làm thay đổi cả hai list.

# 2. Các cách copy list:
# old_prescription.copy()
# old_prescription[:]
# list(old_prescription)

# 3. replace() không có tác dụng vì String là immutable, nó trả về chuỗi mới nhưng không tự cập nhật giá trị cũ.

# 4. Cú pháp đúng:
# new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
# (2) Code sửa

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)
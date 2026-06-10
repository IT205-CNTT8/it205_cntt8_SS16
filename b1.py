# (1) Phân tích lỗi
# 1.strip() và title() không thay đổi chuỗi gốc vì String là immutable (bất biến), chúng trả về chuỗi mới.

# 2.Cần gán lại:
# raw_diagnosis = raw_diagnosis.strip().title()

# 3.extend() với String sẽ thêm từng ký tự vào list nên xuất hiện 'v', 'i', 'E', 'm', ....

# 4.Để thêm nguyên chuỗi vào list, dùng:
# append()

# (2) Code sửa

patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)
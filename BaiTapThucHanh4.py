# 1. Nhập dữ liệu từ bàn phím
student_name = input("Nhập tên sinh viên: ")
student_age = int(input("Nhập tuổi: "))
student_avgscore = float(input("Nhập điểm trung bình: "))
bonus_score = student_avgscore + 0.5

print("\n--- THÔNG TIN SINH VIÊN ---")
print(f"Tên sinh viên: {student_name}")
print(f"Kiểu dữ liệu đang lưu tên là: {type(student_name)}")
print(f"Tuổi: {student_age}")
print(f"Kiểu dữ liệu đang lưu tuổi là: {type(student_age)}")
print(f"Điểm trung bình: {student_avgscore}")
print(f"Kiểu dữ liệu đang lưu điểm trung bình là: {type(student_avgscore)}")
print(f"Điểm sau thưởng: {bonus_score}")
print(f"Kiểu dữ liệu đang lưu điểm bonus là: {type(bonus_score)}")
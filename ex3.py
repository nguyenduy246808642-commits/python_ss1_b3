
# Input nhập vào 1 string 
# Output kì vọng đúng định dạng  Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
# Các ham sử dụng print, input

# Code
name_patient = input("Nhập tên bệnh nhân: ")
pass_BA = input("Nhập mã bệnh án: ")
change = input("Chuyển tới: [Khoa/Phòng khám] : ")

print(" ---Phiếu khám bệnh điện tử ---")
print(f"Bệnh nhân: [{name_patient}]")
print(f"Mã bệnh án: [{pass_BA}]")
print(f"Chuyển tới: [{change}]")


patient = int(input('Mời bạn nhập mã bênh nhân: '));
temp = float(input('Mời bạn nhập nhiệt độ cơ thể: '));
heart_rate = int(input('Mời bạn nhập nhịp tim: '));

patient_code = "BN" + str(patient);

print("---KẾT QUẢ CHUẨN ĐOÁN DỮ LIỆU---");
print("Mã bệnh nhân: ",patient_code);
print(f"Nhiệt độ cơ thể: {temp} độ C");
print(f"Nhịp tim: {heart_rate} nhịp/phút");
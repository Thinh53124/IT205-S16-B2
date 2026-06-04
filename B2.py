"""
Phân tích lỗi:

- Dòng lệnh new_prescription = old_prescription không tạo ra một List mới mà chỉ tạo thêm một biến tham chiếu đến cùng một đối tượng List trong bộ nhớ. Vì vậy khi gọi new_prescription.append("Oresol"), danh sách gốc yesterday_prescription cũng bị thay đổi.

- Để tạo bản sao độc lập của List có thể dùng:
    + old_prescription.copy()
    + old_prescription[:]
    + list(old_prescription)

- Lệnh new_prescription[0].replace("Panadol", "Paracetamol") không có tác dụng vì String trong Python là immutable (bất biến). Phương thức replace() trả về một chuỗi mới nhưng kết quả không được gán lại vào phần tử trong List.

- Để cập nhật thực sự phần tử tại index 0, cần gán lại:
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
"""

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()

    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")

    new_prescription.append("Oresol")

    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)
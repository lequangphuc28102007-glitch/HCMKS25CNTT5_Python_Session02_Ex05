
age = int(input("Nhập tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập đường huyết (mg/dL): "))


# Kiểm tra dữ liệu âm vô lý
if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")


else:

    # Kiểm tra tuổi
    if age < 75:

        # Kiểm tra huyết áp
        if 90 <= systolic_bp <= 140:

            # Kiểm tra đường huyết
            if blood_sugar < 150:
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

            else:
                print("TỪ CHỐI PHẪU THUẬT")
                print("Lý do: Đường huyết quá cao")

        else:
            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Huyết áp ngoài ngưỡng an toàn")

    else:
        print("TỪ CHỐI PHẪU THUẬT")
        print("Lý do: Tuổi vượt giới hạn cho phép")
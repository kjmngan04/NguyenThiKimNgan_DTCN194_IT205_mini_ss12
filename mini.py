oto = []

user_id = 1
while True:
    print("==============================")
    print("QUẢN LÝ BÃI XE - SMART PARKING")
    print("==============================")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã(id)")
    print("4. Xóa xe khỏi bãi (khi ra xe)")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn từ 1-5: ")
    match choice:
        case "1":
            name = input("Nhập tên chủ xe: ")
            print(name)
            if name == "":
                print("Tên chủ xe không được để trống, vui lòng nhập lại")
                continue
            type_oto = input("Nhập loại xe: ")
            print(type_oto)
            if type_oto == "":
                print("Loại xe không đươc để trống, vui lòng nhập lại")
                continue
            
            xe = {
                "id": user_id,
                "type": type_oto,
                "owner": name
            }

            oto.append(xe)
            print(f"Đã thêm thành công xe {user_id}")
            user_id += 1

        case "2":
            if len(oto) == 0:
                print("  Bai xe hien dang trong!")
            else:
                print(f"  {'ID':<6} | {'Loai xe':<15} | {'Chu xe'}")
                print("  " + "-" * 40)
                for xe in oto:
                    print(f"  {xe['id']:<6} | {xe['type']:<15} | {xe['owner']}")

        case "3":
            id_can_tim = int(input("Nhập id từ bàn phím: "))
            tim_thay = False
            if tim_thay == False:
                print("Không tìm thấy xe")
            
                for xe_oto in oto:
                    if xe_oto["id"] == id_can_tim:
                        print(f" Tim thay xe: {xe_oto}")
                        tim_thay = True
                        break
        case "4":
            id_can_xoa = int(input("Nhập id cần xóa: "))
            tim_thay = False
            if tim_thay == False:
                print("Không tìm thấy xe")
            
                for xe_oto in oto:
                    if xe_oto["id"] == id_can_xoa:
                        oto.remove(xe_oto)
                        print(f"Đã xóa xe {xe_oto} thành công")
                        tim_thay = True
                        break

        case "5":
            print("Thoát chương trình")
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại")










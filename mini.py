ds_xe = []
next_id = 1

while True:
    print("=========================================")
    print("======QUẢN LÝ BÃI XE - SMART PARKING=====")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã (id)")
    print("4. Xóa xe khỏi bãi (khi xe ra)")
    print("5. Thoát")
    print("=========================================")

    choice = int(input("Nhập lựa chọn của bạn: "))

    match choice:
        case 1:
            while True:
                loai_xe = input("Nhập loại xe: ").strip()
                if loai_xe != "":
                    break
                print("Loại xe không được để trống!")

            while True:
                chu_xe = input("Nhập chủ xe: ").strip()
                if chu_xe != "":
                    break
                print("Chủ xe không được để trống!")

            xe = {
                "id": next_id,
                "type": loai_xe,
                "owner": chu_xe
            }

            ds_xe.append(xe)
            print("Thêm xe thành công!")

            next_id += 1

        case 2:
            if len(ds_xe) == 0:
                print("Bãi xe đang trống!")
            else:
                print("Danh sách xe trong bãi :")
                for xe in ds_xe:
                    print(f"Id:{vehicle[id]} | loại xe:{vehicle[type]} | chủ xe:{vehicle[owner]}")
        case 3:
            id_car = int(input("Nhập ID cần tìm: "))
            tim_thay = False

            for xe in ds_xe:
                if xe["id"] == id_car:
                    print(xe)
                    tim_thay = True
                    break

            if not tim_thay:
                print("Không tìm thấy xe!")
        
        case 4:
            id_car = int(input("Nhập ID xe cần xóa: "))
            tim_thay = False

            for xe in ds_xe:
                if xe["id"] == id_car:
                    ds_xe.remove(xe)
                    print("Xe đã rời bãi!")
                    tim_thay = True
                    break

            if not tim_thay:
                print("Không tìm thấy xe để xóa !")

        case 5:
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
            



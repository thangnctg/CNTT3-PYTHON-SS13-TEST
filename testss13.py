
smart_parking = [
    {'id': 1, 'type': 'Xe may', 'owner': 'Nguyen Van A'},
    {'id': 2, 'type': 'O to', 'owner': 'Tran Van B'}
]

current_id = 3

while True:
    print("   QUẢN LÝ BÃI XE - SMART PARKING    ")
    print("=======================================")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã (id)")
    print("4. Xóa xe khỏi bãi (khi xe ra)")
    print("5. Thoát chương trình")
    print("=======================================")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    match choice:
        case '1':
            print("\n--- THÊM XE MỚI VÀO BÃI ---")
            while True:
                loai_xe = input("Nhập loại xe: ").strip()
                if loai_xe == "":
                    print("Lỗi: Loại xe không được để trống! Vui lòng nhập lại.")
                else:
                    break
            while True:
                chu_xe = input("Nhập tên chủ xe: ").strip()
                if chu_xe == "":
                    print("Lỗi: Chủ xe không được để trống! Vui lòng nhập lại.")
                else:
                    break    
            xe_moi = {
                'id': current_id,
                'type': loai_xe,
                'owner': chu_xe
            }
            smart_parking.append(xe_moi)
            print(f" Thêm xe thành công! Xe của bạn có ID là: {current_id}")
            current_id += 1 
        case '2':
            print("\n--- DANH SÁCH XE TRONG BÃI ---")
            if len(smart_parking) == 0:
                print("Bãi xe hiện đang trống!")
            else:
                print(f"{'ID':<10} | {'Loại xe':<15} | {'Chủ xe':<20}")
                print("-" * 53)
                for xe in smart_parking:
                    print(f"{xe['id']:<10} | {xe['type']:<15} | {xe['owner']:<20}")
                    
        case '3':
             print("\n---TÌM KIẾM XE TRONG BÃI---")
         
                
        case '4':
              print("\n---XOÁ XE KHỎI DANH SÁCH---")
                
        case '5':
            print("Cảm ơn bạn đã sử dụng hệ thống Smart Parking. Tạm biệt!")
            break 
            
        case _: 
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")
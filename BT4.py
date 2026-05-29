# ==================== DỮ LIỆU ĐẦU VÀO CỦA HỆ THỐNG (INPUT DATA) ====================
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

# ==================== PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP CHO CASE 4 ====================
# 1. [Input] Trích xuất dữ liệu thô từ dict thành list đơn độc lập chứa đơn giá sản phẩm
# 2. [Input] Trích xuất dữ liệu thô từ dict thành list đơn độc lập chứa số lượng đã bán
# 3. [Khởi tạo] Biến tích lũy dùng để cộng dồn và lưu trữ tổng doanh thu toàn cửa hàng
# 4. [Giải pháp] Dùng zip() duyệt song song 2 list và enumerate() để tự động phát sinh số thứ tự
# 5. [Thuật toán] Tính doanh thu từng mặt hàng bằng cách nhân đơn giá với số lượng đã bán
# 6. [Thuật toán] Cộng dồn doanh thu của sản phẩm hiện tại vào tổng doanh thu chung của cửa hàng
# 7. [Output] Định dạng hiển thị: căn lề trái (:<20), phân tách hàng nghìn (:,) và cô lập dấu nháy kép bên trong
# 8. [Output] In ra tổng doanh thu cuối cùng sau khi kết thúc vòng lặp tính toán
# 9. [Thuật toán] Dùng max() tìm lượng bán lớn nhất, rồi dùng .index() xác định vị trí của nó trong list
# 10. [Output] Ánh xạ chỉ số vị trí tìm được ngược về product_list để lấy và in ra tên sản phẩm bán chạy nhất
# ====================================================================================

while True:
    try:
        choice = int(input('''
===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
Mời bạn nhập lựa chọn: '''))
        
        if choice <= 0 or choice > 5:
            print("Vui lòng chọn đúng menu!")
            continue
            
        match choice:
            case 1:
                if not product_list:
                    print("Danh sách sản phẩm đang trống:")
                    continue
                print("Danh sách sản phẩm hiện tại: ")
                for index, product in enumerate(product_list):
                    id = product['product_id']
                    name = product['product_name']
                    price = product['price']
                    quantity = product['quantity']
                    solid = product['sold']
                    if quantity > 5:
                        messenger = "Còn hàng"
                    elif quantity > 0:
                        messenger = "Sắp hết hàng"
                    else:
                        messenger = "Hết hàng"

                    print(f"{index + 1}. Mã SP: {id:<10} | Tên: {name:<20} | Giá: {price:<10} | Tồn kho: {quantity:<20} | Trạng thái: {messenger}")
            
            case 2:
                input_buy = input("Nhập mã sản phẩm bạn muốn mua: ").strip().upper()
                try:
                    input_quantity = int(input(f"Nhập số lượng muốn mua đơn hàng {input_buy}: "))
                except ValueError:
                    print("Số lượng nhập vào không hợp lệ!")
                    continue
                    
                check = False
                if input_buy in [product['product_id'] for product in product_list]:
                    index = [product['product_id'] for product in product_list].index(input_buy)
                    list_quantity = [product['quantity'] for product in product_list]
                    if list_quantity[index] >= input_quantity:
                        check = True
                
                if check:
                    product_list[index]['quantity'] = product_list[index]['quantity'] - input_quantity
                    product_list[index]['sold'] = product_list[index]['sold'] + input_quantity
                    total_price = product_list[index]['price'] * input_quantity
                    print(f"Mua sản phẩm thành công! Tổng tiền: {total_price:,}đ")
                else:
                    print("Sản phẩm không tồn tại hoặc không đủ số lượng ")
            
            case 3:
                add_product = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
                while True:
                    try:
                        add_quantity = int(input(f"Nhập số lượng sản phẩm {add_product}: "))
                        if add_quantity < 0:
                            print("Số lượng nhập hàng không thể âm!")
                        else:
                            break
                    except ValueError:
                        print("Dữ liệu không hợp lệ vui lòng nhập lại! ")
                
                check = False
                if add_product in [product['product_id'] for product in product_list]:
                    index = [product['product_id'] for product in product_list].index(add_product)
                    list_quantity = [product['quantity'] for product in product_list]
                    if list_quantity[index] >= 0:
                        check = True
                
                if check:
                    product_list[index]['quantity'] = product_list[index]['quantity'] + add_quantity
                    print("Nhập hàng thành công!")
                else:
                    print("Không tìm thấy sản phẩm!")

            case 4:
                # Triển khai giải pháp theo cấu trúc phân tích ở trên
                list_quantity_total = [product['price'] for product in product_list]
                list_solid_total = [product['sold'] for product in product_list]

                print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
                total_in_businesses = 0
                
                for indexing, (quantity, number) in enumerate(zip(list_quantity_total, list_solid_total)):
                    total_bought = quantity * number
                    total_in_businesses += total_bought
                    print(f' {indexing + 1}. {product_list[indexing]["product_name"]:<20} | Đã bán: {product_list[indexing]["sold"]:<20} | Doanh thu: {total_bought:,}đ')
                
                print(f"Tổng doanh thu: {total_in_businesses:,}đ")
                
                vi_tri_max = list_solid_total.index(max(list_solid_total))
                print(f"Sản phẩm bán chạy nhất: {product_list[vi_tri_max]['product_name']}")

            case 5:
                print("Thoát chương trình thành công! Tạm biệt.")
                break

    except ValueError:
        print("Lựa chọn không hợp lệ! Vui lòng chỉ nhập số nguyên từ 1 đến 5.")
totalProduct = 0
numberBox = 0
print("Nhập số lượng sản phẩm cho từng thùng (Nhập 0 để kết thúc):")
while True:
    quanlity = int(input("Nhập số lượng thùng: "))
    if quanlity == 0:
        break
    elif quanlity < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    else:
        totalProduct += quanlity
        numberBox += 1
print(f"Tổng số thùng hàng hợp lệ: {numberBox}")
print(f"Tổng số lượng sản phẩm thu được: {totalProduct}")

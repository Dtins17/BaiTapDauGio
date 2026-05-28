# Câu 1
price = int(input("Nhập vào đơn giá của sản phẩm:"))
quanlity = int(input("Nhập số lượng mua:"))
sum = price * quanlity
if (sum >= 1000000):
    newPrice = sum * (1 - 0.10)
    print("Được giảm 10%")
else:
    print("Mặt hàng không được giảm")
print("Số tiền cần phải thanh toán là:", newPrice)
passworldReal = "123456"
incorrect = 0
limit = 3

while 0 < 3:
    passworld = input("Nhập mật khẩu: ")
    
    if passworld == passworldReal:
        print("Đăng nhập thành công!")
        break
    else:
        incorrect += 1
        newIncorrect = limit - incorrect
        
        if newIncorrect > 0:
            print(f"Mật khẩu sai, vui lòng nhập lại!")
        else:
            print("Tài khoản đã bị khóa!")

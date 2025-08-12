log = {"user1123", "user"}
password = {1234, 1223}

login = input("enter your login ")
passw = input("enter your password ")

for l in log:
    if login == l:
        print("login success")
    elif login != l or passw != password:
        print("incorrect login or password")
    else:
        print("enter a login and password")
    break

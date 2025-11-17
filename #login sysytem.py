# login sysytem
# declared correct login details
correct_username = "admin"
correct_password = "1958"

attempts = 0

while attempts < 3:
    username = input("Enter username:")
    password = "Enter pasword:"

    if username == correct_username and password == correct_password:
        print("login successful!welcome!")
    break
else:
    attempts += 1
    print("incorrect username or password!")
    print("aatempts left:", 3 - attempts)
    if attempts == 3:
        print("you have been locked out! try agin later.")

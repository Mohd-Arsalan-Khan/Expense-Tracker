from database import connect,registeruser,loginuser, addexpense,viewexpense,deleteexpense, updateexpense

connect()
print("Database connected successfully")

print("Press 1 to Register")
print("Press 2 to Login")

choice = int(input("Choose Option :- "))

userid = None
if choice == 1:
    username = input("enter a unique username : ")
    password = input("enter the password : ")
    registeruser(username, password)

elif choice == 2:
    username = input("enter username : ")
    password = input("enter password : ")
    userid = loginuser(username, password)
    if userid:
        print("login Sucessfully")
    else:
        print("Login Failed")

if userid:
    while True:
        print("Press 1 to Add expenses")
        print("Press 2 to View expenses")
        print("Press 3 to Delete expenses")
        print("Press 4 to Update expenses")
        print("Press 6 to Exit")

        check = int(input("Please press the key that you want to do :- "))

        if check == 1:
            addexpense(userid)

        elif check == 2:
            viewexpense(userid)

        elif check == 3:
            deleteexpense(userid)

        elif check == 4:
            updateexpense(userid)
    
        elif check == 6:
            break

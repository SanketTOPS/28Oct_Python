def signup():
    username=input("Enter an Username:")
    password=input("Enter a Password:")
    print("Signup Successfully!")
    return username,password

def signin(unm,pas):
    username=input("Enter your Username:")
    password=input("Enter your Password:")
    
    if username==unm and password==pas:
        print("Login Successfull!")
    else:
        print("Error!Invalid Username or Password!")

unm,pas=signup()
signin(unm,pas)
        
    
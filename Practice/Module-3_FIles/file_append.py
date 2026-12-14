file=open('hello.txt','a')

id=input("Enter an ID:")
name=input("Enter your Name:")

"""file.write(id)
file.write(name)"""

file.write(f"ID:{id}\nName:{name}\n")
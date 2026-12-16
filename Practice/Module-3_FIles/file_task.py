import datetime
import random

n=int(input("Enter number of students:"))

file=open('stdata.txt','a')

for i in range(n):
    timestemp=datetime.datetime.now()
    id=random.randint(111,999)
    name=input("Enter your name:")
    sub=input("Enter your subject:")
    
    file.write(f"Timestemp:{timestemp}\n")
    file.write(f"ID:{id}\n")
    file.write(f"Name:{name}\n")
    file.write(f"Subject:{sub}\n")
    file.write("==================\n")
    
    
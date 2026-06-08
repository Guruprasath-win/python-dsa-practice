print("welcome to password generator")
a=int(input("how many letters would you like in your password?\n"))
b=int(input("how many symbols would you like in your password?\n"))
c=int(input("how many numbers would you like in your password?\n"))
import random
letters='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers='0123456789'
symbols='!#$%&()*+'
password=[]
for i in range(0,a):
    password.append(random.choice(letters))
for i in range(0,b):
    password.append(random.choice(symbols))
for i in range(0,c):
    password.append(random.choice(numbers))
random.shuffle(password)#shuffle is used to shuffle the list 
password1=""
for i in password:
    password1=password1+i
print("your password is "+password1)
print("welcome to the password generator")
a=int(input("how many letters would you like in your password?\n"))
b=int(input("how many symbols would you like in your password?\n"))
c=int(input("how many numbers would you like in your password?\n"))
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','#','$','%','&','*','(',')']
password=""
for i in range(0,a):
    password=password+letters[i]
for i in range(0,b):
    password=password+symbols[i]
for i in range(0,c):
    password=password+numbers[i]
print("your password is "+password)
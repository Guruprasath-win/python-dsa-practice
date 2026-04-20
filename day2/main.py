print("welcome to the tip generator")
a=float(input("what was the total bill? $"))
b=float(input("how much tip would you like to give :"))
c=float(input(" how many people split the bill :"))
d=((a/100*b)+a)/c
print(f"each person should pay $ :{round(d,2)}")
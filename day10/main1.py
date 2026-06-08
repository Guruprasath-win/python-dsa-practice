first_number=int(input("Enter the first number: "))
continue_calculation="y"
while continue_calculation=="y":
  print("+")
  print("-")
  print("*")
  print("/")
  operation=input("Enter the operation you want to perform: ")
  second_number=int(input("Enter the second number: "))
  if operation=="+":
    result=first_number+second_number
    print(first_number,"+",second_number,"=",result)
  elif operation=="-":
    result=first_number-second_number
    print(first_number,"-",second_number,"=",result)
  elif operation=="*":
    result=first_number*second_number
    print(first_number,"*",second_number,"=",result)
  elif operation=="/":
    result=first_number/second_number
    print(first_number,"/",second_number,"=",result)
  else:
    print("Invalid operation")

  first_number=result
  continue_calculation=input(f"type y to continue calculation with {result} or n to exit: ").lower()
  print("calculation ended")

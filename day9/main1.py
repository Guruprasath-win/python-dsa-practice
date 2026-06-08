a=input("what is your name? : ")
b=int(input("what is your bit : $"))
print(f"welcome {a} to the game")
dictionary={}
continue_bidding=True
while continue_bidding:
    dictionary[a]=b
    c=input("are there any other bidders ? type yes or no : ")
    if c=="yes":
        print("\n"*100)
        a=input("what is your name? : ")
        b=int(input("what is your bit : $"))
    elif c=="no":
        continue_bidding=False
winner=""
max_bid=0
for i in dictionary:
    if dictionary[i]>max_bid:
        max_bid=dictionary[i]
        winner=i
print(f"the winner is {winner} with a bid of ${max_bid}")
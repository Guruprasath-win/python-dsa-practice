rock='''               _    
               | |   
 _ __ ___   ___| | __
| '__/ _ \ / __| |/ /
| | | (_) | (__|   < 
|_|  \___/ \___|_|\_'''
paper='''_ __   __ _ _ __   ___ _ __ 
| '_ \ / _` | '_ \ / _ \ '__|
| |_) | (_| | |_) |  __/ |   
| .__/ \__,_| .__/ \___|_|   
| |         | |              
|_|         |_|             '''
scissors='''___  _____   _____ _ __  
/ __|/ _ \ \ / / _ \ '_ \ 
\__ \  __/\ V /  __/ | | |
|___/\___| \_/ \___|_| |_| '''
rock_paper_scissors=[rock,paper,scissors]
import random
print("what do you choose ? type 0 for rock, 1 for paper and 2 for scissors")
a=int(input())
print("you choose",rock_paper_scissors[a])
b=random.randint(0,2)
print("computer choose",rock_paper_scissors[b])
if a==0 and b==2:
    print("you win")
elif a==1 and b==0:
    print("you win")
elif a==2 and b==1:
    print("you win")
elif a==b:
    print("its a draw")
elif a>2 or a<0:
    print("you have entered an invalid number")
else:
    print("you lose")
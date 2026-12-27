
s = input()

left = 0
right = len(s) - 1
a=True
while left<right:
    if s[left]!=s[right]:
        a=False
        break
    left+=1
    right-=1
print(a)    
    

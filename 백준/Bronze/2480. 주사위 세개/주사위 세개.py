first, second, third =map(int,input().split())
reward = 0
same = first
biggest = first

if second >biggest:
    biggest = second
if third > biggest:
    biggest = third
    
if first == second or first == third:
    same = first
elif second == third:
    same = second

if first == second and second == third:
    reward = 10000 + first * 1000

elif (first == second and second != third 
      or first == third and second != third
      or second == third and second != first
     ):
    reward = 1000 + same * 100
    
else:
    reward = biggest * 100
    
print(reward)    
hour, minute = map(int,input().split())

if minute >= 45:
    minute -= 45
else:
    minute = 60 + minute - 45
    hour -= 1

if hour<0:
    hour += 24
    
print(hour,minute,sep=' ')
win = []
point = 1

for i in range(5):
    num = []
    num = list(map(int,input().split()))
    win.append(sum(num))

biggest = win[0]    
    
for i in range(5):
    if win[i] > biggest:
        biggest = win[i]
        point = i + 1
                
print(point,max(win),sep = ' ')
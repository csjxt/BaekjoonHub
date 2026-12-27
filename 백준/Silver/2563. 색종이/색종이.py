square = []
n = int(input())
x = []
y = []
summ = 0

for i in range(100):    #행
    a = []
    for j in range(100):    #열
        a.append(0)        
    square.append(a)
        
for i in range(n):
    a, b = map(int,input().split())
    x.append(a)
    y.append(b)
    
for i in range(n):
    for j in range(10):
        for k in range(10):
            square[x[i] + j][y[i] + k] = 1
            
for i in range(100):
    for j in range(100):
        if square[i][j] == 1:
            summ += 1
            
print(summ)            
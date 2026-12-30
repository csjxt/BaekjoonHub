x = []
y = []

for i in range(3):
    a, b = map(int,input().split())
    x.append(a)
    y.append(b)
    # x1-x0,y1-y0   x2-x0,y2-y0
    
point = (x[1]-x[0]) * (y[2]-y[0]) - (x[2]-x[0]) * (y[1]-y[0])

if point < 0:
    print(-1)
elif point == 0:
    print(0)
else:
    print(1)
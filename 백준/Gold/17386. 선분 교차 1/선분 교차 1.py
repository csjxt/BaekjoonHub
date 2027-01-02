x = []
y = []

for _ in range(2):
    c, d, e, f = map(int,input().split())
    x.append(c)
    y.append(d)
    x.append(e)
    y.append(f)
    
ccw1 = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0])
ccw2 = (x[1] - x[0]) * (y[3] - y[0]) - (x[3] - x[0]) * (y[1] - y[0])
ccw3 = (x[3] - x[2]) * (y[0] - y[2]) - (x[0] - x[2]) * (y[3] - y[2])
ccw4 = (x[3] - x[2]) * (y[1] - y[2]) - (x[1] - x[2]) * (y[3] - y[2])

if ccw1 * ccw2 < 0 and ccw3 * ccw4 < 0:
    print(1)
else:
    print(0)    
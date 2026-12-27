t = int(input())
num = []
fibo0 = []
fibo1 = []
for i in range(t):
    a = int(input())
    num.append(a)

fibo0.append(1)
fibo0.append(0)
fibo0.append(1)

fibo1.append(0)
fibo1.append(1)
fibo1.append(1)

for i in range(3,41):
    fibo0.append(fibo0[i-1] + fibo0[i-2])
    fibo1.append(fibo1[i-1] + fibo1[i-2])
    
for i in range(t):
    print(fibo0[num[i]],fibo1[num[i]])
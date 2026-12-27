n = int(input())
num = []

while n > 0:    
    num.append(n % 10)
    n //= 10
   
num.sort(reverse=True)

print(*num,sep='')
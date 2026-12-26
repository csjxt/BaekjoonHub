num = []

for i in range(5):
    a = int(input())
    num.append(a)
    
num.sort()

avg = sum(num)//5

print(avg)
print(num[2])
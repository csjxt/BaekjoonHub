count = 0
number = []

number = list(map(int,input().split()))

n = len(number)

for i in range (n):
    if number[i] > 0:
        count += 1
        
print(count)
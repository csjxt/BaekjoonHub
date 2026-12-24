n = int(input())
count = 0
number = list(map(int,input().split()))

v = int(input())

for i in range(n):
    if number[i] == v:
        count += 1

print(count)
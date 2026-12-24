number = []
odd = []

for i in range(7):
    n = int(input())
    number.append(n)
    if number[i] % 2 ==1:
        value = number[i]
        odd.append(value)
        
if sum(odd)<1:
    print(-1)
else:
    print(sum(odd))
    print(min(odd))
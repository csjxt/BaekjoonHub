t = int(input())

for i in range(t):
    even = []
    arr = list(map(int,input().split()))
    length = len(arr)
    for k in range(length):
        if arr[k] % 2 == 0:
            even.append(arr[k])
    print(sum(even),min(even),sep=' ')
            
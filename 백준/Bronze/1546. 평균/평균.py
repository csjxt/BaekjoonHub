n = int(input())
score = list(map(int,input().split()))
new_score = []

max_score = max(score)

for i in range(n):
    new_score.append(score[i]/max_score*100)
    
print(sum(new_score)/n)
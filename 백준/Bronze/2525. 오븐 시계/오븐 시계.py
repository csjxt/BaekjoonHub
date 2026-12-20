hour, minute = map(int,input().split())
need_minute = int(input())

need_hour = need_minute//60
need_minute = need_minute%60

minute += need_minute
hour += need_hour

if minute >= 60:
    hour += minute//60
    minute = minute%60

if hour >= 24:
    hour = hour-24
 
print(hour,minute,sep=' ')
a,b=map(int,input().split())

print(a//b,end='.')

for i in range(20):
    print((a*10//b)%10,end='')
    a=a*10%b
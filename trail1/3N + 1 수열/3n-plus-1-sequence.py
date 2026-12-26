n=int(input())
i=0

while True:
    if n==1:
        break
    elif n%2==0:
        n=n//2
        i+=1
    elif n%2==1:
        n=n*3+1
        i+=1
print(i)
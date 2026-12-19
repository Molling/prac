n=int(input())

k=n
for i in range(1,n+1):
    k=k//i
    if k<=1:
        break
print(i)
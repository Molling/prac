a,b,c=map(int,input().split())

arr=[a,b,c]

add=sum(arr)
avg=sum(arr)//len(arr)

print(f"{add}\n{avg}\n{add-avg}")
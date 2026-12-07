a,b,c=map(int,input().split())

arr=[a,b,c]

add=sum(arr)
mid=sum(arr)//len(arr)

print(f"{add}\n{mid}\n{add-mid}")
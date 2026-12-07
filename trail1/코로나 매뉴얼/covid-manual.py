a_cold,a_temp=input().split()
b_cold,b_temp=input().split()
c_cold,c_temp=input().split()

a_temp=int(a_temp)
b_temp=int(b_temp)
c_temp=int(c_temp)

if a_cold=='Y' and a_temp>=37:
    if (b_cold=='Y' and b_temp>=37) or (c_cold=='Y' and c_temp>=37):
        print('E')
    else:
        print('N')
else:
    if (b_cold=='Y' and b_temp>=37) and (c_cold=='Y' and c_temp>=37):
        print('E')
    else:
        print('N')
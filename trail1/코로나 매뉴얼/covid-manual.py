a_cold,a_temp=input().split()
b_cold,b_temp=input().split()
c_cold,c_temp=input().split()

a_temp=int(a_temp)
b_temp=int(b_temp)
c_temp=int(c_temp)

if a_temp>=37:
    if a_cold==('Y'):
        a_stat='A'
    else:
        a_stat='B'
else:
    if a_cold==('Y'):
        a_stat='C'
    else:
        a_stat='D'


if b_temp>=37:
    if b_cold==('Y'):
        b_stat='A'
    else:
        b_stat='B'
else:
    if b_cold==('Y'):
        b_stat='C'
    else:
        b_stat='D'


if c_temp>=37:
    if c_cold==('Y'):
        c_stat='A'
    else:
        c_stat='B'
else:
    if c_cold==('Y'):
        c_stat='C'
    else:
        c_stat='D'

if (a_stat=='A' and b_stat=='A') or (b_stat=='A' and c_stat=='A') or (a_stat=='A' and c_stat=='A'):
    print('E')
else:
    print('N')
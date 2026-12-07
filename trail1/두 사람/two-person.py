age_1,gen_1=input().split()
age_2,gen_2=input().split()

age_1=int(age_1)
age_2=int(age_2)

if (age_1>=19 and gen_1=='M') or (age_2>=19 and gen_2=='M'):
    print(1)
else:
    print(0)
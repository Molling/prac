age_1,male_1=input().split()
age_2,male_2=input().split()

age_1=int(age_1)
age_2=int(age_2)

if (age_1>=19 and male_1=='M') or (age_2>=19 and male_2=='M'):
    print(1)
else:
    print(0)
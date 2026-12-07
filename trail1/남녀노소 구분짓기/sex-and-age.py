gen=int(input())
age=int(input())

if age>=19:
    if gen==0:
        print("MAN")
    else:
        print("WOMAN")
else:
    if gen==0:
        print("BOY")
    else:
        print("GIRL")
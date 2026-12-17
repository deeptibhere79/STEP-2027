a = int(input("enter a number: "))

for i in range(1,11):
    if i ==5:
        continue
    number = a*i
    print(a,"x",i,"=",number)

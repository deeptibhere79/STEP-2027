#--program1---
for i in range (1,21):
    print(i)

#--program2---
for i in range (0,50,2):
    if i==0:
        continue
    print(i)

#--program3---
total=0
for i in range (1,101):
    total+=i
print("sum: ",total)



#---program4----
number = int(input("Enter a number:"))

for i in range(1,11):
    a = number*i
    print(number,"x",i,"=",a)

#--program5---
d = 10

while d>=1:
    print(d)
    d=d-1

#--program6---

for i in range(1,21):
    if i%3==0:
        continue
    print(i)


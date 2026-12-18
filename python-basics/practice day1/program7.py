a = int(input("enter your age :"))

if a >= 18 :
    print("Eligible to vote")

else:
    print("Not eligible to vote")


if a >= 18 and a <= 60:
    print("Age is between 18 and 60")

elif a < 18:
    print("Age is below 18")

else:
    print("Age is above 60")
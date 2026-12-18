#---deriving remainder and quoient-----

a = int(input("enter the first number : "))
b = int(input("enter the second number : "))

if b == 0:
    print("cannot divide by zero")
else:
    print("quotient: ", a//b)
    print("remainder: " , a%b)

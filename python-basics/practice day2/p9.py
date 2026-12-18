age = int(input("Enter your age:"))
marks = int(input("Enetr your marks:"))

if age>=18:
    if marks>=40:
        print("Eligible")
    else:
        print("Failed marks requirement")
else:
    print("Age requiremnet not statsified")
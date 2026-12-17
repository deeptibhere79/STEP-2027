def add(a,b):
    return a+b

result = add(10,20)
print(result)


def square(n):
    return n*n
x = square (5)
y = square (3)

print(x+y)

def multiply(a,b):
    return a*b

result = multiply(5,6)
print(result)

def is_even(f):
    return f % 2 == 0

print (is_even(7))
print(is_even(12))


def find_max(a, b, c):
    if a >= b and a >= c:
        return a

    elif b >= a and b >= c:
        return b

    else:
        return c


def calculate_avg(a,b,c):
    return (a+b+c)/3

print(calculate_avg(10,20,30))
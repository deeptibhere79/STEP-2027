word= "PYTHON"
word= "j"+ word[1:]

print(word)

text= " python programming "

print(text.upper())
print(text.strip())
print(text.title())
print(text.replace("python","java"))
print(text.count("m"))

string = input("enter a text:")

vowels = "aeiouAEIOU"
count = 0

for char in string:
    if char in vowels:
        count = count+1

print("total vowels:",count)
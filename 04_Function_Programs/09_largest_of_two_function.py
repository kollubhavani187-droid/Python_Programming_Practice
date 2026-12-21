def number(a,b):
    if a>b:
        return a
    elif b>a:
        return b
    else:
        return "Both numbers are equal"
x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
print(number(x,y))

def divide(a,b):
    if b==0:
        return "Cannot divide by zero" 
    result=a/b
    return result
x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
print(divide(x,y))

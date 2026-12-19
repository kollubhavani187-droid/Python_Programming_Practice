num=int(input("Enter the number:"))
count=0
for i in range(1,num+1):
    if i%2!=0:
        count=count+1
print("Count of odd numbers=",count)

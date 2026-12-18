units=int(input("Enter electricity units:"))
if units<0:
    print("Invalid Units")
elif units<=100:
    bill=units*2
    print("Electricity Bill:",bill)
elif units<=200:
    bill=(100*2)+((units-100)*3)
    print("Electricity Bill:",bill)
else:
    bill=(100*2)+(100*3)+((units-200)*5)
    print("Electricity Bill:",bill)

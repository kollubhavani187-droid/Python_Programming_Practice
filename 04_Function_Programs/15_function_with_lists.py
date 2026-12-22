def calculate_sum(numbers):
    total=0
    for i in numbers:
        total +=i
    return total
result=calculate_sum([10,20,30,40])
print("Total:",result)

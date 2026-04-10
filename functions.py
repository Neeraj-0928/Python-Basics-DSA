def add(num1,*num2):
    sum=num1
    for n in num2:
        sum+=n
    return sum
result=add(2,3,5,7,8)
print(result)
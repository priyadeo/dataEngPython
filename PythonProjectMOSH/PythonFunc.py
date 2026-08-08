def increment(number,by)->tuple:
    return number+by

print(increment(2,by=3))

def multiply(*list):
    total=1
    for i in list:
        total *= i
    return total

print(multiply(1,2,3,4,5))

#multiple agrs as **args

def save_user(**users):
    print(users["name"])

save_user(id="10",name="Priya")

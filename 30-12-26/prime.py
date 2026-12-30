n = int(input("Enter N :"))
result = True
if n == 1:
    print("Not Prime , Not Composite")
elif n == 2:
    print("Prime")
elif n % 2 == 0:
    print("Not Prime")
else:
    for i in range(3,n,+2):
        if n % i == 0:
            result = False
            break
    print(result)

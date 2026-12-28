a = int(input("Enter A :"))
b = int(input("Enter B :"))
c = int(input("Enter C :"))
min_no = min(a,b,c)
result = 1
for i in range(1,min_no + 1):
    if a%i == 0 and b%i == 0 and c%i == 0:
        result = i
print(result)
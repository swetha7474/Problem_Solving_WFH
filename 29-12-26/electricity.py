'''
You are given the Electricity Meter Reading for the N months inside a list. You need to find out the Final Bill Amount for the three months.
For the first 100 kWh, the rate is ₹8 per kWh. 
For the next 200 kWh (from 101 to 300 kWh), the rate is ₹12 per kWh.
For any usage above 300 kWh, the rate is ₹15 per kWh.
For usage = 350 kWh:
First 100 kWh = 100 × ₹8 = ₹800
Next 200 kWh = 200 × ₹12 = ₹2400
Remaining 50 kWh = 50 × ₹15 = ₹750
Total Bill = ₹800 + ₹2400 + ₹750 = 3950
The program takes an array of usages, the program prints the sum
example usages = [350, 150, 100];

'''
usages = [350, 150, 100]
total = 0

for u in usages:
    if u <= 100:
        total = total + u * 8
    elif u <= 300:
        total = total + 800 + (u - 100) * 12
    else:
        total = total + 3200 + (u - 300) * 15

print(total)




























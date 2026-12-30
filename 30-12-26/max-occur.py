nums = [1,3,4,5,5,6,7,7]
result = nums[0]
count = 1
for i in range (1,len(nums)):
    if nums[i]>result:
        result = nums[i]
        count = 1
    elif nums[i] ==  result:
        count += 1
print(count)
import math
nums = [3,1,4,-1,5,2]
first = nums[0]
second = -math.inf
for i in range (1,len(nums)):
    if nums[i] > first:
        second = first 
        first = nums[i]
    elif nums[i] > second:
        second = nums[i]
print(second) 
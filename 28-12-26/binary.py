#Binary Search 
nums = [10,20,30,40,50,60,70]
k = int(input("Enter Any Number:"))
left = 0
right = len(nums)-1
mid = 0
comparison = 0
position = -1
while left <= right:
    mid = (left+right) // 2
    comparison = comparison + 1
    if k == nums[mid]:
      position = mid
      break
    elif k < nums[mid]:
      right = mid - 1
    elif k > nums[mid]:
      left = mid + 1
print(position,comparison)                                         
      

      
      
      
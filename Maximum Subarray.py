'''def max_sub(nums):
    max_sum = nums[0] 
    for i in range(len(nums)):
        current_sum = 0
        for j in range(i, len(nums)):
            current_sum += nums[j]
            max_sum = max(max_sum, current_sum)
    print(max_sum)'''

def max_sub(nums):
    current_sum = max_sum = nums[0]
        
    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)
        
    print(max_sum)



nums = [5,4,-1,7,8]
max_sub(nums)
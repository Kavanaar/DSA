'''
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
'''

# for unsorted array but requires o(n) space
def twoSum(nums, target):
    hashMap ={}
    for i in range(len(nums)):
        value = target - nums[i]
        print(f"\nvalue {value}")
        if value in hashMap:
            return [i, hashMap[value]]      
        hashMap[nums[i]]=i
        print(f"\ncurrent hash mao {hashMap}")
    return []

# for sorted arreay requires o(1) space
def twoSumpointer(nums, target):
    left, right = 0 , len(nums)-1
    while left < right:
        curr_sum = nums[left] + nums[right]
        if curr_sum == target:
            return [left, right]
        elif curr_sum < target:
            left += 1
        else:
            right -= 1
        

result =[]
nums = [3,-1, 4,2, 0,10]
result = twoSum(nums, 9)
print(result)
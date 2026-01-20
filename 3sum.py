'''
# Brutte force approach O(n^3) tc   O(n^3)  sc

def three_sum(nums):
    nums.sort()     #O(n log n)
    triplets = []
    for i in range(0, len(nums)):       # O(n)
        first = nums[i]
        for j in range(i+1, len(nums)):         #O(n)
            second = nums[j]
            for k in range(j+1, len(nums)):          #O(n)           =O(n^3)
                third = nums[k]
                if first+second+third == 0:                    
                    triplets.append([first, second, third])

    triplets = list(map(tuple, triplets))
    print(f"tuples: {triplets}")

    triplets = set(triplets)
    print(f"set : {triplets}")

    triplets = map(list, triplets)
    print(f"list : {list(triplets)}")

    unique = list(map(list, set(map(tuple, triplets))))

    print(unique)


nums = [-1,0,1,2,-1,-4]
three_sum(nums)

'''

# efficien solution 

def threeSum(nums):

    triplets = []
    nums.sort()
    
    for i in range(0, len(nums)-2):
        left, right = i+1, len(nums)-1

        while left < right:
            sum = nums[i] + nums[left] + nums[right]
            if sum == 0:
                triplets.append([nums[i], nums[left], nums[right]])
                left+=1
                right-=1
            elif sum<0:
                left+=1
            else:
                right-=1
    unique = list(map(list, set(map(tuple, triplets))))
    return unique

nums = [-1,0,1,2,-1,-4]
list = threeSum(nums)
print(list)
#o(n) but s o(n)
'''def product(nums):
    n = len(nums)
    left, right = [1]*n, [1]*n

    # Left products
    for i in range(1, n):
        left[i] = left[i-1] * nums[i-1]

    # Right products
    for i in range(n-2, -1, -1):
        right[i] = right[i+1] * nums[i+1]

    # Combine
    res = []
    for i in range(n):
        res.append(left[i] * right[i])

    print(res)'''

def product(nums):
    n = len(nums)
    res = [1] * n

    # Left pass
    for i in range(1, n):
        res[i] = res[i-1] * nums[i-1]

    # Right pass
    right_product = 1
    for i in range(n-1, -1, -1):
        res[i] *= right_product
        right_product *= nums[i]

    print(res)

nums = [1,2,3,4]
product(nums)
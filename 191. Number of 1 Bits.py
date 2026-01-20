#Bit Shifting Approach
'''def hammingWeight(n):
    count = 0
    while n > 0:
        if n & 1 == 1:   # Check last bit
            count += 1
        n = n >> 1       # Right shift
    return count

# Example:
n = 11
print(hammingWeight(n))   # Output: 3'''


def hammingWeight(n):
    count = 0
    while n > 0:
        n = n & (n - 1)  # removes the lowest set bit
        count += 1
    return count

# Example:
n = 11
print(hammingWeight(n))   # Output: 3

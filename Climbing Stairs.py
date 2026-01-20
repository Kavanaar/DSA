#recurcive approach 
'''def Climbing_Stairs(n):
    def ways(n):
        if n == 1:
            return 1
        if n == 2:
            return 2
        return ways(n-1) + ways(n-2)
    p = ways(n)
    print(p)
'''

#dynamic programming
'''def Climbing_Stairs(n):
    dp = [1,2]
    for i in range(3, n+1):
        dp.append(dp[i-3] + dp[i-2])
    print(dp[-1])'''

#efficient o(1) space
def Climbing_Stairs(n):
    first, second = 1, 2
    for i in range(3, n+1):
        current = first + second 
        first = second
        second = current
    print(current)

n = 6
Climbing_Stairs(n)
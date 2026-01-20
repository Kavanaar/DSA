#not in place o(n) memory

def reverseString(s):
        a = []
        for i in range(len(s)-1, -1, -1):
            a.append(s[i])
        print(a)

s = ['k', 'a', 'v', 'a', 'n', 'a']
reverseString(s)

'''
in place o(1) memory but both have same time complexitiy o(n)
    def reverseString(self, s):
        left, right = 0, len(s)-1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
        return s
'''
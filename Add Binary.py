def addBinary(a, b):
    i ,j = len(a)-1, len(b)-1
    carry = 0
    res = []
    while i>=0 or j>=0 or carry>0:
        total = a[i] + b[j] + carry



a = '11'
b = '1'
addBinary(a, b)
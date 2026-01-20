"""def isAnagram(s, t):
    
    if len(s) != len(t):
        return False
    
    hashMap_s = {}
    hashMap_t = {}
    for char in s:
        if char in hashMap_s:
            hashMap_s[char] +=1
        else:
            hashMap_s[char] = 1
    for char in t:
        if char in hashMap_t:
            hashMap_t[char] +=1
        else:
            hashMap_t[char] = 1

    return (hashMap_s == hashMap_t)

def anagram(s, t):

    if len(s) != len(t):
        return False
    
    hashMap = {}
    for char in range(len(s)):
        hashMap[s[char]] = hashMap.get(s[char], 0)+1
        hashMap[t[char]] = hashMap.get(s[char], 0)-1
    
    return (hashMap == 0)"""




def anagramss(s, t):

    if len(s) != len(t):
        return False
    
    hm = {}

    for char in s:
        hm[char] = hm.get(char, 0)+1

    for char in t:
        if char not in hm:
            return False
        hm[char] -= 1

    print(hm)

    for val in hm.values():
        if val != 0:
            return False
        
    return True









s = "rat"
t = "tar"
print(anagramss(s, t))
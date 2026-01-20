'''def maxArea(height):
    max_area = 0 
    for i in range(0, len(height)):
        for j in range(i+1, len(height)):
            area = (j-i) * (min(height[i], height[j]))
            if area > max_area:
                max_area = area
    return max_area'''

def maxArea(height):
    l, r = 0, len(height)-1
    maxarea = 0 
    while l<r:
        area = (r - l) * (min(height[l], height[r]))
        if area > maxarea:
            maxarea = area
        if height[l] < height[r]: l+=1  
        else: r-=1 
    return maxarea
    

height = [1,8,6,2,5,4,8,3,7]
a = maxArea(height)
print(a)
class Solution(object):
    def perimeter(self, h, left, right):
        return min(h[left], h[right])*(right-left)
    
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        maxPerimetr = 0
        for left in range(len(height)):
            for right in range(len(height)):
                curr = self.perimeter(height, left, right)
                if curr > maxPerimetr:
                    maxPerimetr = curr
                right+=1
            left+=1    
        
        return maxPerimetr
        
sol = Solution()
print(sol.maxArea([1,8,6,2,5,4,8,3,7]))
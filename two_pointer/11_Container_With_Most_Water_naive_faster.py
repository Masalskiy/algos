class Solution(object):
    def perimeter(self, h, left, right):
        return min(h[left], h[right])*(right-left)
    
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        left = 0
        right = len(height)-1
        maxPerimetr = 0
        while left < right:
            curr = self.perimeter(height, left, right)
            maxPerimetr = max(curr, maxPerimetr)
            if height[left] > height[right]:
                right -= 1
            else:
                left += 1            
        return maxPerimetr
        
sol = Solution()
print(sol.maxArea([1,8,6,2,5,4,8,3,7]))
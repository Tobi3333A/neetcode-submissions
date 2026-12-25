class Solution:
    def maxArea(self, height: list[int]) -> int:
        maxx = -1
        left, right = 0, len(height) - 1

        while left < right:
            maxx = max(min(height[left], height[right])*(right - left), maxx)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        
        return maxx
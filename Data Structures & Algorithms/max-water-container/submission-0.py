class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        longest = 0

        while left < right:
            width = right - left
            shorter_line = min(heights[left], heights[right])
            area = width * shorter_line

            if area > longest:
                longest = area
            
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return longest
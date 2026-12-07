class Solution:
    def _area(self, l, r, heights):
        return min(heights[l], heights[r]) * (r - l)
    
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l, r = 0, n - 1
        max_area = self._area(l, r, heights)

        while l < r:
            max_area = max(self._area(l, r, heights), max_area)
            if heights[l] < heights[r]:
                l += 1
                continue
            elif heights[l] > heights[r]:
                r -= 1
                continue

            l += 1
            r -= 1 
        return max_area
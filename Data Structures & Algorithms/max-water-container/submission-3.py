class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l, max_l, r, max_r = 0, 0, n - 1, 0
        max_area = 0
        while l < r:
            max_l = max(max_l,heights[l])
            max_r = max(max_r, heights[r])
            max_area = max(max_area, min(max_l,max_r) * (r - l))
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max_area

        
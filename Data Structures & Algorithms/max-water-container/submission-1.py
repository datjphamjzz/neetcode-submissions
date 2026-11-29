class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        res = 0
        while l < r:
            w = r - l
            h = min(heights[l], heights[r])
            a = w * h

            res = max(res, a)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return res
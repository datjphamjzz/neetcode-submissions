class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        exists = set(nums)

        res = 0
        for num in exists:
            if (num - 1) not in exists:
                current =  1
                while (num + current) in exists:
                    current += 1
                res = max(res, current)

        return res
            

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        exists = set()
        for num in nums:
            exists.add(num)
        
        start = []
        for num in exists:
            if num - 1 not in exists:
                start.append(num)

        res, current = 0, 0
        for s in start:
            num = s
            while num in exists:
                current += 1
                res = max(res, current)
                num += 1
            current = 0

        return res
            

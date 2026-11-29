class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()

        res = 0
        i, j = 0, 0
        while j < len(s):
            if s[j] in window:
                while s[j] in window:
                    window.discard(s[i])
                    i += 1
            window.add(s[j])
            res = max(res, len(window))
            j += 1    

        return res
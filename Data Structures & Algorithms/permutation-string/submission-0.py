class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        criteria = [0] * 26
        for char in s1:
            criteria[ord(char) - ord('a')] += 1
        
        current_window = [0] * 26
        l, r = 0, 0
        while r < len(s1):
            current_window[ord(s2[r]) - ord('a')] += 1
            r += 1
        
        if current_window == criteria:
            return True

        while r < len(s2):
            current_window[ord(s2[l]) - ord('a')] -= 1
            l += 1
            current_window[ord(s2[r]) - ord('a')] += 1
            r += 1
            if current_window == criteria:
                return True

            
        return False
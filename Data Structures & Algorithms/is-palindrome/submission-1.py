class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while not (s[l].isalpha() or s[l].isdigit()) and l < r:
                l += 1

            if l == r:
                break
            
            while not (s[r].isalpha() or s[r].isdigit()) and l < r:
                r -= 1

            if l == r:
                break
            
            if s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1
        
        return True
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def get_freq_tuple(s: str) -> Tuple[int]:
            freq = [0] * 26
            for i in range(len(s)):
                freq[ord(s[i]) - ord('a')] += 1
            return tuple(freq)

        m = {}
        for s in strs:
            freq_tuple = get_freq_tuple(s)
            if freq_tuple not in m:
                m[freq_tuple] = []
            m[freq_tuple].append(s)
        
        return list(m.values())
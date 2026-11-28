class Solution:

    def encode(self, strs: List[str]) -> str:
        characters_each_word = ""
        no_delimiter_string = ""

        for s in strs:
            characters_each_word += str(len(s)) + '_'
            no_delimiter_string += s
        
        return str(len(strs)) + '_' + characters_each_word + no_delimiter_string


    def decode(self, s: str) -> List[str]:
        word_count = 0
        characters_each_word = []
        
        i = 0
        while s[i].isdigit():
            word_count = word_count * 10 + int(s[i])
            i += 1

        i += 1

        current_num = 0
        for _ in range(word_count):
            while s[i].isdigit():
                current_num = current_num * 10 + int(s[i])
                i += 1
            characters_each_word.append(current_num)
            current_num = 0
            i += 1

        res = []
        for c in characters_each_word:
            if c == 0:
                res.append("")
            else:
                res.append(s[i:i + c])
            i += c
        
        return res
        




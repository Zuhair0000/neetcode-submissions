class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += (str(len(s)) + "#" + s)
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            start = j + 1
            word = s[start : start + length]
            result.append(word)
            i = start + length
        return result
        




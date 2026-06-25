class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += str(len(i))
            res += "#"
            res += i

        return res

    def decode(self, s: str) -> List[str]:
        print(s)
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            counter = int(s[i:j])
            i = j + 1
            j = i + counter
            res.append(s[i:j])
            i = j
        
        return res
        
            



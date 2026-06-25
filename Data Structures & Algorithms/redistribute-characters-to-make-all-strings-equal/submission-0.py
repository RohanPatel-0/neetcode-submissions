from collections import defaultdict
class Solution:
    def makeEqual(self, words: List[str]) -> bool:

        hashmap = defaultdict(int)

        for i in words:
            for j in i:
                hashmap[j] += 1

        words = len(words)
        for i in hashmap.values():
  
            if i < words or i % words != 0:
                return False
        return True
        
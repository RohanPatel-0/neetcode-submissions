class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashset_1 = {}

        for i in s:
            if not hashset_1.get(i):
                hashset_1[i] = 1
            else:
                hashset_1[i] += 1

        hashset_2 = {}
        for j in t:
            if not hashset_2.get(j):
                hashset_2[j] = 1
            else:
                hashset_2[j] += 1

        return hashset_1 == hashset_2
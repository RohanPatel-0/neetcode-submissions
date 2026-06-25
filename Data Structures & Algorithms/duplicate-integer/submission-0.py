class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = {}
        for i in nums:
            if hashset.get(i):
                return True
            hashset[i] = 1
        
        return False

         
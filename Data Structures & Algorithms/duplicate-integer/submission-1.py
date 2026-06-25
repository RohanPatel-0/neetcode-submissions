class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # Two approaches - brute and optimized

        # Brute force 

        '''
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] == nums[j]:
                    return True
        
        return False

        Time Complexity - O(n^2)
        '''

        hashset = set()

        for i in nums:
            if i in hashset:
                return True
            hashset.add(i)
        return False
        
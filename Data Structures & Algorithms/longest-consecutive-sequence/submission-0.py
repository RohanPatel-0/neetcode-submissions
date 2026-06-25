class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:


        #O(n)
        nums_set = set(nums)

        max_len = 0
        for i in nums_set:
            if i-1 in nums_set:
                continue
            else:
                cur_len = 0
                while i in nums_set:
                    i = i+1
                    cur_len += 1
                max_len = max(max_len, cur_len)
        
        return max_len



        
        
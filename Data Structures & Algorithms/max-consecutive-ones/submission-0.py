class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        
        max_ones = 0
        cur_ones = 0

        for i in nums:
            if i == 1:
                cur_ones += 1
                max_ones = max(max_ones, cur_ones)
            else:
                cur_ones = 0
                max_ones = max(max_ones, cur_ones)

        return max_ones
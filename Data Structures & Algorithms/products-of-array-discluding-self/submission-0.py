class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left_mult = [1] * len(nums)
        for i in range(1, len(nums)):
            left_mult[i] = left_mult[i-1] * nums[i-1] 
        
        right_mult = [1] * len(nums)

        for i in range(len(nums) - 2, -1, -1):
            right_mult[i] = right_mult[i+1] * nums[i + 1]
        
        output = [1] * len(nums)

        for i in range(len(output)):
            output[i] = left_mult[i] * right_mult[i]
        return output 
        
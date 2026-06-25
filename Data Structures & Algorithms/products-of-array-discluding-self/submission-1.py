class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left_side = [1] * len(nums)

        for i in range(1, len(nums)):
            left_side[i] = left_side[i-1] * nums[i-1]
        
        print(left_side)
        right_side = [1] * len(nums)

        for i in range(len(nums) - 2, -1, -1):
            right_side[i] = right_side[i+1] * nums[i+1]
        
        print(right_side)
        answer = [1] * len(nums)

        for i in range(len(nums)):
            answer[i] = left_side[i] * right_side[i]

        return answer


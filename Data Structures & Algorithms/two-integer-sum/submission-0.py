class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}
        for i in range(len(nums)):
            remaining = target - nums[i]
            if remaining in hashset:
                return [hashset.get(remaining), i]
            else:
                hashset[nums[i]] = i
        return -1

        
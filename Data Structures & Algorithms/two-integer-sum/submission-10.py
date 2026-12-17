class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for index, value in enumerate(nums):
                if i == index:
                    continue
                if target-nums[i] == value:
                    return [i, index]
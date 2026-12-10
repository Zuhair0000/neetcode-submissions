class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        positions = {}
        for i , num in enumerate(nums):
            complement = target - num
            if complement in positions:
                return [positions[complement], i]
            positions[num] = i
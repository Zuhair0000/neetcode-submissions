class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        suffix = []
        prefix = []
        running = 1
        for num in nums:
            prefix.append(running)
            running = running * num
        
        running = 1

        for num in reversed(nums):
            suffix.append(running)
            running = running * num
        suffix.reverse()

        for i in range(len(nums)):
            output.append(prefix[i] * suffix[i])
        return output
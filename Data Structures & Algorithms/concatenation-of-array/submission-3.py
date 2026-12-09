class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = [0 for _ in range(2*len(nums))]
        for i in range(len(nums)):
            res[i] = nums[i]
            res[i+len(nums)] = nums[i]
        return res
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index_map = {}
        for i in range(len(nums)):
            index_map[nums[i]] = i
        for old, new in operations:
            index = index_map[old]
            nums[index] = new
            del index_map[old]
            index_map[new] = index
        return nums
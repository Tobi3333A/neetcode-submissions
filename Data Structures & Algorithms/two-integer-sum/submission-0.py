class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dictt = {}
        for idx, i in enumerate(nums):
            if i in dictt:
                return [dictt[i], idx]
            dictt[target - i] = idx
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        while val in nums:
            if nums[i] == val:
                nums.remove(val)
            else:
                i += 1
        
        return len(nums)
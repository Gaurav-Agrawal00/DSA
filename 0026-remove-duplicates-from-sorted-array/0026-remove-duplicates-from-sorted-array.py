class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        unique = 0
        for i in range(len(nums)):
            if nums[i] != nums[unique]:
                nums[unique+1] , nums[i] = nums[i] , nums[unique+1]
                unique += 1
        return unique+1
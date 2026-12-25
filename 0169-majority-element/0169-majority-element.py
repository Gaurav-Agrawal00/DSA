class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        el = nums[0]
        cnt = 0
        for num in nums:
            if cnt == 0:
                el = num
            if el == num :
                cnt += 1
            else :
                cnt -= 1
        
        cnt1 = 0
        for num in nums :
            if num == el :
                cnt1 += 1
        
        if cnt1 > len(nums) // 2 :
            return el 
        else:
            return None
            
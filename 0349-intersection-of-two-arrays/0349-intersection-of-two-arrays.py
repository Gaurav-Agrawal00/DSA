class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1.sort()
        nums2.sort()
        arr = []
        i , j = 0 ,0
        n ,m = len(nums1) , len(nums2)
        while i < n and j < m :
            if nums1[i] != nums2[j] :
                if nums1[i] <= nums2[j] :
                    i +=  1
                else:
                    j += 1
            
            else:
                if arr and arr[-1] == nums1[i]:
                    i+=1
                    j+= 1
                    continue
                arr.append(nums1[i])
                i += 1
                j += 1
        
        return arr
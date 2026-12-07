class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums1=nums.copy()
        nums1=set(nums1)
        #nums1=list(nums1)
        if len(nums1)!=len(nums):
            return True
        else:
            return False
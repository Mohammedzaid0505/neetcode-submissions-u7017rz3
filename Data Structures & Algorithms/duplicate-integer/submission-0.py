class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a=set(nums)
        c1=len(a)
        c2=len(nums)
        if c2-c1!=0:
            return True
        else:
            return False
        
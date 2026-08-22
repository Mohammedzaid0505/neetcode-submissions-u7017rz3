class Solution:
    def dup(self,n):
        sum_=0
        while n>0:
            ld=n%10
            sum_+=ld*ld
            n//=10
        return sum_
    def isHappy(self, n: int) -> bool:
        slow=n
        fast=n
        while fast!=1:
            slow=self.dup(slow)
            fast=self.dup(fast)
            fast=self.dup(fast)
            if slow==fast and slow!=1:
                return False
        return True
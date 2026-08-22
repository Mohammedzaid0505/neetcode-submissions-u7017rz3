class Solution:
    def dup(self,n):
        sum_=0
        while n>0:
            ld=n%10
            sum_+=ld*ld
            n//=10
        return sum_
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n not in seen:
            seen.add(n)
            n=self.dup(n)
            if n==1:
                return True
        return False


        
class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a=-1
        b=-1
        for i in nums :
            if(a==-1):
                a=abs(i)
                continue
            elif(b==-1):
                if(a>=abs(i)):
                    b=abs(i)
                else:
                    b=a
                    a=abs(i)
                continue
            if(abs(i)>a):
                b=a
                a=abs(i)
            elif(abs(i)>b):
                b=abs(i)
        if(a==0 or b==0): return 0
        return a*b*(10**5)
            
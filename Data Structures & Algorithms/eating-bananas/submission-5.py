class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        return self.binarysearch(1,max(piles),piles,h)


    def binarysearch(self,start,end,piles,h):

        if start>end:
            return start
        mid=(end+start)//2
        

        total_hrs=0
        for i in piles:
            total_hrs+=math.ceil(i/mid)
        
        if total_hrs>h:
            return self.binarysearch(mid+1,end,piles,h)
        else:
            return self.binarysearch(start,mid-1,piles,h)

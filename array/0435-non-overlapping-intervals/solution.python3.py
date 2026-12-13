class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda list:list[-1])
        res=[]
        res.append(intervals[0])
        count=0
        for i in range(1,len(intervals)):
            a=intervals[i]
            st=a[0]
            en=a[1]
            b=res[-1][1]
            if b>st:
                count+=1
                
            else:
                res.append(a)
        return count
        
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda lis:lis[1])
        res=[]
        res.append(intervals[0])
        count=0
        for i in range(1,len(intervals)):
            time=intervals[i]
            st=time[0]
            en=time[1]
            pes=res[-1][1]
            if pes>st:
                count+=1

            else:
                res.append([st,en])
        return count

        
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        intervals.sort()
        s=[]
        s.append(intervals[0])
        for i in range(1,len(intervals)):
            a=s[-1][1]
            b=intervals[i]
            st=b[0]
            en=b[1]
            if st<=a:
                s[-1][1]=max(a,en)
            else:
                s.append([st,en])
        return s
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda list:list[-1])
        arrow=points[0][1]
        count=1
        for i in range(1,len(points)):
            balloon=points[i]
            st=balloon[0]
            en=balloon[1]
            if arrow>=st:
                continue
            else:
                count+=1
                arrow=en
        return count
        
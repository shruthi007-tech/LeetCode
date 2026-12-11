class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        w=set({})
        l=set({})
        lm=set({})
        for ind in range(len(matches)):
            w.add(matches[ind][0])
        for ind in range(len(matches)):
            if matches[ind][1] in l:
                lm.add(matches[ind][1])
            else:
                l.add(matches[ind][1])
        tp=w.union(l)
        cw=tp.intersection(w)-l
        lo=l-lm
        return [sorted(cw),sorted(lo)]
class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        pr=0
        count=0
        for r in bank:
            cw=r.count("1")
            if cw>0:
                count+=cw*pr
                pr=cw
        return count